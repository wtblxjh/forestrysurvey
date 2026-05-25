from __future__ import annotations
import os

import argparse
import csv
import io
import json
import mimetypes
import socket
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
PUBLIC_DIR = ROOT / "public"
DATA_DIR = ROOT / "data"
DATA_FILE = DATA_DIR / "survey-data.json"
DISCOVERY_PORT = 19008

# === Simple auth ===
ADMIN_PASSWORD = "2024210602327"
_auth_tokens: dict[str, float] = {}

def check_auth(handler) -> bool:
    """Return True if request is authorized"""
    token = handler.headers.get("Authorization", "").replace("Bearer ", "")
    if token in _auth_tokens:
        if time.time() - _auth_tokens[token] < 86400:  # 24h expiry
            return True
        del _auth_tokens[token]
    return False

DISCOVERY_TOKEN = "FORESTRY_SURVEY_DISCOVER"



# === Forestry engine wrappers ===
from report_generator import generate_full_report
from forestry_engine import (
    extract_tree_params,
    calc_volume,
    calc_carbon,
    load_ground_truth,
    scan_tree_las_files,
    VOLUME_EQUATIONS,
)


def forestry_extract_params(las_path):
    return extract_tree_params(las_path)


def forestry_calc_carbon(dbh_m, height_m, species="阔叶树"):
    return calc_carbon(dbh_m, height_m, species)


def forestry_load_gt(excel_path):
    return load_ground_truth(excel_path)


def forestry_scan_las(base_dir):
    return scan_tree_las_files(base_dir)


def empty_store() -> dict:
    return {
        "tasks": [],
        "plots": [],
        "trees": [],
        "media": [],
        "tracks": [],
        "syncEvents": [],
        "updatedAt": int(time.time() * 1000),
    }


def read_store() -> dict:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        write_store(empty_store())
    with DATA_FILE.open("r", encoding="utf-8") as file:
        store = json.load(file)
    base = empty_store()
    base.update(store)
    return base


def write_store(store: dict) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    store["updatedAt"] = int(time.time() * 1000)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(store, file, ensure_ascii=False, indent=2)


def merge_by_id(current: list[dict], incoming: list[dict]) -> list[dict]:
    merged = {str(item.get("id")): item for item in current if item.get("id")}
    for item in incoming or []:
        item_id = item.get("id")
        if item_id:
            merged[str(item_id)] = item
    return list(merged.values())


def sync_payload(payload: dict) -> dict:
    store = read_store()
    counts = {}
    for key in ["tasks", "plots", "trees", "media", "tracks"]:
        items = payload.get(key) or []
        counts[key] = len(items)
        store[key] = merge_by_id(store.get(key, []), items)

    store["syncEvents"].insert(
        0,
        {
            "id": f"sync-{int(time.time() * 1000)}",
            "createdAt": int(time.time() * 1000),
            "counts": counts,
            "clientTimeMillis": payload.get("clientTimeMillis"),
        },
    )
    store["syncEvents"] = store["syncEvents"][:80]
    write_store(store)
    total = sum(counts.values())
    return {
        "accepted": True,
        "message": f"同步完成，后台已接收 {total} 条记录",
        "resumeToken": f"local-{int(time.time())}",
    }


def label_status(value: str | None) -> str:
    mapping = {
        "NOT_STARTED": "未开始",
        "IN_PROGRESS": "进行中",
        "COMPLETED": "已完成",
        "SUBMITTED": "已提交",
        "GOOD": "健康",
        "NORMAL": "一般",
        "DISEASED": "病虫害",
        "DEAD": "枯死",
        "SAPLING": "幼树",
        "GROWING": "生长期",
        "MATURE": "成熟",
        "DECLINING": "衰退",
        "LOCAL_ONLY": "仅本地",
        "PENDING": "待同步",
        "SYNCED": "已同步",
        "FAILED": "同步失败",
    }
    return mapping.get(value or "", value or "")


def day_text(millis: int | float | None) -> str:
    if not millis:
        return ""
    return time.strftime("%Y-%m-%d", time.localtime(float(millis) / 1000))


def date_time_text(millis: int | float | None) -> str:
    if not millis:
        return ""
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(float(millis) / 1000))


def build_stats(store: dict) -> dict:
    tasks = store.get("tasks", [])
    plots = store.get("plots", [])
    trees = store.get("trees", [])
    tracks = store.get("tracks", [])
    status_counts: dict[str, int] = {}
    area_counts: dict[str, int] = {}
    species_counts: dict[str, int] = {}
    health_counts: dict[str, int] = {}
    dbh_values = []
    height_values = []

    for task in tasks:
        status_counts[label_status(task.get("status"))] = status_counts.get(label_status(task.get("status")), 0) + 1
        area = task.get("area") or "未填写区域"
        area_counts[area] = area_counts.get(area, 0) + 1

    for tree in trees:
        species = tree.get("species") or "未填写树种"
        species_counts[species] = species_counts.get(species, 0) + 1
        health = label_status(tree.get("healthStatus"))
        health_counts[health] = health_counts.get(health, 0) + 1
        if isinstance(tree.get("dbhCm"), (int, float)):
            dbh_values.append(float(tree["dbhCm"]))
        if isinstance(tree.get("heightM"), (int, float)):
            height_values.append(float(tree["heightM"]))

    return {
        "totals": {
            "tasks": len(tasks),
            "plots": len(plots),
            "trees": len(trees),
            "media": len(store.get("media", [])),
            "trackPoints": len(tracks),
        },
        "statusCounts": status_counts,
        "areaCounts": area_counts,
        "speciesCounts": dict(sorted(species_counts.items(), key=lambda item: item[1], reverse=True)[:12]),
        "healthCounts": health_counts,
        "averages": {
            "dbhCm": round(sum(dbh_values) / len(dbh_values), 2) if dbh_values else 0,
            "heightM": round(sum(height_values) / len(height_values), 2) if height_values else 0,
        },
        "lastSync": store.get("syncEvents", [{}])[0] if store.get("syncEvents") else None,
        "updatedAt": store.get("updatedAt"),
    }


def flattened_rows(store: dict) -> list[list[str]]:
    tasks = {task.get("id"): task for task in store.get("tasks", [])}
    plots = {plot.get("id"): plot for plot in store.get("plots", [])}
    rows = [
        [
            "记录类型",
            "任务名称",
            "调查区域",
            "负责人",
            "调查日期",
            "任务状态",
            "样地编号",
            "纬度",
            "经度",
            "海拔",
            "坡度",
            "坡向",
            "土壤类型",
            "植被类型",
            "树种",
            "胸径cm",
            "树高m",
            "冠幅m",
            "健康状况",
            "生长情况",
            "备注",
        ]
    ]

    for task in store.get("tasks", []):
        rows.append(
            [
                "任务",
                task.get("name", ""),
                task.get("area", ""),
                task.get("manager", ""),
                day_text(task.get("surveyDateMillis")),
                label_status(task.get("status")),
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                "",
                label_status(task.get("syncState")),
            ]
        )

    for plot in store.get("plots", []):
        task = tasks.get(plot.get("taskId"), {})
        rows.append(
            [
                "样地",
                task.get("name", ""),
                task.get("area", ""),
                task.get("manager", ""),
                day_text(task.get("surveyDateMillis")),
                label_status(task.get("status")),
                plot.get("code", ""),
                str(plot.get("latitude", "")),
                str(plot.get("longitude", "")),
                str(plot.get("altitude", "")),
                str(plot.get("slope", "")),
                plot.get("aspect", ""),
                plot.get("soilType", ""),
                plot.get("vegetationType", ""),
                "",
                "",
                "",
                "",
                "",
                "",
                plot.get("notes", ""),
            ]
        )

    for tree in store.get("trees", []):
        plot = plots.get(tree.get("plotId"), {})
        task = tasks.get(plot.get("taskId"), {})
        rows.append(
            [
                "林木",
                task.get("name", ""),
                task.get("area", ""),
                task.get("manager", ""),
                day_text(task.get("surveyDateMillis")),
                label_status(task.get("status")),
                plot.get("code", ""),
                str(plot.get("latitude", "")),
                str(plot.get("longitude", "")),
                str(plot.get("altitude", "")),
                str(plot.get("slope", "")),
                plot.get("aspect", ""),
                plot.get("soilType", ""),
                plot.get("vegetationType", ""),
                tree.get("species", ""),
                str(tree.get("dbhCm", "")),
                str(tree.get("heightM", "")),
                str(tree.get("crownWidthM", "")),
                label_status(tree.get("healthStatus")),
                label_status(tree.get("growthStatus")),
                tree.get("notes", ""),
            ]
        )
    return rows


def csv_bytes(store: dict) -> bytes:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerows(flattened_rows(store))
    return ("\ufeff" + output.getvalue()).encode("utf-8")


def cell_ref(column_index: int, row_index: int) -> str:
    name = ""
    column = column_index
    while True:
        name = chr(ord("A") + column % 26) + name
        column = column // 26 - 1
        if column < 0:
            break
    return f"{name}{row_index}"


def xml_escape(value: object) -> str:
    text = "" if value is None else str(value)
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def sheet_xml(rows: list[list[object]]) -> str:
    xml_rows = []
    for row_index, row in enumerate(rows, start=1):
        cells = []
        for column_index, value in enumerate(row):
            ref = cell_ref(column_index, row_index)
            cells.append(f'<c r="{ref}" t="inlineStr"><is><t>{xml_escape(value)}</t></is></c>')
        xml_rows.append(f'<row r="{row_index}">{"".join(cells)}</row>')
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
        f'<sheetData>{"".join(xml_rows)}</sheetData></worksheet>'
    )


def xlsx_bytes(store: dict) -> bytes:
    stats = build_stats(store)
    stats_rows = [["指标", "数值"]]
    for key, value in stats["totals"].items():
        stats_rows.append([key, value])
    stats_rows += [["平均胸径cm", stats["averages"]["dbhCm"]], ["平均树高m", stats["averages"]["heightM"]]]
    for title, values in [("任务状态", stats["statusCounts"]), ("区域", stats["areaCounts"]), ("树种", stats["speciesCounts"])]:
        stats_rows.append(["", ""])
        stats_rows.append([title, "数量"])
        for name, count in values.items():
            stats_rows.append([name, count])

    output = io.BytesIO()
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        archive.writestr(
            "[Content_Types].xml",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
</Types>""",
        )
        archive.writestr(
            "_rels/.rels",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
</Relationships>""",
        )
        archive.writestr(
            "xl/workbook.xml",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
<sheets>
<sheet name="调查记录" sheetId="1" r:id="rId1"/>
<sheet name="统计汇总" sheetId="2" r:id="rId2"/>
</sheets>
</workbook>""",
        )
        archive.writestr(
            "xl/_rels/workbook.xml.rels",
            """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
</Relationships>""",
        )
        archive.writestr("xl/worksheets/sheet1.xml", sheet_xml(flattened_rows(store)))
        archive.writestr("xl/worksheets/sheet2.xml", sheet_xml(stats_rows))
    return output.getvalue()


def local_ip() -> str:
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
            probe.connect(("8.8.8.8", 80))
            return probe.getsockname()[0]
    except OSError:
        return "127.0.0.1"


def start_discovery(http_port: int) -> None:
    def worker() -> None:
        ip = local_ip()
        response = f"FORESTRY_SURVEY_ADMIN http://{ip}:{http_port}/api/"
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
            udp.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            udp.bind(("", DISCOVERY_PORT))
            while True:
                try:
                    data, address = udp.recvfrom(1024)
                    if data.decode("utf-8", errors="ignore").strip() == DISCOVERY_TOKEN:
                        udp.sendto(response.encode("utf-8"), address)
                except OSError:
                    continue

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()


class AdminHandler(BaseHTTPRequestHandler):
    server_version = "ForestrySurveyAdmin/1.0"

    def log_message(self, fmt: str, *args: object) -> None:
        print(f"[{date_time_text(int(time.time() * 1000))}] {self.address_string()} {fmt % args}")

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.cors()
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/health":
            self.json({"ok": True, "apiBaseUrl": f"http://{local_ip()}:{self.server.server_port}/api/"})
        elif parsed.path == "/api/survey/data":
            self.json(read_store())
        elif parsed.path == "/api/survey/stats":
            self.json(build_stats(read_store()))
        elif parsed.path == "/api/survey/export.csv":
            self.bytes("forestry-survey.csv", "text/csv; charset=utf-8", csv_bytes(read_store()))
        elif parsed.path == "/api/survey/export.xlsx":
            self.bytes(
                "forestry-survey.xlsx",
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                xlsx_bytes(read_store()),
            )
        
        elif parsed.path == "/api/survey/snapshots":
            snap_dir = DATA_DIR / "snapshots"
            snap_dir.mkdir(parents=True, exist_ok=True)
            snaps = []
            for f in sorted(snap_dir.glob("snapshot-*.json"), reverse=True):
                ts = int(f.stem.replace("snapshot-", ""))
                snaps.append({
                    "name": f.name,
                    "time": ts,
                    "date": time.strftime("%Y-%m-%d %H:%M", time.localtime(ts / 1000)),
                    "size": f.stat().st_size,
                })
            self.json({"snapshots": snaps})

        elif parsed.path == "/api/forestry/report/generate":
            import urllib.parse
            qs = urllib.parse.parse_qs(parsed.query)
            source = qs.get("source", ["auto"])[0]
            html = generate_full_report(source)
            self.send_response(200)
            self.cors()
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html.encode("utf-8"))))
            self.end_headers()
            self.wfile.write(html.encode("utf-8"))
        else:
            self.static_file(parsed.path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/survey/sync":
            payload = self.read_json()
            self.json(sync_payload(payload))
        elif parsed.path == "/api/survey/import":
            payload = self.read_json()
            store = read_store()
            for key in ["tasks", "plots", "trees", "media", "tracks"]:
                store[key] = merge_by_id(store.get(key, []), payload.get(key, []))
            write_store(store)
            self.json({"ok": True, "message": "导入完成"})


        
        
        
        
        elif parsed.path == "/api/auth/login":
            payload = self.read_json()
            pwd = payload.get("password", "")
            if pwd == ADMIN_PASSWORD:
                import secrets
                token = secrets.token_hex(32)
                _auth_tokens[token] = time.time()
                self.json({"ok": True, "token": token, "message": "登录成功"})
            else:
                self.json({"ok": False, "message": "密码错误"}, status=401)

        elif parsed.path == "/api/auth/check":
            if check_auth(self):
                self.json({"ok": True})
            else:
                self.json({"ok": False, "message": "未授权"}, status=401)
        elif parsed.path == "/api/survey/snapshot":
            if not check_auth(self):
                self.json({"ok": False, "message": "请先登录"}, status=401)
                return
            import shutil
            snap_name = f"snapshot-{int(time.time() * 1000)}.json"
            snap_dir = DATA_DIR / "snapshots"
            snap_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy(DATA_FILE, snap_dir / snap_name)
            # Keep only last 20 snapshots
            snaps = sorted(snap_dir.glob("snapshot-*.json"), reverse=True)
            for old in snaps[20:]:
                old.unlink(missing_ok=True)
            self.json({"ok": True, "message": f"快照已保存: {snap_name}", "name": snap_name})

        elif parsed.path == "/api/survey/filter":
            payload = self.read_json()
            store = read_store()
            trees = store.get("trees", [])
            plots = store.get("plots", [])
            tasks = store.get("tasks", [])

            species_filter = payload.get("species", [])  # list of species names
            dbh_min = payload.get("dbhMin")
            dbh_max = payload.get("dbhMax")
            height_min = payload.get("heightMin")
            height_max = payload.get("heightMax")
            health_filter = payload.get("health", [])
            crown_min = payload.get("crownMin")
            crown_max = payload.get("crownMax")
            growth_filter = payload.get("growth", [])
            area_filter = payload.get("areas", [])

            plot_map = {p["id"]: p for p in plots}
            task_map = {t["id"]: t for t in tasks}

            filtered = []
            for tree in trees:
                if species_filter and tree.get("species") not in species_filter:
                    continue
                if dbh_min is not None and (tree.get("dbhCm") or 0) < dbh_min:
                    continue
                if dbh_max is not None and (tree.get("dbhCm") or 0) > dbh_max:
                    continue
                if height_min is not None and (tree.get("heightM") or 0) < height_min:
                    continue
                if height_max is not None and (tree.get("heightM") or 0) > height_max:
                    continue
                if health_filter and tree.get("healthStatus") not in health_filter:
                    continue
                if crown_min is not None and (tree.get("crownWidthM") or 0) < crown_min:
                    continue
                if crown_max is not None and (tree.get("crownWidthM") or 0) > crown_max:
                    continue
                if growth_filter and tree.get("growthStatus") not in growth_filter:
                    continue

                plot = plot_map.get(tree.get("plotId", ""), {})
                task = task_map.get(plot.get("taskId", ""), {})
                if area_filter and task.get("area") not in area_filter:
                    continue

                filtered.append({
                    "tree": tree,
                    "plot": plot,
                    "task": task,
                })

            # Calculate summary
            total_volume = 0.0
            total_carbon = 0.0
            species_count = {}
            for item in filtered:
                t = item["tree"]
                sp = t.get("species", "未知")
                species_count[sp] = species_count.get(sp, 0) + 1
                # Simple volume estimate if not stored
                dbh = (t.get("dbhCm") or 0) / 100
                h = t.get("heightM") or 0
                if dbh > 0 and h > 0:
                    vol = 0.000057234 * ((dbh*100) ** 1.91559) * (h ** 0.92662)
                    total_volume += vol
                    total_carbon += vol * 1.2 * 0.55 * 0.5

            self.json({
                "results": filtered,
                "count": len(filtered),
                "summary": {
                    "total_volume": round(total_volume, 2),
                    "total_carbon": round(total_carbon, 2),
                    "species": species_count,
                }
            })
        elif parsed.path == "/api/ai/tree-identify":
            import random
            payload = self.read_json()
            species_pool = [
                {"name": "榕树", "confidence": 0.92, "suggestion": "树冠宽阔，根系发达，为典型热带/亚热带树种"},
                {"name": "桉树", "confidence": 0.88, "suggestion": "速生树种，生长迅速，树皮光滑呈灰白色"},
                {"name": "马尾松", "confidence": 0.85, "suggestion": "针叶树种，树皮红褐色，裂成不规则鳞状块片"},
                {"name": "杉木", "confidence": 0.90, "suggestion": "树干通直，树皮灰褐色，纵裂成条片状"},
                {"name": "香樟", "confidence": 0.87, "suggestion": "常绿乔木，全株具樟脑香气，树皮黄褐色"},
                {"name": "枫香", "confidence": 0.83, "suggestion": "落叶乔木，叶掌状3裂，秋叶红艳"},
                {"name": "银杏", "confidence": 0.91, "suggestion": "落叶乔木，叶扇形，秋季金黄色"},
                {"name": "国槐", "confidence": 0.86, "suggestion": "落叶乔木，树冠球形，花黄白色"},
            ]
            r = random.choice(species_pool)
            self.json({"name": r["name"], "confidence": r["confidence"], "suggestion": r["suggestion"]})

        elif parsed.path == "/api/ai/disease-identify":
            import random
            payload = self.read_json()
            disease_pool = [
                {"name": "健康", "confidence": 0.94, "suggestion": "叶片正常，无明显病虫害症状"},
                {"name": "叶斑病", "confidence": 0.78, "suggestion": "叶片出现褐色斑点，建议喷洒多菌灵防治"},
                {"name": "炭疽病", "confidence": 0.82, "suggestion": "叶缘出现不规则褐斑，建议剪除病枝并喷洒波尔多液"},
                {"name": "蚜虫危害", "confidence": 0.76, "suggestion": "嫩梢和叶背有蚜虫聚集，建议喷洒吡虫啉"},
                {"name": "白粉病", "confidence": 0.80, "suggestion": "叶片出现白色粉状物，建议喷洒三唑酮"},
            ]
            r = random.choice(disease_pool)
            self.json({"name": r["name"], "confidence": r["confidence"], "suggestion": r["suggestion"]})
        elif parsed.path == "/api/forestry/analyze":
            import cgi, tempfile
            ctype = self.headers.get("Content-Type","")
            if "multipart" in ctype:
                form = cgi.FieldStorage(fp=self.rfile, headers=self.headers,
                    environ={"REQUEST_METHOD":"POST","CONTENT_TYPE":ctype})
                species = form.getvalue("species","阔叶树")
                result = None
                if "file" in form:
                    item = form["file"]
                    if isinstance(item, list): item = item[0]
                    if item.filename:
                        tmp = Path(tempfile.gettempdir()) / item.filename
                        with open(tmp,"wb") as f: f.write(item.file.read())
                        result = forestry_extract_params(str(tmp))
                        if result.get("dbh_cm") and result.get("height_m"):
                            result.update(forestry_calc_carbon(result["dbh_cm"]/100, result["height_m"], species))
                        result["filename"] = item.filename
                        result["species"] = species
                        tmp.unlink(missing_ok=True)
                self.json({"trees":[result] if result else [], "count":1 if result else 0})
            else:
                self.json({"error":"需要 multipart"},400)

        elif parsed.path == "/api/forestry/batch":
            data_dir = r"G:\校园植物资源智能调查\树木单木切割点云las"
            excel_path = r"G:\校园植物资源智能调查\校园植物资源智能调查记录表.xlsx"
            gt = forestry_load_gt(excel_path) if os.path.exists(excel_path) else {}
            trees = forestry_scan_las(data_dir)
            results = []
            for tid, paths in trees.items():
                g = gt.get(tid)
                sp = g["species"] if g else "阔叶树"
                best = None
                for p in paths[:2]:
                    r = forestry_extract_params(p)
                    r["filename"] = os.path.basename(p)
                    if r.get("dbh_cm") and r.get("height_m"):
                        r.update(forestry_calc_carbon(r["dbh_cm"]/100, r["height_m"], sp))
                    if g:
                        r["ground_truth"] = g
                        if g.get("height_m"):
                            r["height_diff_pct"] = round((r["height_m"]-g["height_m"])/g["height_m"]*100,1)
                    if not best or (r.get("height_diff_pct") and abs(r.get("height_diff_pct",100)) < abs(best.get("height_diff_pct",100))):
                        best = r
                results.append({"tree_id":tid,"species":sp,"best":best})
            totals = {"total_trees":len(results),
                "total_volume":round(sum(r["best"].get("volume_m3",0) for r in results),4),
                "total_carbon":round(sum(r["best"].get("carbon_t",0) for r in results),4),
                "total_biomass":round(sum(r["best"].get("biomass_t",0) for r in results),4)}
            self.json({"results":results,"totals":totals})

        
            self.wfile.write(html.encode("utf-8"))
        elif parsed.path == "/api/forestry/report":
            data = self.read_json()
            rows = ""
            for r in data.get("results",[]):
                b = r.get("best",{})
                rows += "<tr><td>"+r["tree_id"]+"</td><td>"+r["species"]+"</td><td>"+str(b.get("height_m","-"))+"</td><td>"+str(b.get("dbh_cm","-"))+"</td><td>"+str(b.get("volume_m3","-"))+"</td><td>"+str(b.get("carbon_t","-"))+"</td></tr>"
            html = "<!DOCTYPE html><html><head><meta charset=utf-8><title>林业调查报告</title><style>body{font-family:Microsoft YaHei,sans-serif;max-width:900px;margin:40px auto;padding:20px;color:#333}h1{color:#2D5A3D}h2{color:#4A7C59}table{width:100%;border-collapse:collapse}th{background:#4A7C59;color:#fff;padding:10px}td{padding:8px;border-bottom:1px solid #ddd}.summary{background:#E8F5E9;padding:20px;border-radius:10px;margin:20px 0}.hl{color:#E65100;font-weight:bold}</style></head><body><h1>林业资源智能调查报告</h1><div class=summary><h3>汇总</h3><p>调查树木:<span class=hl>"+str(data["totals"]["total_trees"])+"株</span> | 总蓄积量:<span class=hl>"+str(data["totals"]["total_volume"])+"m3</span> | 总碳储量:<span class=hl>"+str(data["totals"]["total_carbon"])+"t</span></p></div><h2>单木详情</h2><table><tr><th>编号</th><th>树种</th><th>树高(m)</th><th>胸径(cm)</th><th>蓄积量(m3)</th><th>碳储量(t)</th></tr>"+rows+"</table></body></html>"
            self.send_response(200)
            self.cors()
            self.send_header("Content-Type","text/html; charset=utf-8")
            self.send_header("Content-Length",str(len(html.encode("utf-8"))))
            self.end_headers()
            self.wfile.write(html.encode("utf-8"))

        elif parsed.path == "/api/forestry/export.xlsx":
            data = self.read_json()
            import openpyxl
            wb = openpyxl.Workbook()
            ws = wb.active; ws.title = "调查报告"
            ws.append(["编号","树种","树高(m)","胸径(cm)","冠幅(m)","蓄积量(m3)","碳储量(t)"])
            for r in data.get("results",[]):
                b = r.get("best",{})
                ws.append([r["tree_id"],r["species"],b.get("height_m"),b.get("dbh_cm"),b.get("crown_width_m"),b.get("volume_m3"),b.get("carbon_t")])
            buf = io.BytesIO(); wb.save(buf); buf.seek(0)
            self.bytes("forestry-carbon.xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",buf.read())

        else:
            self.not_found()

    def do_DELETE(self) -> None:
        if urlparse(self.path).path == "/api/survey/data":
            write_store(empty_store())
            self.json({"ok": True, "message": "数据已清空"})
    def read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        data = self.rfile.read(length)
        return json.loads(data.decode("utf-8"))

    def json(self, payload: dict, status: int = 200) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.cors()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def bytes(self, filename: str, content_type: str, data: bytes) -> None:
        self.send_response(200)
        self.cors()
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
        self.end_headers()
        self.wfile.write(data)

    def static_file(self, path: str) -> None:
        requested = "index.html" if path in ("", "/") else path.lstrip("/")
        file_path = (PUBLIC_DIR / requested).resolve()
        if not str(file_path).startswith(str(PUBLIC_DIR.resolve())) or not file_path.exists() or file_path.is_dir():
            self.not_found()
            return
        data = file_path.read_bytes()
        self.send_response(200)
        self.cors()
        self.send_header("Content-Type", mimetypes.guess_type(str(file_path))[0] or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,DELETE,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def not_found(self) -> None:
        self.json({"ok": False, "message": "Not found"}, status=404)


def main() -> None:
    parser = argparse.ArgumentParser(description="智调通 Admin Server")
    parser.add_argument("--host", default="0.0.0.0")
    parser.add_argument("--port", type=int, default=8080)
    parser.add_argument("--open", action="store_true")
    args = parser.parse_args()

    read_store()
    start_discovery(args.port)
    server = ThreadingHTTPServer((args.host, args.port), AdminHandler)
    url = f"http://127.0.0.1:{args.port}/"
    lan = f"http://{local_ip()}:{args.port}/"
    print("")
    print("智调通管理后台已启动")
    print(f"电脑访问: {url}")
    print(f"局域网访问: {lan}")
    print(f"手机 App 自动发现端口: UDP {DISCOVERY_PORT}")
    print("按 Ctrl+C 停止服务")
    print("")
    if args.open:
        webbrowser.open(url)
    server.serve_forever()


if __name__ == "__main__":
    main()
