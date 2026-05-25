"""
林业点云智能计算引擎
- 单木点云参数提取 (DBH/树高/冠幅)
- 林分蓄积量计算 (中国二元材积公式)
- 碳储量估算 (生物量扩展因子法)
"""
import laspy
import numpy as np
import json
import os
from pathlib import Path
from flask import Flask, request, jsonify, render_template, send_file
from flask_cors import CORS
import openpyxl
from io import BytesIO

app = Flask(__name__)
CORS(app)

# === 中国主要树种二元材积公式 ===
VOLUME_EQUATIONS = {
    "榕树": {"a": 0.000057234, "b": 1.91559, "c": 0.92662, "name": "阔叶树通用"},
    "桉树": {"a": 0.000079542, "b": 1.88133, "c": 0.90375, "name": "桉树"},
    "马尾松": {"a": 0.000062342, "b": 1.85515, "c": 0.95682, "name": "马尾松"},
    "杉木": {"a": 0.000058777, "b": 1.96998, "c": 0.89646, "name": "杉木"},
    "阔叶树": {"a": 0.000057234, "b": 1.91559, "c": 0.92662, "name": "阔叶树通用"},
}

# 生物量扩展因子 (BEF) 和碳含量
BEF_BROADLEAF = 1.2
BEF_CONIFER = 1.0
WOOD_DENSITY_BROADLEAF = 0.55
WOOD_DENSITY_CONIFER = 0.45
CARBON_FRACTION = 0.5

def extract_tree_params(las_path, ground_truth=None):
    """从LAS文件提取树木参数, 可选对比实测数据"""
    las = laspy.read(str(las_path))
    pts = np.column_stack([las.x, las.y, las.z])

    if len(pts) < 100:
        return {"error": "点云点数不足"}

    # 地面滤波：最低3%点拟合地面平面
    n_low = max(100, min(5000, len(pts) // 30))
    low_idx = np.argpartition(pts[:, 2], n_low)[:n_low]
    low_pts = pts[low_idx]
    A = np.column_stack([low_pts[:, 0], low_pts[:, 1], np.ones(n_low)])
    coeffs = np.linalg.lstsq(A, low_pts[:, 2], rcond=None)[0]
    a_plane, b_plane, c_plane = coeffs

    ground_z = a_plane * pts[:, 0] + b_plane * pts[:, 1] + c_plane
    heights = pts[:, 2] - ground_z
    above_ground = heights[heights > 0.3]

    if len(above_ground) < 50:
        return {"error": "有效植被点不足"}

    # 树高
    tree_height = float(above_ground.max())

    # 胸径 (1.3m处)
    bh_mask = (heights >= 1.15) & (heights <= 1.45)
    bh_pts = pts[bh_mask]
    dbh = 0
    bh_count = len(bh_pts)
    if bh_count > 5:
        center = bh_pts[:, :2].mean(axis=0)
        dists = np.sqrt(((bh_pts[:, :2] - center) ** 2).sum(axis=1))
        dists_sorted = np.sort(dists)
        inner_90 = dists_sorted[:int(len(dists_sorted) * 0.9)]
        if len(inner_90) > 0:
            dbh = float(2 * np.median(inner_90))

    # 冠幅 (树冠上部1/3)
    crown_mask = heights > (tree_height * 0.67)
    crown_pts = pts[crown_mask]
    crown_width = 0
    if len(crown_pts) > 10:
        c_center = crown_pts[:, :2].mean(axis=0)
        c_dists = np.sqrt(((crown_pts[:, :2] - c_center) ** 2).sum(axis=1))
        crown_width = float(2 * np.percentile(c_dists, 90))

    result = {
        "point_count": len(pts),
        "height_m": round(tree_height, 2),
        "dbh_m": round(dbh, 3),
        "dbh_cm": round(dbh * 100, 1),
        "crown_width_m": round(crown_width, 2),
        "bh_point_count": bh_count,
        "coordinate_span": {
            "x": round(float(pts[:, 0].max() - pts[:, 0].min()), 2),
            "y": round(float(pts[:, 1].max() - pts[:, 1].min()), 2),
            "z": round(float(pts[:, 2].max() - pts[:, 2].min()), 2),
        }
    }

    # 对比实测数据
    if ground_truth:
        result["ground_truth"] = ground_truth
        result["comparison"] = {
            "height_diff_pct": round((tree_height - ground_truth["height_m"]) / ground_truth["height_m"] * 100, 1) if ground_truth.get("height_m") else None,
            "dbh_diff_pct": round((dbh - ground_truth["dbh_m"]) / ground_truth["dbh_m"] * 100, 1) if ground_truth.get("dbh_m") else None,
            "crown_diff_pct": round((crown_width - ground_truth["crown_width_m"]) / ground_truth["crown_width_m"] * 100, 1) if ground_truth.get("crown_width_m") else None,
        }

    return result


def calc_volume(dbh_m, height_m, species="阔叶树"):
    """二元材积公式 V = a * D^b * H^c (D in cm, H in m)"""
    dbh_cm = dbh_m * 100
    eq = VOLUME_EQUATIONS.get(species, VOLUME_EQUATIONS["阔叶树"])
    volume = eq["a"] * (dbh_cm ** eq["b"]) * (height_m ** eq["c"])
    return volume


def calc_carbon(dbh_m, height_m, species="阔叶树"):
    """碳储量 = 生物量 × 碳含量"""
    volume = calc_volume(dbh_m, height_m, species)
    is_conifer = species in ["马尾松", "杉木"]
    bef = BEF_CONIFER if is_conifer else BEF_BROADLEAF
    density = WOOD_DENSITY_CONIFER if is_conifer else WOOD_DENSITY_BROADLEAF
    biomass = volume * bef * density
    carbon = biomass * CARBON_FRACTION
    return {"volume_m3": round(volume, 4), "biomass_t": round(biomass, 4), "carbon_t": round(carbon, 4)}



def _safe_float(v, default=0):
    """安全转换为float，处理None、公式等"""
    try:
        return float(v)
    except (ValueError, TypeError):
        return default
def load_ground_truth(excel_path):
    """加载实测数据Excel"""
    wb = openpyxl.load_workbook(excel_path, data_only=True)
    ws = wb.active
    data = {}
    for row in ws.iter_rows(min_row=3, values_only=True):
        if not row[0]:
            continue
        try:
            tree_id = str(int(row[0]))
        except:
            tree_id = str(row[0])
        species = str(row[1]) if row[1] else "阔叶树"
        data[tree_id] = {
            "species": species,
            "longitude": _safe_float(row[2]),
            "latitude": _safe_float(row[3]),
            "elevation": _safe_float(row[4]),
            "height_m": _safe_float(row[5]),
            "dbh_m": _safe_float(row[6]),
            "crown_width_m": _safe_float(row[9]) if len(row) > 9 and row[9] else ((_safe_float(row[7]) + _safe_float(row[8])) / 2),
        }
    return data


def scan_tree_las_files(base_dir):
    """扫描所有单木LAS文件, 返回{tree_id: [las_paths]}"""
    base = Path(base_dir)
    trees = {}
    for las_file in base.rglob("*.las"):
        parent = las_file.parent.name
        tree_id = parent.replace("树木", "").replace("树", "")
        if tree_id not in trees:
            trees[tree_id] = []
        trees[tree_id].append(str(las_file))
    return trees


# === API 路由 ===

@app.route("/")
def index():
    return render_template("forestry.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    """上传LAS文件并分析"""
    if "file" not in request.files:
        return jsonify({"error": "请上传LAS文件"}), 400

    files = request.files.getlist("file")
    species = request.form.get("species", "阔叶树")
    gt_height = request.form.get("height_m", type=float)
    gt_dbh = request.form.get("dbh_m", type=float)
    gt_crown = request.form.get("crown_width_m", type=float)

    results = []
    for f in files:
        if not f.filename.endswith(".las"):
            continue
        tmp_path = Path("tmp") / f.filename
        tmp_path.parent.mkdir(exist_ok=True)
        f.save(str(tmp_path))

        gt = None
        if gt_height:
            gt = {"height_m": gt_height, "dbh_m": gt_dbh or 0, "crown_width_m": gt_crown or 0}

        params = extract_tree_params(tmp_path, gt)
        params["filename"] = f.filename
        params["species"] = species

        if params.get("dbh_m") and params.get("height_m"):
            carbon = calc_carbon(params["dbh_m"], params["height_m"], species)
            params.update(carbon)
            params["volume_equation"] = VOLUME_EQUATIONS.get(species, VOLUME_EQUATIONS["阔叶树"])["name"]

        results.append(params)
        tmp_path.unlink(missing_ok=True)

    return jsonify({"trees": results, "count": len(results)})


@app.route("/api/batch", methods=["POST"])
def batch_analyze():
    """批量处理：自动扫描树木文件夹 + 对比实测Excel"""
    data_dir = request.form.get("data_dir", r"G:\校园植物资源智能调查\树木单木切割点云las")
    excel_path = request.form.get("excel_path", r"G:\校园植物资源智能调查\校园植物资源智能调查记录表.xlsx")

    ground_truth = {}
    if os.path.exists(excel_path):
        ground_truth = load_ground_truth(excel_path)

    trees = scan_tree_las_files(data_dir)
    results = []

    for tree_id, las_paths in trees.items():
        gt = ground_truth.get(tree_id)
        species = gt["species"] if gt else "阔叶树"
        tree_result = {"tree_id": tree_id, "species": species, "files": []}

        for las_path in las_paths[:3]:  # 每棵树最多处理3个文件
            params = extract_tree_params(las_path, gt)
            params["filename"] = os.path.basename(las_path)
            if params.get("dbh_m") and params.get("height_m"):
                carbon = calc_carbon(params["dbh_m"], params["height_m"], species)
                params.update(carbon)

            tree_result["files"].append(params)

        if tree_result["files"]:
            tree_result["best"] = max(tree_result["files"],
                                       key=lambda x: (1 - abs(x.get("comparison", {}).get("height_diff_pct", 100) or 100) / 100)
                                       if x.get("comparison", {}).get("height_diff_pct") is not None else 0)
        results.append(tree_result)

    totals = {
        "total_trees": len(results),
        "total_volume": round(sum(r.get("best", {}).get("volume_m3", 0) for r in results), 4),
        "total_carbon": round(sum(r.get("best", {}).get("carbon_t", 0) for r in results), 4),
        "total_biomass": round(sum(r.get("best", {}).get("biomass_t", 0) for r in results), 4),
    }

    return jsonify({"results": results, "totals": totals})


@app.route("/api/pointcloud/<path:las_path>")
def pointcloud_data(las_path):
    """返回点云JSON数据供3D可视化"""
    full_path = Path("G:/校园植物资源智能调查/树木单木切割点云las") / las_path
    if not full_path.exists():
        # try direct path
        full_path = Path(las_path)

    try:
        las = laspy.read(str(full_path))
        n = min(50000, len(las.points))
        step = max(1, len(las.points) // n)
        pts = np.column_stack([las.x[::step], las.y[::step], las.z[::step]])
        z_min, z_max = pts[:, 2].min(), pts[:, 2].max()
        z_norm = (pts[:, 2] - z_min) / (z_max - z_min + 0.01)
        colors = np.column_stack([z_norm * 0.3 + 0.2, z_norm * 0.6 + 0.2, (1 - z_norm) * 0.6 + 0.2])

        return jsonify({
            "points": pts.tolist(),
            "colors": colors.tolist(),
            "count": len(pts),
            "bounds": {"x": [float(pts[:, 0].min()), float(pts[:, 0].max())],
                       "y": [float(pts[:, 1].min()), float(pts[:, 1].max())],
                       "z": [float(pts[:, 2].min()), float(pts[:, 2].max())]}
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/report", methods=["POST"])
def generate_report():
    """生成调查报告HTML"""
    data = request.json
    html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><title>林业调查报告</title>
<style>body{{font-family:'Microsoft YaHei',sans-serif;max-width:900px;margin:40px auto;padding:20px;color:#333}}
h1{{color:#2D5A3D;border-bottom:3px solid #4A7C59;padding-bottom:10px}}
h2{{color:#4A7C59;margin-top:30px}}
table{{width:100%;border-collapse:collapse;margin:15px 0}}
th{{background:#4A7C59;color:white;padding:10px;text-align:left}}
td{{padding:8px;border-bottom:1px solid #ddd}}
tr:hover{{background:#f5f5f5}}
.summary{{background:#E8F5E9;padding:20px;border-radius:10px;margin:20px 0}}
.highlight{{color:#E65100;font-weight:bold}}</style></head><body>
<h1>🌳 林业资源智能调查报告</h1>
<div class='summary'>
<h3>📊 汇总</h3><p>调查树木: <span class='highlight'>{data['totals']['total_trees']}株</span>
 | 总蓄积量: <span class='highlight'>{data['totals']['total_volume']} m³</span>
 | 总碳储量: <span class='highlight'>{data['totals']['total_carbon']} t</span>
 | 总生物量: <span class='highlight'>{data['totals']['total_biomass']} t</span></p></div>
<h2>📋 单木详情</h2><table><tr><th>编号</th><th>树种</th><th>树高(m)</th><th>胸径(cm)</th><th>蓄积量(m³)</th><th>碳储量(t)</th></tr>"""
    for r in data["results"]:
        b = r.get("best", {})
        html += f"<tr><td>{r['tree_id']}</td><td>{r['species']}</td><td>{b.get('height_m','-')}</td><td>{b.get('dbh_cm','-')}</td><td>{b.get('volume_m3','-')}</td><td>{b.get('carbon_t','-')}</td></tr>"
    html += "</table><p style='color:#999;margin-top:40px'>林业资源智能调查系统 自动生成</p></body></html>"
    return html


@app.route("/api/export_excel", methods=["POST"])
def export_excel():
    """导出Excel报告"""
    data = request.json
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "林业调查报告"
    ws.append(["树木编号", "树种", "树高(m)", "胸径(cm)", "冠幅(m)", "蓄积量(m³)", "生物量(t)", "碳储量(t)"])
    for r in data["results"]:
        b = r.get("best", {})
        ws.append([r["tree_id"], r["species"], b.get("height_m"), b.get("dbh_cm"),
                    b.get("crown_width_m"), b.get("volume_m3"), b.get("biomass_t"), b.get("carbon_t")])

    output = BytesIO()
    wb.save(output)
    output.seek(0)
    return send_file(output, mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                     as_attachment=True, download_name="林业调查报告.xlsx")


if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    app.run(host="0.0.0.0", port=5000, debug=True)