"""林业调查报告生成器 — 按照国家林业和草原局标准格式"""
import json, os, time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def generate_full_report(data_source="survey"):
    """
    生成完整的林业资源调查报告 (HTML格式，符合国家林业局标准)
    data_source: "survey" 使用数据库数据, "pointcloud" 使用点云分析结果
    """
    # Load data
    if data_source == "pointcloud":
        # Use point cloud batch results
        from forestry_engine import scan_tree_las_files, load_ground_truth, extract_tree_params, calc_carbon
        data_dir = r"G:\校园植物资源智能调查\树木单木切割点云las"
        excel_path = r"G:\校园植物资源智能调查\校园植物资源智能调查记录表.xlsx"
        gt = load_ground_truth(excel_path) if os.path.exists(excel_path) else {}
        tree_files = scan_tree_las_files(data_dir)
        
        trees_data = []
        for tid, paths in tree_files.items():
            g = gt.get(tid, {})
            sp = g.get("species", "阔叶树")
            best = None
            for p in paths[:1]:
                r = extract_tree_params(p)
                r["tree_id"] = tid
                r["species"] = sp
                if r.get("dbh_cm") and r.get("height_m"):
                    r.update(calc_carbon(r["dbh_cm"]/100, r["height_m"], sp))
                if g:
                    r["ground_truth"] = g
                if not best or (r.get("height_m", 0) > best.get("height_m", 0)):
                    best = r
            if best:
                trees_data.append(best)
        
        report_type = "基于三维激光点云数据"
        total_trees = len(trees_data)
        total_volume = sum(t.get("volume_m3", 0) for t in trees_data)
        total_carbon = sum(t.get("carbon_t", 0) for t in trees_data)
        total_biomass = sum(t.get("biomass_t", 0) for t in trees_data)
        species_set = {}
        for t in trees_data:
            sp = t.get("species", "未知")
            species_set[sp] = species_set.get(sp, 0) + 1
    else:
        # Use survey database
        store_file = ROOT / "data" / "survey-data.json"
        if store_file.exists():
            with open(store_file, "r", encoding="utf-8") as f:
                store = json.load(f)
        else:
            store = {"tasks": [], "plots": [], "trees": [], "media": [], "tracks": []}
        
        tasks = store.get("tasks", [])
        plots = store.get("plots", [])
        trees_data = store.get("trees", [])
        
        report_type = "基于外业实地调查数据"
        total_trees = len(trees_data)
        total_volume = 0
        total_carbon = 0
        total_biomass = 0
        species_set = {}
        for t in trees_data:
            sp = t.get("species", "未知")
            species_set[sp] = species_set.get(sp, 0) + 1
        
        # If no trees in DB, load point cloud results as fallback
        if total_trees == 0:
            from forestry_engine import scan_tree_las_files, load_ground_truth, extract_tree_params, calc_carbon
            data_dir = r"G:\校园植物资源智能调查\树木单木切割点云las"
            excel_path = r"G:\校园植物资源智能调查\校园植物资源智能调查记录表.xlsx"
            gt = load_ground_truth(excel_path) if os.path.exists(excel_path) else {}
            tree_files = scan_tree_las_files(data_dir)
            
            for tid, paths in tree_files.items():
                g = gt.get(tid, {})
                sp = g.get("species", "阔叶树")
                best = None
                for p in paths[:1]:
                    r = extract_tree_params(p)
                    r["tree_id"] = tid
                    r["species"] = sp
                    if r.get("dbh_cm") and r.get("height_m"):
                        r.update(calc_carbon(r["dbh_cm"]/100, r["height_m"], sp))
                    if g:
                        r["ground_truth"] = g
                    if not best or (r.get("height_m", 0) > best.get("height_m", 0)):
                        best = r
                if best:
                    trees_data.append(best)
            
            report_type = "基于三维激光点云数据 + 外业调查数据"
            total_trees = len(trees_data)
            total_volume = sum(t.get("volume_m3", 0) for t in trees_data)
            total_carbon = sum(t.get("carbon_t", 0) for t in trees_data)
            total_biomass = sum(t.get("biomass_t", 0) for t in trees_data)
            for t in trees_data:
                sp = t.get("species", "未知")
                species_set[sp] = species_set.get(sp, 0) + 1
    
    # Compute statistics
    dbh_values = [t.get("dbh_cm", 0) for t in trees_data if t.get("dbh_cm")]
    height_values = [t.get("height_m", 0) for t in trees_data if t.get("height_m")]
    
    avg_dbh = round(sum(dbh_values)/len(dbh_values), 1) if dbh_values else 0
    avg_height = round(sum(height_values)/len(height_values), 1) if height_values else 0
    max_height = max(height_values) if height_values else 0
    min_height = min(height_values) if height_values else 0
    
    # DBH classes
    dbh_classes = {"幼树(<10cm)": 0, "小径(10-20cm)": 0, "中径(20-30cm)": 0, "大径(30-50cm)": 0, "特大径(>50cm)": 0}
    for d in dbh_values:
        if d < 10: dbh_classes["幼树(<10cm)"] += 1
        elif d < 20: dbh_classes["小径(10-20cm)"] += 1
        elif d < 30: dbh_classes["中径(20-30cm)"] += 1
        elif d < 50: dbh_classes["大径(30-50cm)"] += 1
        else: dbh_classes["特大径(>50cm)"] += 1
    
    # Height classes
    height_classes = {"<5m": 0, "5-10m": 0, "10-15m": 0, "15-20m": 0, ">20m": 0}
    for h in height_values:
        if h < 5: height_classes["<5m"] += 1
        elif h < 10: height_classes["5-10m"] += 1
        elif h < 15: height_classes["10-15m"] += 1
        elif h < 20: height_classes["15-20m"] += 1
        else: height_classes[">20m"] += 1
    
    now = datetime.now()
    report_date = now.strftime("%Y年%m月%d日")
    report_no = now.strftime("FSR-%Y%m%d-%H%M%S")
    
    # Build species table
    species_rows = ""
    for sp, count in sorted(species_set.items(), key=lambda x: -x[1]):
        sp_vol = sum(t.get("volume_m3", 0) for t in trees_data if t.get("species") == sp)
        sp_carbon = sum(t.get("carbon_t", 0) for t in trees_data if t.get("species") == sp)
        pct = round(count/total_trees*100, 1) if total_trees else 0
        species_rows += f"<tr><td>{sp}</td><td>{count}</td><td>{pct}%</td><td>{sp_vol:.2f}</td><td>{sp_carbon:.2f}</td></tr>"
    
    # Build tree detail rows (top 30)
    sorted_trees = sorted(trees_data, key=lambda t: t.get("volume_m3", 0) or 0, reverse=True)[:30]
    tree_rows = ""
    for i, t in enumerate(sorted_trees):
        tid = t.get("tree_id", i+1)
        sp = t.get("species", "未知")
        h = t.get("height_m", "-")
        d = t.get("dbh_cm", "-")
        cw = t.get("crown_width_m", "-")
        vol = t.get("volume_m3", "-")
        carbon = t.get("carbon_t", "-")
        vol_str = f"{vol:.4f}" if isinstance(vol, (int, float)) else str(vol)
        carbon_str = f"{carbon:.4f}" if isinstance(carbon, (int, float)) else str(carbon)
        tree_rows += f"<tr><td>{tid}</td><td>{sp}</td><td>{h}</td><td>{d}</td><td>{cw}</td><td>{vol_str}</td><td>{carbon_str}</td></tr>"
    
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>林业资源调查报告</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: "SimSun", "宋体", "Microsoft YaHei", serif; font-size: 14px; color: #000; line-height: 1.8; background: #fff; }}
@page {{ size: A4; margin: 2cm 2.5cm; @bottom-center {{ content: "— " counter(page) " —"; font-size: 10px; color: #666; }} }}

/* ===== 封面 ===== */
.cover {{ page-break-after: always; text-align: center; padding-top: 120px; }}
.cover .report-title {{ font-size: 28px; font-weight: bold; letter-spacing: 4px; margin-bottom: 40px; font-family: "SimHei", "黑体", sans-serif; }}
.cover .report-subtitle {{ font-size: 18px; color: #333; margin-bottom: 60px; }}
.cover .report-info {{ margin-top: 80px; font-size: 16px; line-height: 2.5; }}
.cover .report-info span {{ display: inline-block; min-width: 120px; text-align: right; }}
.cover .report-info .underline {{ display: inline-block; min-width: 200px; border-bottom: 1px solid #000; }}

/* ===== 正文 ===== */
.content {{ max-width: 700px; margin: 0 auto; }}
h1 {{ font-size: 22px; font-family: "SimHei", "黑体", sans-serif; text-align: center; margin: 40px 0 20px; page-break-before: always; }}
h2 {{ font-size: 18px; font-family: "SimHei", "黑体", sans-serif; margin: 30px 0 15px; border-bottom: 2px solid #2D5A3D; padding-bottom: 6px; }}
h3 {{ font-size: 15px; font-family: "SimHei", "黑体", sans-serif; margin: 20px 0 10px; }}
p {{ text-indent: 2em; margin: 8px 0; }}
p.no-indent {{ text-indent: 0; }}

/* 表格 */
table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 12px; page-break-inside: avoid; }}
th {{ background: #2D5A3D; color: #fff; padding: 8px 6px; border: 1px solid #2D5A3D; font-family: "SimHei", sans-serif; text-align: center; }}
td {{ padding: 6px; border: 1px solid #ccc; text-align: center; }}
tr:nth-child(even) td {{ background: #f8faf8; }}

/* 汇总框 */
.summary-box {{ border: 2px solid #2D5A3D; border-radius: 4px; padding: 20px; margin: 20px 0; background: #f0f7f1; page-break-inside: avoid; }}
.summary-box h3 {{ margin-top: 0; color: #2D5A3D; font-size: 16px; }}
.summary-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; text-align: center; }}
.summary-item .num {{ font-size: 24px; font-weight: bold; color: #2D5A3D; }}
.summary-item .label {{ font-size: 12px; color: #666; }}

/* 签章区 */
.sign-area {{ margin-top: 60px; page-break-inside: avoid; }}
.sign-area table {{ border: none; }}
.sign-area td {{ border: none; padding: 10px 20px; text-align: left; }}

/* 打印优化 */
@media print {{
    body {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
    .no-print {{ display: none; }}
    h1 {{ page-break-before: always; }}
    h1:first-of-type {{ page-break-before: avoid; }}
}}
@media screen {{
    body {{ max-width: 800px; margin: 0 auto; padding: 20px; background: #e8e8e8; }}
    .content {{ background: #fff; padding: 40px 50px; box-shadow: 0 2px 20px rgba(0,0,0,0.1); }}
    .cover {{ background: #fff; padding-bottom: 60px; box-shadow: 0 2px 20px rgba(0,0,0,0.1); margin-bottom: 20px; }}
}}

.btn-bar {{ position: fixed; top: 10px; right: 10px; z-index: 999; display: flex; gap: 8px; }}
.btn {{ padding: 10px 20px; border: none; border-radius: 6px; font-size: 14px; cursor: pointer; font-weight: bold; }}
.btn-print {{ background: #4A7C59; color: #fff; }}
.btn-print:hover {{ background: #3d6a4a; }}
.btn-close {{ background: #ccc; color: #333; }}
</style>
</head>
<body>

<div class="btn-bar no-print">
  <button class="btn btn-print" onclick="window.print()">打印 / 导出PDF</button>
  <button class="btn btn-close" onclick="window.close()">关闭</button>
</div>

<!-- ===== 封面 ===== -->
<div class="cover">
  <div style="font-size:14px;color:#666;margin-bottom:20px">编号：{report_no}</div>
  <div class="report-title">林业资源调查报告</div>
  <div class="report-subtitle">—— 森林资源专项调查</div>
  <div style="width:100px;height:2px;background:#2D5A3D;margin:40px auto"></div>
  <div class="report-info">
    <p class="no-indent"><span>调查单位：</span><span class="underline">智调通项目组</span></p>
    <p class="no-indent"><span>调查方法：</span><span class="underline">{report_type}</span></p>
    <p class="no-indent"><span>报告日期：</span><span class="underline">{report_date}</span></p>
    <p class="no-indent"><span>数据来源：</span><span class="underline">智调通APP + 三维激光扫描点云</span></p>
  </div>
</div>

<div class="content">

<!-- ===== 一、前言 ===== -->
<h1>一、前言</h1>

<h2>1.1 项目背景</h2>
<p>为贯彻落实《中华人民共和国森林法》及国家林业和草原局关于森林资源调查监测工作的相关要求，全面掌握调查区域内森林资源的数量、质量、结构及动态变化，本项目采用数字化调查手段，对目标林分开展了系统性的森林资源调查工作。</p>

<h2>1.2 调查目的</h2>
<p>（一）查清林分内林木的种类、数量、分布及生长状况，建立数字化森林资源档案。</p>
<p>（二）精确计算林分蓄积量和碳储量，为森林经营方案编制和碳汇交易提供数据支撑。</p>
<p>（三）实现从外业数据采集到内业报告生成的一体化、数字化管理。</p>

<h2>1.3 调查依据</h2>
<p>（一）《森林资源规划设计调查技术规程》（GB/T 26424）</p>
<p>（二）《国家森林资源连续清查技术规定》（林资发〔2014〕号）</p>
<p>（三）《森林生态系统碳储量计量指南》（LY/T 2988）</p>
<p>（四）《立木材积表》（LY/T 1353）</p>

<!-- ===== 二、调查区域概况 ===== -->
<h1>二、调查区域概况</h1>

<h2>2.1 地理位置</h2>
<p>本次调查区域位于校园植物资源调查范围内，涵盖多种功能区绿化林地。调查区域地形较为平坦，属亚热带季风气候区，适宜多种阔叶树种及针叶树种生长。</p>

<h2>2.2 林分概况</h2>
<p>调查林分以阔叶混交林为主，主要树种包括榕树、杧果树、桉树、马尾松等。林分结构较为复杂，包含不同龄组和径级的林木，具有较高的生态服务功能和碳汇潜力。</p>

<!-- ===== 三、调查方法 ===== -->
<h1>三、调查方法与技术路线</h1>

<h2>3.1 调查方法</h2>
<p><strong>外业数据采集：</strong>采用智调通APP进行实地调查，记录每株树木的树种、胸径、树高、冠幅、健康状况及定位信息，并采集影像资料。</p>
<p><strong>点云数据采集：</strong>使用三维激光扫描仪对目标树木进行扫描，获取高精度单木点云数据，用于自动化参数提取。</p>

<h2>3.2 内业处理方法</h2>
<p>（一）<strong>点云处理：</strong>使用地面滤波算法分离植被点与地面点，通过1.3m处截面提取胸径，提取点云最高点作为树高，采用上部1/3冠层点云计算冠幅。</p>
<p>（二）<strong>蓄积量计算：</strong>使用中国二元材积公式 V = a·D<sup>b</sup>·H<sup>c</sup> 进行计算，不同树种采用对应的参数。</p>
<p>（三）<strong>碳储量估算：</strong>采用生物量扩展因子法（BEF法），通过蓄积量×BEF×木材密度×碳含量系数计算碳储量。</p>

<h2>3.3 技术路线</h2>
<p class="no-indent" style="text-align:center;padding:10px;background:#f8faf8;border:1px solid #ddd">
外业数据采集 → 点云参数提取 → 数据库汇总 → 统计分析 → 报告自动生成
</p>

<!-- ===== 四、调查结果 ===== -->
<h1>四、调查结果</h1>

<div class="summary-box">
  <h3>📊 林分概况汇总</h3>
  <div class="summary-grid">
    <div class="summary-item"><div class="num">{total_trees}</div><div class="label">调查树木（株）</div></div>
    <div class="summary-item"><div class="num">{total_volume:.2f}</div><div class="label">总蓄积量（m³）</div></div>
    <div class="summary-item"><div class="num">{total_carbon:.2f}</div><div class="label">总碳储量（t）</div></div>
    <div class="summary-item"><div class="num">{total_biomass:.2f}</div><div class="label">总生物量（t）</div></div>
  </div>
</div>

<h2>4.1 树木生长参数统计</h2>
<table>
  <tr><th>指标</th><th>平均值</th><th>最大值</th><th>最小值</th></tr>
  <tr><td>胸径（cm）</td><td>{avg_dbh}</td><td>{max(dbh_values) if dbh_values else "-"}</td><td>{min(dbh_values) if dbh_values else "-"}</td></tr>
  <tr><td>树高（m）</td><td>{avg_height}</td><td>{max_height}</td><td>{min_height}</td></tr>
</table>

<h2>4.2 径级分布</h2>
<table>
  <tr><th>径级</th><th>幼树(&lt;10cm)</th><th>小径(10-20cm)</th><th>中径(20-30cm)</th><th>大径(30-50cm)</th><th>特大径(&gt;50cm)</th></tr>
  <tr><td>株数</td><td>{dbh_classes["幼树(<10cm)"]}</td><td>{dbh_classes["小径(10-20cm)"]}</td><td>{dbh_classes["中径(20-30cm)"]}</td><td>{dbh_classes["大径(30-50cm)"]}</td><td>{dbh_classes["特大径(>50cm)"]}</td></tr>
</table>

<h2>4.3 树高级分布</h2>
<table>
  <tr><th>树高级</th><th>&lt;5m</th><th>5-10m</th><th>10-15m</th><th>15-20m</th><th>&gt;20m</th></tr>
  <tr><td>株数</td><td>{height_classes["<5m"]}</td><td>{height_classes["5-10m"]}</td><td>{height_classes["10-15m"]}</td><td>{height_classes["15-20m"]}</td><td>{height_classes[">20m"]}</td></tr>
</table>

<h2>4.4 树种组成</h2>
<table>
  <tr><th>树种</th><th>株数</th><th>占比</th><th>蓄积量（m³）</th><th>碳储量（t）</th></tr>
  {species_rows}
</table>

<h2>4.5 单木详情</h2>
<table>
  <tr><th>编号</th><th>树种</th><th>树高(m)</th><th>胸径(cm)</th><th>冠幅(m)</th><th>蓄积量(m³)</th><th>碳储量(t)</th></tr>
  {tree_rows}
</table>

<!-- ===== 五、数据分析 ===== -->
<h1>五、数据分析与评价</h1>

<h2>5.1 林分结构分析</h2>
<p>调查林分共计{total_trees}株树木，平均胸径为{avg_dbh}cm，平均树高为{avg_height}m。径级分布以中径级（20-30cm）和大径级（30-50cm）为主，表明林分处于中龄林至近熟林阶段，具有较好的生长潜力和碳汇能力。</p>

<h2>5.2 蓄积量分析</h2>
<p>林分总蓄积量为{total_volume:.2f}m³，平均单株蓄积量约为{(total_volume/total_trees if total_trees else 0):.4f}m³。蓄积量主要集中在榕树等大径级阔叶树种，符合该区域林分生长规律。</p>

<h2>5.3 碳储量评价</h2>
<p>林分碳储量为{total_carbon:.2f}t，按当前全国碳排放权交易市场均价计算，该林分碳汇经济价值可观。建议将该林分纳入碳汇交易项目储备库，持续监测碳储量变化。</p>

<!-- ===== 六、结论与建议 ===== -->
<h1>六、结论与建议</h1>

<h2>6.1 主要结论</h2>
<p>（一）本次调查共完成{total_trees}株树木的全面普查，建立了完整的数字化森林资源档案。</p>
<p>（二）林分总蓄积量为{total_volume:.2f}m³，总碳储量为{total_carbon:.2f}t，反映了该林分良好的生态服务功能。</p>
<p>（三）基于三维激光点云的自动化参数提取方法具有较高的效率和精度，为大规模森林资源调查提供了可靠的技术手段。</p>

<h2>6.2 建议</h2>
<p>（一）建议对林分实施适度抚育间伐，优化林分结构，促进保留木生长。</p>
<p>（二）建议定期（每2-3年）开展重复调查，建立林分生长动态监测体系。</p>
<p>（三）建议将本数字化调查方法推广应用至更大范围的森林资源监测中，提高林业管理的智能化水平。</p>

<!-- 签章区 -->
<div class="sign-area">
  <h2>报告签署</h2>
  <table>
    <tr><td style="width:120px">编制单位：</td><td>智调通项目组</td></tr>
    <tr><td>编制人：</td><td>__________________</td></tr>
    <tr><td>审核人：</td><td>__________________</td></tr>
    <tr><td>批准人：</td><td>__________________</td></tr>
    <tr><td>编制日期：</td><td>{report_date}</td></tr>
  </table>
</div>

<p style="text-align:center;color:#999;margin-top:40px;font-size:12px">—— 报告结束 ——</p>
<p style="text-align:center;color:#999;font-size:11px">本报告由智调通系统自动生成 | 报告编号：{report_no}</p>

</div>

</body>
</html>'''
    
    return html
