import os

CN = {
    "records": "\u8bb0\u5f55",
    "projects": "\u9879\u76ee",
    "messages": "\u6d88\u606f",
    "me": "\u6211",
    "no_records": "\u6682\u65e0\u8bb0\u5f55",
    "create_project_tip": "\u5148\u5230\u201c\u9879\u76ee\u201d\u521b\u5efa\u8c03\u67e5\u9879\uff0c\u518d\u56de\u6765\u91c7\u96c6\u6811\u6728\u6570\u636e",
    "draft": "\u8349\u7a3f",
    "uploaded": "\u5df2\u4e0a\u4f20",
    "add_project": "\u6dfb\u52a0\u9879\u76ee",
    "quick_record": "\u5feb\u901f\u8bb0\u5f55",
    "new_project": "\u65b0\u5efa\u9879\u76ee",
    "dashboard": "\u4eea\u8868\u76d8",
    "recent_trees": "\u6700\u8fd1\u6811\u6728",
    "total_projects": "\u9879\u76ee\u603b\u6570",
    "total_trees": "\u6811\u6728\u603b\u6570",
    "unassigned": "\u672a\u5f52\u7c7b",
    "record_tree": "\u8bb0\u5f55\u6811\u6728",
    "species": "\u6811\u79cd",
    "dbh": "\u80f8\u5f84 (cm)",
    "height": "\u6811\u9ad8 (m)",
    "crown": "\u51a0\u5e45 (m)",
    "health": "\u5065\u5eb7\u72b6\u51b5",
    "growth": "\u751f\u957f\u72b6\u51b5",
    "notes": "\u5907\u6ce8",
    "photo": "\u62cd\u7167",
    "gps": "GPS\u5b9a\u4f4d",
    "save": "\u4fdd\u5b58",
    "cancel": "\u53d6\u6d88",
    "delete": "\u5220\u9664",
    "confirm_delete": "\u786e\u8ba4\u5220\u9664",
    "confirm_delete_msg": "\u786e\u5b9a\u8981\u5220\u9664\u5417\uff1f",
    "sync_logs": "\u540c\u6b65\u65e5\u5fd7",
    "no_sync_logs": "\u6682\u65e0\u540c\u6b65\u65e5\u5fd7",
    "settings": "\u8bbe\u7f6e",
    "export_csv": "\u5bfc\u51fa CSV",
    "export_xlsx": "\u5bfc\u51fa Excel",
    "backup_db": "\u5907\u4efd\u6570\u636e\u5e93",
    "sync_now": "\u7acb\u5373\u540c\u6b65",
    "offline_maps": "\u79bb\u7ebf\u5730\u56fe",
    "logout": "\u9000\u51fa\u767b\u5f55",
    "project_detail": "\u9879\u76ee\u8be6\u60c5",
    "trees_in_project": "\u9879\u76ee\u6811\u6728",
    "no_trees": "\u6682\u65e0\u6811\u6728\u8bb0\u5f55",
    "assign_to_project": "\u5206\u914d\u5230\u9879\u76ee",
    "unassign": "\u79fb\u51fa\u9879\u76ee",
    "project_name": "\u9879\u76ee\u540d\u79f0",
    "survey_area": "\u8c03\u67e5\u533a\u57df",
    "manager": "\u8d1f\u8d23\u4eba",
    "survey_date": "\u8c03\u67e5\u65e5\u671f",
    "create": "\u521b\u5efa",
    "login": "\u767b\u5f55",
    "guest_login": "\u6e38\u5ba2\u767b\u5f55",
    "phone": "\u624b\u673a\u53f7",
    "verify_code": "\u9a8c\u8bc1\u7801",
    "disease": "\u75c5\u866b\u5bb3",
    "tree_identify": "\u6811\u79cd\u8bc6\u522b",
    "batch_assign": "\u6279\u91cf\u5206\u914d",
    "map": "\u5730\u56fe",
}

lines = []

# package + file-level annotations
lines.append('@file:OptIn(')
lines.append('    androidx.compose.foundation.layout.ExperimentalLayoutApi::class,')
lines.append('    androidx.compose.animation.ExperimentalAnimationApi::class')
lines.append(')')
lines.append('')
lines.append('package com.example.forestrysurvey.ui')
lines.append('')

# imports
imports = [
    "android.net.Uri",
    "android.Manifest",
    "android.content.pm.PackageManager",
    "android.widget.Toast",
    "androidx.activity.compose.rememberLauncherForActivityResult",
    "androidx.activity.result.contract.ActivityResultContracts",
    "androidx.compose.animation.AnimatedContent",
    "androidx.compose.animation.core.Spring",
    "androidx.compose.animation.core.animateFloatAsState",
    "androidx.compose.animation.core.spring",
    "androidx.compose.animation.core.tween",
    "androidx.compose.animation.fadeIn",
    "androidx.compose.animation.fadeOut",
    "androidx.compose.animation.slideInHorizontally",
    "androidx.compose.animation.slideOutHorizontally",
    "androidx.compose.animation.togetherWith",
    "androidx.compose.foundation.Canvas",
    "androidx.compose.foundation.background",
    "androidx.compose.foundation.clickable",
    "androidx.compose.foundation.gestures.awaitEachGesture",
    "androidx.compose.foundation.gestures.awaitFirstDown",
    "androidx.compose.foundation.gestures.waitForUpOrCancellation",
    "androidx.compose.foundation.layout.Arrangement",
    "androidx.compose.foundation.layout.Box",
    "androidx.compose.foundation.layout.Column",
    "androidx.compose.foundation.layout.ExperimentalLayoutApi",
    "androidx.compose.foundation.layout.FlowRow",
    "androidx.compose.foundation.layout.PaddingValues",
    "androidx.compose.foundation.layout.Row",
    "androidx.compose.foundation.layout.Spacer",
    "androidx.compose.foundation.layout.fillMaxSize",
    "androidx.compose.foundation.layout.fillMaxWidth",
    "androidx.compose.foundation.layout.fillMaxHeight",
    "androidx.compose.foundation.layout.height",
    "androidx.compose.foundation.layout.heightIn",
    "androidx.compose.foundation.layout.padding",
    "androidx.compose.foundation.layout.size",
    "androidx.compose.foundation.layout.width",
    "androidx.compose.foundation.lazy.LazyColumn",
    "androidx.compose.foundation.lazy.items",
    "androidx.compose.foundation.rememberScrollState",
    "androidx.compose.foundation.shape.CircleShape",
    "androidx.compose.foundation.shape.RoundedCornerShape",
    "androidx.compose.foundation.text.KeyboardOptions",
    "androidx.compose.foundation.verticalScroll",
    "androidx.compose.material.icons.Icons",
    "androidx.compose.material.icons.filled.Add",
    "androidx.compose.material.icons.filled.CheckCircle",
    "androidx.compose.material.icons.filled.Close",
    "androidx.compose.material.icons.filled.Home",
    "androidx.compose.material.icons.filled.Folder",
    "androidx.compose.material.icons.filled.Person",
    "androidx.compose.material.icons.outlined.Add",
    "androidx.compose.material.icons.outlined.DateRange",
    "androidx.compose.material.icons.outlined.CheckCircle",
    "androidx.compose.material.icons.outlined.CloudDone",
    "androidx.compose.material.icons.outlined.CloudUpload",
    "androidx.compose.material.icons.outlined.Delete",
    "androidx.compose.material.icons.outlined.MyLocation",
    "androidx.compose.material.icons.outlined.Person",
    "androidx.compose.material.icons.outlined.Search",
    "androidx.compose.material.icons.outlined.Home",
    "androidx.compose.material.icons.outlined.Folder",
    "androidx.compose.material.icons.outlined.Upload",
    "androidx.compose.material.icons.outlined.PhotoLibrary",
    "androidx.compose.material.icons.outlined.History",
    "androidx.compose.material.icons.outlined.Map",
    "androidx.compose.material.icons.outlined.Description",
    "androidx.compose.material.icons.outlined.Download",
    "androidx.compose.material.icons.outlined.Info",
    "androidx.compose.material.icons.automirrored.outlined.Chat",
    "androidx.compose.material.icons.automirrored.outlined.Assignment",
    "androidx.compose.material.icons.automirrored.outlined.KeyboardArrowRight",
    "androidx.compose.material.icons.automirrored.outlined.Logout",
    "androidx.compose.material.icons.automirrored.filled.Chat",
    "androidx.compose.material.icons.outlined.CameraAlt",
    "androidx.compose.material.icons.outlined.Edit",
    "androidx.compose.material.icons.outlined.Park",
    "androidx.compose.material.icons.outlined.Nature",
    "androidx.compose.material3.AlertDialog",
    "androidx.compose.material3.Button",
    "androidx.compose.material3.ButtonDefaults",
    "androidx.compose.material3.Card",
    "androidx.compose.material3.CardDefaults",
    "androidx.compose.material3.DropdownMenu",
    "androidx.compose.material3.DropdownMenuItem",
    "androidx.compose.material3.ExperimentalMaterial3Api",
    "androidx.compose.material3.FloatingActionButton",
    "androidx.compose.material3.HorizontalDivider",
    "androidx.compose.material3.Icon",
    "androidx.compose.material3.IconButton",
    "androidx.compose.material3.MaterialTheme",
    "androidx.compose.material3.NavigationBar",
    "androidx.compose.material3.NavigationBarItem",
    "androidx.compose.material3.NavigationBarItemDefaults",
    "androidx.compose.material3.OutlinedTextField",
    "androidx.compose.material3.Scaffold",
    "androidx.compose.material3.SnackbarHost",
    "androidx.compose.material3.SnackbarHostState",
    "androidx.compose.material3.Surface",
    "androidx.compose.material3.Text",
    "androidx.compose.material3.TextButton",
    "androidx.compose.material3.TopAppBar",
    "androidx.compose.material3.TopAppBarDefaults",
    "androidx.compose.material3.LinearProgressIndicator",
    "androidx.compose.runtime.Composable",
    "androidx.compose.runtime.LaunchedEffect",
    "androidx.compose.runtime.collectAsState",
    "androidx.compose.runtime.getValue",
    "androidx.compose.runtime.mutableIntStateOf",
    "androidx.compose.runtime.mutableStateOf",
    "androidx.compose.runtime.remember",
    "androidx.compose.runtime.rememberCoroutineScope",
    "androidx.compose.runtime.saveable.rememberSaveable",
    "androidx.compose.runtime.setValue",
    "androidx.compose.ui.Alignment",
    "androidx.compose.ui.Modifier",
    "androidx.compose.ui.draw.clip",
    "androidx.compose.ui.geometry.Offset",
    "androidx.compose.ui.graphics.Color",
    "androidx.compose.ui.graphics.StrokeCap",
    "androidx.compose.ui.graphics.drawscope.Stroke",
    "androidx.compose.ui.graphics.graphicsLayer",
    "androidx.compose.ui.graphics.vector.ImageVector",
    "androidx.compose.ui.input.pointer.pointerInput",
    "androidx.compose.ui.platform.LocalContext",
    "androidx.compose.ui.text.font.FontWeight",
    "androidx.compose.ui.text.input.KeyboardType",
    "androidx.compose.ui.text.style.TextOverflow",
    "androidx.compose.ui.unit.dp",
    "androidx.compose.ui.unit.sp",
    "androidx.core.content.ContextCompat",
    "com.example.forestrysurvey.data.local.TaskEntity",
    "com.example.forestrysurvey.data.local.TreeEntity",
    "com.example.forestrysurvey.domain.HealthStatus",
    "com.example.forestrysurvey.domain.GrowthStatus",
    "com.example.forestrysurvey.domain.MediaType",
    "com.example.forestrysurvey.domain.TaskStatus",
    "com.example.forestrysurvey.util.DateFormats",
    "com.example.forestrysurvey.util.LocationTools",
    "com.example.forestrysurvey.util.MediaTools",
    "kotlinx.coroutines.launch",
    "java.text.SimpleDateFormat",
    "java.util.Date",
    "java.util.Locale",
]
for imp in imports:
    lines.append(f"import {imp}")
lines.append("")

# ── Main App ──
lines.append("@OptIn(ExperimentalMaterial3Api::class)")
lines.append("@Composable")
lines.append("fun ForestrySurveyApp(viewModel: SurveyViewModel) {")
lines.append("    val context = LocalContext.current")
lines.append("    val projects by viewModel.projects.collectAsState()")
lines.append("    val allTrees by viewModel.allTrees.collectAsState()")
lines.append("    val unassignedTrees by viewModel.unassignedTrees.collectAsState()")
lines.append("    val syncLogs by viewModel.syncLogs.collectAsState()")
lines.append("    val authState by viewModel.authState.collectAsState()")
lines.append("    val message by viewModel.message.collectAsState()")
lines.append("    var currentTab by remember { mutableIntStateOf(0) }")
lines.append("    val snackbarHostState = remember { SnackbarHostState() }")
lines.append("    val scope = rememberCoroutineScope()")
lines.append("")
lines.append("    // Login dialog")
lines.append("    val showLogin = authState.signedIn.not()")
lines.append("")
lines.append("    // Tree form dialog")
lines.append("    var showTreeForm by remember { mutableStateOf(false) }")
lines.append("    var treeFormProjectId by remember { mutableStateOf<String?>(null) }")
lines.append("")
lines.append("    // Project detail page")
lines.append("    var showProjectDetail by remember { mutableStateOf(false) }")
lines.append("    var detailProjectId by remember { mutableStateOf<String?>(null) }")
lines.append("")
lines.append("    // Project form dialog")
lines.append("    var showProjectForm by remember { mutableStateOf(false) }")
lines.append("")
lines.append("    // Import list dialog (assign unassigned trees)")
lines.append("    var showAssignDialog by remember { mutableStateOf(false) }")
lines.append("")
lines.append("    // Snackbar")
lines.append("    LaunchedEffect(message) {")
lines.append("        message?.let {")
lines.append("            snackbarHostState.showSnackbar(it)")
lines.append("            viewModel.consumeMessage()")
lines.append("        }")
lines.append("    }")
lines.append("")

# Login dialog
lines.append("    if (showLogin) {")
lines.append("        LoginDialog(")
lines.append(f"            onLogin = {{ phone, code -> viewModel.login(phone, code) }},")
lines.append("            onGuest = { viewModel.guestLogin() }")
lines.append("        )")
lines.append("    }")
lines.append("")

# Tree form
lines.append(f"    if (showTreeForm) {{")
lines.append("        TreeFormDialog(")
lines.append(f"            projectId = treeFormProjectId,")
lines.append(f"            onDismiss = {{ showTreeForm = false }},")
lines.append("            onSave = { projectId, species, dbh, height, crown, health, growth, notes, lat, lng ->")
lines.append("                viewModel.createTree(projectId, species, dbh, height, crown, health, growth, notes, lat, lng)")
lines.append(f"                showTreeForm = false")
lines.append("            }")
lines.append("        )")
lines.append("    }")
lines.append("")

# Project form
lines.append(f"    if (showProjectForm) {{")
lines.append("        ProjectFormDialog(")
lines.append(f"            onDismiss = {{ showProjectForm = false }},")
lines.append("            onSave = { name, area, manager, date ->")
lines.append("                viewModel.createProject(name, area, manager, date)")
lines.append(f"                showProjectForm = false")
lines.append("            }")
lines.append("        )")
lines.append("    }")
lines.append("")

# Assign dialog
lines.append(f"    if (showAssignDialog) {{")
lines.append("        AssignToProjectDialog(")
lines.append(f"            projects = projects,")
lines.append(f"            onDismiss = {{ showAssignDialog = false }},")
lines.append("            onAssign = { projectId ->")
lines.append("                viewModel.batchAssignUnassignedTrees(projectId)")
lines.append(f"                showAssignDialog = false")
lines.append("            }")
lines.append("        )")
lines.append("    }")
lines.append("")

# Project detail
lines.append(f"    if (showProjectDetail && detailProjectId != null) {{")
lines.append("        ProjectDetailPage(")
lines.append(f"            projectId = detailProjectId!!,")
lines.append(f"            viewModel = viewModel,")
lines.append(f"            onBack = {{ showProjectDetail = false }},")
lines.append(f"            onRecordTree = {{")
lines.append(f"                treeFormProjectId = detailProjectId")
lines.append(f"                showTreeForm = true")
lines.append(f"            }}")
lines.append("        )")
lines.append("    }")
lines.append("")

# Main scaffold
tabs = [CN["records"], CN["projects"], CN["messages"], CN["me"]]
lines.append(f"    if (!showLogin && !showProjectDetail) {{")
lines.append(f"        Scaffold(")
lines.append(f"            snackbarHost = {{ SnackbarHost(snackbarHostState) }},")
lines.append(f"            bottomBar = {{")
lines.append(f"                NavigationBar(containerColor = Color.White, tonalElevation = 1.dp) {{")
for i, tab in enumerate(tabs):
    selected_check = "currentTab == " + str(i)
    if i == 0:
        icon_sel = "Icons.Filled.Home"
        icon_unsel = "Icons.Outlined.Home"
    elif i == 1:
        icon_sel = "Icons.Filled.Folder"
        icon_unsel = "Icons.Outlined.Folder"
    elif i == 2:
        icon_sel = "Icons.AutoMirrored.Filled.Chat"
        icon_unsel = "Icons.AutoMirrored.Outlined.Chat"
    else:
        icon_sel = "Icons.Filled.Person"
        icon_unsel = "Icons.Outlined.Person"
    lines.append(f"                    NavigationBarItem(")
    lines.append(f"                        selected = {selected_check},")
    lines.append(f"                        onClick = {{ currentTab = {i} }},")
    lines.append(f"                        icon = {{ Icon(if ({selected_check}) {icon_sel} else {icon_unsel}, contentDescription = null) }},")
    lines.append(f'                        label = {{ Text("{tab}") }},')
    lines.append(f"                        colors = NavigationBarItemDefaults.colors(selectedIconColor = ForestGreen, selectedTextColor = ForestGreen, indicatorColor = MintLight)")
    lines.append(f"                    )")
lines.append(f"                }}")
lines.append(f"            }}")
lines.append(f"        ) {{ padding ->")
lines.append(f"            Box(Modifier.padding(padding).fillMaxSize()) {{")
lines.append(f"                AnimatedContent(targetState = currentTab, transitionSpec = {{ fadeIn(tween(300)) togetherWith fadeOut(tween(200)) }}, label = \"tab\") {{ tab ->")
lines.append(f"                    when (tab) {{")
lines.append(f"                        0 -> DashboardPage(viewModel, projects, allTrees, unassignedTrees, onQuickRecord = {{ treeFormProjectId = null; showTreeForm = true }}, onNewProject = {{ showProjectForm = true }}, onProjectTap = {{ id -> detailProjectId = id; showProjectDetail = true }},")
lines.append(f"                            onBatchAssign = {{ showAssignDialog = true }})")
lines.append(f"                        1 -> ProjectListPage(viewModel, projects, onProjectTap = {{ id -> detailProjectId = id; showProjectDetail = true }}, onNewProject = {{ showProjectForm = true }})")
lines.append(f"                        2 -> MessagesPage(syncLogs)")
lines.append(f"                        3 -> ProfilePage(viewModel, context)")
lines.append(f"                    }}")
lines.append(f"                }}")
lines.append(f"            }}")
lines.append(f"        }}")
lines.append(f"    }}")
lines.append("}")
lines.append("")

content = "\n".join(lines)
base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"
with open(os.path.join(base, "ForestrySurveyApp.kt"), "w", encoding="utf-8") as f:
    f.write(content)
print(f"Part 1 (main app): {len(content)} chars, {len(lines)} lines")
