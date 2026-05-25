/* ============================================================
   智调通 管理后台 — Application Logic v2.0
   ============================================================ */

// ----- State -----
const state = {
  token: localStorage.getItem('zdt_token') || null,
  data: null,
  stats: null,
  records: [],
  sortCol: null,
  sortDir: "asc",
};


// ===== Auth =====
function doLogin() {
  const pwd = document.getElementById("loginPassword").value;
  fetch("/api/auth/login", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ password: pwd }) })
    .then(r => r.json())
    .then(data => {
      if (data.ok) {
        state.token = data.token;
        localStorage.setItem("zdt_token", data.token);
        document.getElementById("loginOverlay").style.display = "none";
        load();
      } else {
        document.getElementById("loginError").style.display = "block";
        document.getElementById("loginError").textContent = data.message;
      }
    });
}

function checkLogin() {
  if (!state.token) {
    document.getElementById("loginOverlay").style.display = "flex";
    return false;
  }
  fetch("/api/auth/check", { headers: { "Authorization": "Bearer " + state.token } })
    .then(r => r.json())
    .then(data => {
      if (!data.ok) {
        state.token = null;
        localStorage.removeItem("zdt_token");
        document.getElementById("loginOverlay").style.display = "flex";
      }
    });
  return true;
}

function doLogout() {
  state.token = null;
  localStorage.removeItem("zdt_token");
  location.reload();
}

// ===== Snapshots =====
async function loadSnapshots() {
  const list = document.getElementById("snapshotsList");
  if (!list || !checkLogin()) return;
  try {
    const data = await api("/api/survey/snapshots");
    const snaps = data.snapshots || [];
    list.innerHTML = snaps.length
      ? snaps.map(s => `<div class="bar-item" style="grid-template-columns:1fr auto auto;padding:8px 0"><span>📸 ${s.date}</span><span style="font-size:11px;color:var(--text-tertiary)">${(s.size/1024).toFixed(1)}KB</span></div>`).join("")
      : `<div class="empty-state"><div class="empty-icon">📸</div><div class="empty-title">暂无快照</div></div>`;
  } catch (e) { /* ignore */ }
}

async function createSnapshot() {
  if (!checkLogin()) return;
  try {
    const data = await api("/api/survey/snapshot", { method: "POST" });
    alert(data.message);
    loadSnapshots();
  } catch (e) { alert("创建快照失败"); }
}


// ----- Labels -----
const labels = {
  NOT_STARTED: "未开始", IN_PROGRESS: "进行中", COMPLETED: "已完成",
  SUBMITTED: "已提交", GOOD: "健康", NORMAL: "一般", DISEASED: "病虫害",
  DEAD: "枯死", SAPLING: "幼树", GROWING: "生长期", MATURE: "成熟",
  DECLINING: "衰退", LOCAL_ONLY: "仅本地", PENDING: "待同步",
  SYNCED: "已同步", FAILED: "同步失败",
};

// ----- Helpers -----
const $ = (s) => document.querySelector(s);
const $$ = (s) => Array.from(document.querySelectorAll(s));
const label = (v) => labels[v] || v || "";
const fmtDate = (ms) => ms ? new Date(ms).toLocaleString("zh-CN", { hour12: false }) : "";
const fmtDay = (ms) => ms ? new Date(ms).toLocaleDateString("zh-CN") : "";
const fmtNum = (n, d) => (n != null ? Number(n).toFixed(d) : "—");

async function api(path, opts) {
    if (!opts) opts = {};
  if (!opts.headers) opts.headers = {};
  if (state.token) opts.headers["Authorization"] = "Bearer " + state.token;
  const r = await fetch(path, opts);
  if (!r.ok) throw new Error("请求失败：" + r.status);
  const ct = r.headers.get("Content-Type") || "";
  return ct.includes("json") ? r.json() : r;
}

function escapeHtml(v) {
  return String(v ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;")
    .replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#039;");
}

// ----- Navigation -----
function navigate(viewName) {
  $$(".nav-item").forEach(b => b.classList.remove("active"));
  $$(".view").forEach(v => v.classList.remove("active"));

  const navBtn = document.querySelector(`[data-view="${viewName}"]`);
  if (navBtn) navBtn.classList.add("active");

  const view = document.getElementById(viewName);
  if (view) view.classList.add("active");

  const titles = {
    overview: "数据总览", records: "调查记录", maps: "样地分布",
    stats: "统计分析", forestry: "点云分析", sync: "同步日志"
  };
  $("#viewTitle").textContent = titles[viewName] || viewName;

  // Post-navigate hooks
  if (viewName === "stats") setTimeout(() => drawDonut($("#healthChart"), state.stats?.healthCounts || {}), 200);
  if (viewName === "maps") renderMapView();
  if (viewName === "forestry") setTimeout(initForestryViewer, 300);
}

$$(".nav-item").forEach(btn => {
  btn.addEventListener("click", () => navigate(btn.dataset.view));
});

// ----- Data Loading -----
async function load() {
  try {
    const [health, data, stats] = await Promise.all([
      api("/api/health"), api("/api/survey/data"), api("/api/survey/stats")
    ]);
    state.data = data;
    state.stats = stats;
    state.records = flattenRecords(data);
    $("#serverText").textContent = health.apiBaseUrl ? "● 已连接" : "● 已连接";
    $("#updatedText").textContent = stats.updatedAt ? `最后更新：${fmtDate(stats.updatedAt)}` : "等待数据同步";
    $("#syncBadge").textContent = (data.syncEvents || []).length || "";

    renderOverview();
    renderFilters();
    renderRecords();
    renderStats();
    renderSync();
  } catch (e) {
    $("#updatedText").textContent = "⚠ " + e.message;
  }
}

function flattenRecords(data) {
  const taskMap = Object.fromEntries((data.tasks || []).map(t => [t.id, t]));
  const plotMap = Object.fromEntries((data.plots || []).map(p => [p.id, p]));
  const rows = [];

  for (const task of data.tasks || []) {
    rows.push({ type: "任务", task, plot: null, tree: null });
  }
  for (const plot of data.plots || []) {
    rows.push({ type: "样地", task: taskMap[plot.taskId] || {}, plot, tree: null });
  }
  for (const tree of data.trees || []) {
    const plot = plotMap[tree.plotId] || {};
    rows.push({ type: "林木", task: taskMap[plot.taskId] || {}, plot, tree });
  }
  return rows;
}

// ================================================================
//  VIEW: Overview
// ================================================================

function renderOverview() {
  const t = state.stats.totals;
  $("#taskCount").textContent = t.tasks;
  $("#plotCount").textContent = t.plots;
  $("#treeCount").textContent = t.trees;
  $("#mediaCount").textContent = t.media;
  $("#trackCount").textContent = t.trackPoints;

  renderBars($("#statusBars"), state.stats.statusCounts, "status");

  const tasks = [...(state.data.tasks || [])]
    .sort((a, b) => (b.updatedAt || b.createdAt || 0) - (a.updatedAt || a.createdAt || 0))
    .slice(0, 8);

  $("#recentTasks").innerHTML = tasks.length
    ? tasks.map(task => `
      <div class="timeline-item">
        <div class="timeline-time">${fmtDay(task.updatedAt || task.createdAt)}</div>
        <div class="timeline-body">
          <strong>${escapeHtml(task.name || "未命名任务")}</strong>
          <div style="font-size:12px;color:var(--text-tertiary);margin-top:2px">
            ${escapeHtml(task.area || "—")} · ${escapeHtml(task.manager || "—")} · ${label(task.status)}
          </div>
        </div>
      </div>
    `).join("")
    : `<div class="empty-state"><div class="empty-icon">📭</div><div class="empty-title">暂无任务</div><div class="empty-desc">等待手机 App 同步数据</div></div>`;
}

function renderBars(container, values, type) {
  const entries = Object.entries(values || {});
  if (!entries.length) {
    container.innerHTML = `<div class="empty-state"><div class="empty-icon">📊</div><div class="empty-title">暂无数据</div></div>`;
    return;
  }
  const max = Math.max(...entries.map(([, v]) => v), 1);
  container.innerHTML = entries.map(([name, value]) => `
    <div class="bar-item">
      <span class="bar-label" title="${escapeHtml(name)}">${escapeHtml(name)}</span>
      <div class="bar-fill-wrap"><div class="bar-fill ${type}" style="width:${Math.max(5, value/max*100)}%"></div></div>
      <span class="bar-value">${value}</span>
    </div>
  `).join("");
}

// ================================================================
//  VIEW: Records
// ================================================================

function renderFilters() {
  const areaSet = new Set((state.data.tasks || []).map(t => t.area).filter(Boolean));
  $("#areaFilter").innerHTML = `<option value="">全部区域</option>${[...areaSet].sort().map(a => `<option>${escapeHtml(a)}</option>`).join("")}`;
  $("#statusFilter").innerHTML = `<option value="">全部状态</option>${["NOT_STARTED","IN_PROGRESS","COMPLETED","SUBMITTED"].map(s => `<option value="${s}">${label(s)}</option>`).join("")}`;
}

function renderRecords() {
  const keyword = ($("#searchInput").value || "").trim().toLowerCase();
  const area = $("#areaFilter").value;
  const status = $("#statusFilter").value;

  let rows = state.records.filter(({ task, plot, tree }) => {
    const hay = [task?.name, task?.area, task?.manager, plot?.code, tree?.species].join(" ").toLowerCase();
    return (!keyword || hay.includes(keyword))
      && (!area || task?.area === area)
            && (!status || task?.status === status)
      && (!species || tree?.species === species)
      && (dbhMin === null || (tree?.dbhCm || 0) >= dbhMin)
      && (dbhMax === null || (tree?.dbhCm || 0) <= dbhMax)
      && (!health || tree?.healthStatus === health);
  });

  // Sort
  if (state.sortCol) {
    const col = state.sortCol;
    rows.sort((a, b) => {
      let va, vb;
      switch (col) {
        case "type": va = a.type; vb = b.type; break;
        case "name": va = a.task?.name || ""; vb = b.task?.name || ""; break;
        default: va = ""; vb = "";
      }
      return state.sortDir === "asc" ? String(va).localeCompare(String(vb)) : String(vb).localeCompare(String(va));
    });
  }

  $("#recordRows").innerHTML = rows.length
    ? rows.map(({ type, task, plot, tree }) => {
        const statusTag = task?.status === "COMPLETED" ? "tag-green"
          : task?.status === "IN_PROGRESS" ? "tag-blue"
          : task?.status === "SUBMITTED" ? "tag-green" : "tag-gray";
        const typeTag = type === "任务" ? "tag-blue" : type === "样地" ? "tag-amber" : "tag-green";
        return `<tr>
          <td><span class="tag ${typeTag}">${type}</span></td>
          <td>${escapeHtml(task?.name || "")}</td>
          <td>${escapeHtml(task?.area || "")}</td>
          <td>${escapeHtml(task?.manager || "")}</td>
          <td><span class="tag ${statusTag}">${label(task?.status)}</span></td>
          <td>${escapeHtml(plot?.code || "")}</td>
          <td>${coordText(plot)}</td>
          <td>${escapeHtml(tree?.species || "")}</td>
          <td>${tree?.dbhCm ?? "—"}</td>
          <td>${tree?.heightM ?? "—"}</td>
          <td><span class="tag ${tree?.healthStatus === "GOOD" ? "tag-green" : tree?.healthStatus === "DISEASED" ? "tag-red" : "tag-gray"}">${label(tree?.healthStatus)}</span></td>
        </tr>`;
      }).join("")
    : `<tr><td colspan="11"><div class="empty-state"><div class="empty-icon">🔍</div><div class="empty-title">没有匹配的记录</div></div></td></tr>`;

  $("#recordCount").textContent = `共 ${rows.length} 条记录`;
}

function coordText(plot) {
  if (!plot || plot.latitude == null || plot.longitude == null) return "—";
  return `${Number(plot.latitude).toFixed(5)}, ${Number(plot.longitude).toFixed(5)}`;
}

// Table sorting
$$(".table-sort").forEach(th => {
  th.addEventListener("click", () => {
    const col = th.dataset.sort;
    if (state.sortCol === col) {
      state.sortDir = state.sortDir === "asc" ? "desc" : "asc";
    } else {
      state.sortCol = col;
      state.sortDir = "asc";
    }
    $$(".table-sort").forEach(t => { t.classList.remove("asc", "desc"); });
    th.classList.add(state.sortDir);
    renderRecords();
  });
});

// ================================================================
//  VIEW: Maps
// ================================================================

function renderMapView() {
  const plots = state.data?.plots || [];
  const withCoords = plots.filter(p => p.latitude != null && p.longitude != null);
  const container = document.getElementById("mapContainer");

  if (!withCoords.length) {
    container.innerHTML = `<div class="empty-state"><div class="empty-icon">🗺️</div><div class="empty-title">暂无坐标数据</div><div class="empty-desc">等待 App 同步带有 GPS 坐标的样地数据</div></div>`;
    return;
  }

  container.innerHTML = `<div id="leafletMap" style="width:100%;height:100%"></div>`;

  // Destroy existing map if any
  if (window._leafletMap) { window._leafletMap.remove(); window._leafletMap = null; }

  const map = L.map("leafletMap").setView([withCoords[0].latitude, withCoords[0].longitude], 16);
  window._leafletMap = map;

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
    maxZoom: 19
  }).addTo(map);

  withCoords.forEach((plot, idx) => {
    const code = plot.code || ("P" + (idx + 1));
    const popup = `<b>${escapeHtml(code)}</b><br>${Number(plot.latitude).toFixed(5)}, ${Number(plot.longitude).toFixed(5)}`;
    L.marker([Number(plot.latitude), Number(plot.longitude)])
      .bindPopup(popup)
      .addTo(map);
  });

  // Fit bounds
  const bounds = withCoords.map(p => [Number(p.latitude), Number(p.longitude)]);
  map.fitBounds(bounds, { padding: [40, 40] });

  document.getElementById("mapInfo").textContent = `共 ${withCoords.length} 个样地标注 · 底图: OpenStreetMap`;
}

// ================================================================
//  VIEW: Stats
// ================================================================

function renderStats() {
  renderBars($("#speciesBars"), state.stats.speciesCounts, "species");
  renderBars($("#areaBars"), state.stats.areaCounts, "area");
  drawDonut($("#healthChart"), state.stats.healthCounts || {});
}

function drawDonut(canvas, values) {
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  const rect = canvas.getBoundingClientRect();
  const scale = window.devicePixelRatio || 1;
  const W = rect.width || 460;
  const H = 280;
  canvas.width = W * scale;
  canvas.height = H * scale;
  ctx.scale(scale, scale);
  ctx.clearRect(0, 0, W, H);

  const entries = Object.entries(values || {});
  const total = entries.reduce((s, [, v]) => s + v, 0);
  if (!total) {
    ctx.fillStyle = "#8B958F";
    ctx.font = "14px Microsoft YaHei";
    ctx.textAlign = "center";
    ctx.fillText("暂无数据", W / 2, H / 2);
    return;
  }

  const colors = ["#2D7A4A", "#3498DB", "#E67E22", "#C0392B", "#95A5A6"];
  const cx = W * 0.42, cy = H * 0.5, outerR = Math.min(W, H) * 0.38, innerR = outerR * 0.6;

  let start = -Math.PI / 2;
  entries.forEach(([, value], i) => {
    const angle = (value / total) * Math.PI * 2;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.arc(cx, cy, outerR, start, start + angle);
    ctx.closePath();
    ctx.fillStyle = colors[i % colors.length];
    ctx.fill();
    start += angle;
  });

  // Center hole
  ctx.beginPath();
  ctx.arc(cx, cy, innerR, 0, Math.PI * 2);
  ctx.fillStyle = "#fff";
  ctx.fill();

  ctx.fillStyle = "#1A1F1B";
  ctx.font = "bold 22px Microsoft YaHei";
  ctx.textAlign = "center";
  ctx.fillText(String(total), cx, cy - 2);
  ctx.font = "12px Microsoft YaHei";
  ctx.fillStyle = "#8B958F";
  ctx.fillText("林木记录", cx, cy + 18);

  // Legend
  const lx = cx + outerR + 20;
  ctx.textAlign = "left";
  entries.forEach(([name, value], i) => {
    const y = 60 + i * 28;
    ctx.fillStyle = colors[i % colors.length];
    ctx.fillRect(lx, y - 8, 12, 12);
    ctx.fillStyle = "#1A1F1B";
    ctx.font = "12px Microsoft YaHei";
    ctx.fillText(`${name}  ${value}`, lx + 18, y + 2);
  });
}

// ================================================================
//  VIEW: Sync
// ================================================================

function renderSync() {
  const events = state.data?.syncEvents || [];
  $("#syncEvents").innerHTML = events.length
    ? events.map(e => `
      <div class="timeline-item">
        <div class="timeline-time">${fmtDate(e.createdAt)}</div>
        <div class="timeline-body">
          任务 ${e.counts?.tasks||0} · 样地 ${e.counts?.plots||0} · 林木 ${e.counts?.trees||0} · 影像 ${e.counts?.media||0} · 轨迹 ${e.counts?.tracks||0}
        </div>
      </div>
    `).join("")
    : `<div class="empty-state"><div class="empty-icon">🔄</div><div class="empty-title">暂无同步日志</div><div class="empty-desc">手机 App 同步数据后将自动显示</div></div>`;
  loadSnapshots();
}

// ================================================================
//  VIEW: Forestry (Point Cloud)
// ================================================================

let forestryRenderer, forestryScene, forestryCamera, forestryControls, forestryPointCloud;
const forestrySelectedFiles = [];
let forestryCurrentResults = null;

function initForestryViewer() {
  const viewer = document.getElementById("forestryViewer");
  if (!viewer || forestryRenderer) return;

  forestryRenderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  forestryRenderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  forestryRenderer.setSize(viewer.clientWidth, viewer.clientHeight || 380);
  forestryRenderer.setClearColor(0x1a1a2e, 1);
  viewer.appendChild(forestryRenderer.domElement);

  forestryScene = new THREE.Scene();
  forestryCamera = new THREE.PerspectiveCamera(60, viewer.clientWidth / (viewer.clientHeight || 380), 0.1, 1000);
  forestryCamera.position.set(15, 12, 20);
  forestryCamera.lookAt(0, 5, 0);

  forestryControls = new THREE.OrbitControls(forestryCamera, forestryRenderer.domElement);
  forestryControls.enableDamping = true;

  const grid = new THREE.GridHelper(20, 20, 0x444444, 0x222222);
  forestryScene.add(grid);
  forestryScene.add(new THREE.AmbientLight(0xffffff, 0.6));
  const dl = new THREE.DirectionalLight(0xffffff, 0.8);
  dl.position.set(10, 20, 10);
  forestryScene.add(dl);

  function animate() {
    requestAnimationFrame(animate);
    if (forestryControls) forestryControls.update();
    if (forestryRenderer && forestryScene && forestryCamera)
      forestryRenderer.render(forestryScene, forestryCamera);
  }
  animate();
}

function loadForestryPointCloud(url) {
  const viewer = document.getElementById("forestryViewer");
  if (!forestryRenderer) initForestryViewer();

  fetch(url).then(r => r.json()).then(data => {
    if (forestryPointCloud) forestryScene.remove(forestryPointCloud);
    const pts = data.points || [];
    if (!pts.length) return;

    const positions = new Float32Array(pts.length * 3);
    const colors = new Float32Array(pts.length * 3);
    let minZ = Infinity, maxZ = -Infinity;
    for (let i = 0; i < pts.length; i++) {
      positions[i*3] = pts[i][0];
      positions[i*3+1] = pts[i][2] || pts[i][1];
      positions[i*3+2] = pts[i][1] || 0;
      const z = positions[i*3+1];
      if (z < minZ) minZ = z;
      if (z > maxZ) maxZ = z;
    }
    const range = maxZ - minZ || 1;
    for (let i = 0; i < pts.length; i++) {
      const t = (positions[i*3+1] - minZ) / range;
      colors[i*3] = 0.2 + t * 0.6;
      colors[i*3+1] = 0.5 + t * 0.3;
      colors[i*3+2] = 0.3 + t * 0.2;
    }

    const geo = new THREE.BufferGeometry();
    geo.setAttribute("position", new THREE.BufferAttribute(positions, 3));
    geo.setAttribute("color", new THREE.BufferAttribute(colors, 3));
    const mat = new THREE.PointsMaterial({ size: 0.15, vertexColors: true, sizeAttenuation: true });
    forestryPointCloud = new THREE.Points(geo, mat);
    forestryScene.add(forestryPointCloud);

    fitForestryCamera(positions);
  }).catch(e => console.warn("点云加载失败:", e));
}

function fitForestryCamera(positions) {
  let cx = 0, cy = 0, cz = 0, maxD = 0;
  const n = positions.length / 3;
  for (let i = 0; i < n; i++) { cx += positions[i*3]; cy += positions[i*3+1]; cz += positions[i*3+2]; }
  cx /= n; cy /= n; cz /= n;
  for (let i = 0; i < n; i++) {
    const d = Math.sqrt((positions[i*3]-cx)**2 + (positions[i*3+1]-cy)**2 + (positions[i*3+2]-cz)**2);
    if (d > maxD) maxD = d;
  }
  forestryCamera.position.set(cx + maxD*1.5, cy + maxD, cz + maxD*1.2);
  forestryCamera.lookAt(cx, cy, cz);
  if (forestryControls) forestryControls.target.set(cx, cy, cz);
}

function setupForestryUpload() {
  const dropZone = document.getElementById("forestryDropZone");
  const fileInput = document.getElementById("forestryFileInput");
  const fileList = document.getElementById("forestryFileList");
  if (!dropZone || !fileInput) return;

  dropZone.addEventListener("click", () => fileInput.click());
  dropZone.addEventListener("dragover", e => { e.preventDefault(); dropZone.classList.add("drag"); });
  dropZone.addEventListener("dragleave", () => dropZone.classList.remove("drag"));
  dropZone.addEventListener("drop", e => {
    e.preventDefault(); dropZone.classList.remove("drag"); handleFiles(e.dataTransfer.files);
  });
  fileInput.addEventListener("change", () => handleFiles(fileInput.files));

  function handleFiles(files) {
    forestrySelectedFiles.length = 0;
    for (const f of files) {
      if (f.name.toLowerCase().endsWith(".las")) forestrySelectedFiles.push(f);
    }
    fileList.textContent = forestrySelectedFiles.length
      ? `✓ 已选择 ${forestrySelectedFiles.length} 个文件：${forestrySelectedFiles.map(f => f.name).join("、")}`
      : "";
  }
}

async function forestryAnalyze() {
  if (!forestrySelectedFiles.length) { alert("请先选择 LAS 文件"); return; }
  const loading = $("#forestryLoading"), progress = $("#forestryProgress");
  loading.style.display = "block"; progress.style.width = "20%";

  try {
    const form = new FormData();
    forestrySelectedFiles.forEach(f => form.append("files", f));
    ["species", "height_m", "dbh_m", "crown_width_m"].forEach(k => {
      const v = document.getElementById("forestryGt" + k.charAt(0).toUpperCase() + k.slice(1))?.value || "";
      if (v) form.append(k, v);
    });
    progress.style.width = "50%";
    const data = await api("/api/forestry/analyze", { method: "POST", body: form });
    progress.style.width = "100%";
    setTimeout(() => { loading.style.display = "none"; }, 500);
    showForestryResults(data, false);
    if (forestrySelectedFiles.length > 0) {
      loadForestryPointCloud("/api/forestry/pointcloud/" + encodeURIComponent(forestrySelectedFiles[0].name));
    }
  } catch (e) { alert("分析失败: " + e.message); loading.style.display = "none"; }
}

async function forestryBatch() {
  const loading = $("#forestryLoading"), progress = $("#forestryProgress");
  loading.style.display = "block"; progress.style.width = "30%";
  try {
    const data = await api("/api/forestry/batch", { method: "POST" });
    progress.style.width = "100%";
    setTimeout(() => { loading.style.display = "none"; }, 500);
    showForestryResults(data, true);
  } catch (e) { alert("批量处理失败: " + e.message); loading.style.display = "none"; }
}

function showForestryResults(data, isBatch) {
  forestryCurrentResults = data;
  const card = $("#forestryResultsCard"), summary = $("#forestrySummary");
  card.style.display = "block";

  let trees;
  if (isBatch) {
    trees = data.results || [];
    summary.style.display = "grid";
    const tot = data.totals || {};
    $("#fStatTrees").textContent = tot.total_trees || 0;
    $("#fStatVolume").textContent = fmtNum(tot.total_volume, 1);
    $("#fStatCarbon").textContent = fmtNum(tot.total_carbon, 1);
    $("#fStatBiomass").textContent = fmtNum(tot.total_biomass, 1);
  } else {
    trees = (data.trees || []).map((t, i) => ({ tree_id: i + 1, species: t.species, best: t }));
    summary.style.display = "none";
  }

  const btns = $("#forestryViewerBtns");
  btns.innerHTML = "";
  if (isBatch) {
    (data.results || []).forEach(r => {
      if (r.files?.length) {
        const btn = document.createElement("button");
        btn.className = "btn btn-ghost btn-sm";
        btn.textContent = "🌲 树" + r.tree_id;
        btn.addEventListener("click", () => loadForestryPointCloud("/api/forestry/pointcloud/" + encodeURIComponent(r.files[0].filename)));
        btns.appendChild(btn);
      }
    });
  }

  const tbody = $("#forestryResultsBody");
  tbody.innerHTML = trees.map(r => {
    const b = r.best || {}, gt = b.ground_truth || {}, cmp = b.comparison || {};
    const hDiff = cmp.height_diff_pct;
    let dt = "";
    if (hDiff != null) dt = Math.abs(hDiff) < 15 ? "tag-green" : Math.abs(hDiff) < 30 ? "tag-amber" : "tag-red";
    return `<tr>
      <td><strong>${r.tree_id}</strong></td><td>${r.species || "—"}</td>
      <td>${b.height_m != null ? b.height_m : "—"}</td>
      <td>${gt.height_m != null ? gt.height_m : "—"}</td>
      <td>${hDiff != null ? '<span class="tag '+dt+'">'+hDiff.toFixed(1)+'%</span>' : "—"}</td>
      <td>${b.dbh_cm != null ? b.dbh_cm : "—"}</td>
      <td>${gt.dbh_m != null ? (gt.dbh_m*100).toFixed(1) : "—"}</td>
      <td>${b.crown_width_m != null ? b.crown_width_m : "—"}</td>
      <td><strong>${b.volume_m3 != null ? Number(b.volume_m3).toFixed(4) : "—"}</strong></td>
      <td><strong>${b.carbon_t != null ? Number(b.carbon_t).toFixed(4) : "—"}</strong></td>
      <td>${b.filename ? '<button class="btn btn-ghost btn-sm" data-pc="'+escapeHtml(b.filename)+'">🗂️</button>' : "—"}</td>
    </tr>`;
  }).join("");

  tbody.querySelectorAll("[data-pc]").forEach(btn => {
    btn.addEventListener("click", () => loadForestryPointCloud("/api/forestry/pointcloud/" + encodeURIComponent(btn.dataset.pc)));
  });
}

async function forestryExportReport() {
  if (!forestryCurrentResults) return;
  const html = await api("/api/forestry/report", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(forestryCurrentResults) });
  const w = window.open("", "_blank");
  w.document.write(await html.text());
}

async function forestryExportExcel() {
  if (!forestryCurrentResults) return;
  const blob = await api("/api/forestry/export.xlsx", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(forestryCurrentResults) });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = "林业调查报告.xlsx"; a.click();
}

// ================================================================
//  Report Generation
// ================================================================

function openFullReport(source) {
  window.open("/api/forestry/report/generate?source=" + (source || "auto"), "_blank");
}

// ================================================================
//  Event Bindings
// ================================================================

$("#refreshBtn").addEventListener("click", () => { $("#updatedText").textContent = "刷新中…"; load(); });
$("#searchInput").addEventListener("input", renderRecords);
$("#areaFilter").addEventListener("change", renderRecords);
$("#statusFilter").addEventListener("change", renderRecords);

$("#clearBtn").addEventListener("click", async () => {
  if (!confirm("确定清空网页后台里的全部数据吗？手机本地数据不会被删除。")) return;
  await fetch("/api/survey/data", { method: "DELETE" });
  await load();
});

// Report button
const reportBtn = document.getElementById("reportBtn");
if (reportBtn) {
  reportBtn.addEventListener("click", () => {
    const activeView = document.querySelector(".view.active");
    const source = (activeView && activeView.id === "forestry") ? "pointcloud" : "auto";
    openFullReport(source);
  });
}

// Forestry events
setupForestryUpload();
$("#forestryAnalyzeBtn")?.addEventListener("click", forestryAnalyze);
$("#forestryBatchBtn")?.addEventListener("click", forestryBatch);
$("#forestryExportReport")?.addEventListener("click", forestryExportReport);
$("#forestryExportExcel")?.addEventListener("click", forestryExportExcel);

// Window resize
window.addEventListener("resize", () => {
  const chart = $("#healthChart");
  if (chart && chart.closest(".view.active")) {
    drawDonut(chart, state.stats?.healthCounts || {});
  }
  const viewer = $("#forestryViewer");
  if (forestryRenderer && viewer) {
    forestryRenderer.setSize(viewer.clientWidth, viewer.clientHeight || 380);
    if (forestryCamera) {
      forestryCamera.aspect = viewer.clientWidth / (viewer.clientHeight || 380);
      forestryCamera.updateProjectionMatrix();
    }
  }
});

// ================================================================
//  Init
// ================================================================

if (state.token) { document.getElementById("loginOverlay").style.display = "none"; }
load().catch(e => { $("#updatedText").textContent = "⚠ " + e.message; });
