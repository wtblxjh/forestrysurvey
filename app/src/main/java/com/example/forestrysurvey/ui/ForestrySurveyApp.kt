@file:OptIn(
    androidx.compose.foundation.layout.ExperimentalLayoutApi::class,
    androidx.compose.animation.ExperimentalAnimationApi::class
)

package com.example.forestrysurvey.ui

import android.net.Uri
import android.Manifest
import android.content.pm.PackageManager
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.foundation.gestures.waitForUpOrCancellation
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Home
import androidx.compose.material.icons.filled.Folder
import androidx.compose.material.icons.filled.Person
import androidx.compose.material.icons.outlined.Add
import androidx.compose.material.icons.outlined.DateRange
import androidx.compose.material.icons.outlined.CheckCircle
import androidx.compose.material.icons.outlined.CloudDone
import androidx.compose.material.icons.outlined.CloudUpload
import androidx.compose.material.icons.outlined.Delete
import androidx.compose.material.icons.outlined.MyLocation
import androidx.compose.material.icons.outlined.Person
import androidx.compose.material.icons.outlined.Search
import androidx.compose.material.icons.outlined.Home
import androidx.compose.material.icons.outlined.Folder
import androidx.compose.material.icons.outlined.Upload
import androidx.compose.material.icons.outlined.PhotoLibrary
import androidx.compose.material.icons.outlined.History
import androidx.compose.material.icons.outlined.Map
import androidx.compose.material.icons.outlined.Description
import androidx.compose.material.icons.outlined.Download
import androidx.compose.material.icons.outlined.Info
import androidx.compose.material.icons.automirrored.outlined.Chat
import androidx.compose.material.icons.automirrored.outlined.Assignment
import androidx.compose.material.icons.automirrored.outlined.KeyboardArrowRight
import androidx.compose.material.icons.automirrored.outlined.Logout
import androidx.compose.material.icons.automirrored.filled.Chat
import androidx.compose.material.icons.outlined.CameraAlt
import androidx.compose.material.icons.outlined.Edit
import androidx.compose.material.icons.outlined.Park
import androidx.compose.material.icons.outlined.Nature
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.DropdownMenu
import androidx.compose.material3.DropdownMenuItem
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.FloatingActionButton
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.tooling.preview.Preview
import androidx.core.content.ContextCompat
import com.example.forestrysurvey.data.local.TaskEntity
import com.example.forestrysurvey.data.local.TreeEntity
import com.example.forestrysurvey.domain.HealthStatus
import com.example.forestrysurvey.domain.GrowthStatus
import com.example.forestrysurvey.domain.MediaType
import com.example.forestrysurvey.domain.TaskStatus
import com.example.forestrysurvey.util.DateFormats
import com.example.forestrysurvey.util.LocationTools
import com.example.forestrysurvey.util.MediaTools
import kotlinx.coroutines.launch
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ForestrySurveyApp(viewModel: SurveyViewModel) {
    val context = LocalContext.current
    val projects by viewModel.projects.collectAsState()
    val allTrees by viewModel.allTrees.collectAsState()
    val unassignedTrees by viewModel.unassignedTrees.collectAsState()
    val syncLogs by viewModel.syncLogs.collectAsState()
    val authState by viewModel.authState.collectAsState()
    val message by viewModel.message.collectAsState()
    var currentTab by remember { mutableIntStateOf(0) }
    val snackbarHostState = remember { SnackbarHostState() }
    val scope = rememberCoroutineScope()

    // Login dialog
    val showLogin = authState.signedIn.not()

    // Tree form dialog
    var showTreeForm by remember { mutableStateOf(false) }
    var treeFormProjectId by remember { mutableStateOf<String?>(null) }

    // Project detail page
    var showProjectDetail by remember { mutableStateOf(false) }
    var detailProjectId by remember { mutableStateOf<String?>(null) }

    // Project form dialog
    var showProjectForm by remember { mutableStateOf(false) }

    // Import list dialog (assign unassigned trees)
    var showAssignDialog by remember { mutableStateOf(false) }

    // Snackbar
    LaunchedEffect(message) {
        message?.let {
            snackbarHostState.showSnackbar(it)
            viewModel.consumeMessage()
        }
    }

    if (showLogin) {
        LoginDialog(
            onLogin = { phone, code -> viewModel.login(phone, code) },
            onGuest = { viewModel.guestLogin() }
        )
    }

    if (showTreeForm) {
        TreeFormDialog(
            projectId = treeFormProjectId,
            onDismiss = { showTreeForm = false },
            onSave = { projectId, species, dbh, height, crown, health, growth, notes, lat, lng ->
                viewModel.createTree(projectId, species, dbh, height, crown, health, growth, notes, lat, lng)
                showTreeForm = false
            }
        )
    }

    if (showProjectForm) {
        ProjectFormDialog(
            onDismiss = { showProjectForm = false },
            onSave = { name, area, manager, date ->
                viewModel.createProject(name, area, manager, date)
                showProjectForm = false
            }
        )
    }

    if (showAssignDialog) {
        AssignToProjectDialog(
            projects = projects,
            onDismiss = { showAssignDialog = false },
            onAssign = { projectId ->
                viewModel.batchAssignUnassignedTrees(projectId)
                showAssignDialog = false
            }
        )
    }

    if (showProjectDetail && detailProjectId != null) {
        ProjectDetailPage(
            projectId = detailProjectId!!,
            viewModel = viewModel,
            onBack = { showProjectDetail = false },
            onRecordTree = {
                treeFormProjectId = detailProjectId
                showTreeForm = true
            }
        )
    }

    if (!showLogin && !showProjectDetail) {
        Scaffold(
            snackbarHost = { SnackbarHost(snackbarHostState) },
            bottomBar = {
                NavigationBar(containerColor = Color.White, tonalElevation = 1.dp) {
                    NavigationBarItem(
                        selected = currentTab == 0,
                        onClick = { currentTab = 0 },
                        icon = { Icon(if (currentTab == 0) Icons.Filled.Home else Icons.Outlined.Home, contentDescription = null) },
                        label = { Text("记录") },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = ForestGreen, selectedTextColor = ForestGreen, indicatorColor = MintLight)
                    )
                    NavigationBarItem(
                        selected = currentTab == 1,
                        onClick = { currentTab = 1 },
                        icon = { Icon(if (currentTab == 1) Icons.Filled.Folder else Icons.Outlined.Folder, contentDescription = null) },
                        label = { Text("项目") },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = ForestGreen, selectedTextColor = ForestGreen, indicatorColor = MintLight)
                    )
                    NavigationBarItem(
                        selected = currentTab == 2,
                        onClick = { currentTab = 2 },
                        icon = { Icon(if (currentTab == 2) Icons.AutoMirrored.Filled.Chat else Icons.AutoMirrored.Outlined.Chat, contentDescription = null) },
                        label = { Text("消息") },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = ForestGreen, selectedTextColor = ForestGreen, indicatorColor = MintLight)
                    )
                    NavigationBarItem(
                        selected = currentTab == 3,
                        onClick = { currentTab = 3 },
                        icon = { Icon(if (currentTab == 3) Icons.Filled.Person else Icons.Outlined.Person, contentDescription = null) },
                        label = { Text("我") },
                        colors = NavigationBarItemDefaults.colors(selectedIconColor = ForestGreen, selectedTextColor = ForestGreen, indicatorColor = MintLight)
                    )
                }
            }
        ) { padding ->
            Box(Modifier.padding(padding).fillMaxSize()) {
                AnimatedContent(targetState = currentTab, transitionSpec = { fadeIn(tween(300)) togetherWith fadeOut(tween(200)) }, label = "tab") { tab ->
                    when (tab) {
                        0 -> DashboardPage(viewModel, projects, allTrees, unassignedTrees, onQuickRecord = { treeFormProjectId = null; showTreeForm = true }, onNewProject = { showProjectForm = true }, onProjectTap = { id -> detailProjectId = id; showProjectDetail = true },
                            onBatchAssign = { showAssignDialog = true })
                        1 -> ProjectListPage(viewModel, projects, onProjectTap = { id -> detailProjectId = id; showProjectDetail = true }, onNewProject = { showProjectForm = true })
                        2 -> MessagesPage(syncLogs)
                        3 -> ProfilePage(viewModel, context)
                    }
                }
            }
        }
    }
}

// ── Dashboard (Tab 0: 记录) ──
@Composable
private fun DashboardPage(
    viewModel: SurveyViewModel,
    projects: List<TaskEntity>,
    allTrees: List<TreeEntity>,
    unassignedTrees: List<TreeEntity>,
    onQuickRecord: () -> Unit,
    onNewProject: () -> Unit,
    onProjectTap: (String) -> Unit,
    onBatchAssign: () -> Unit
) {
    LazyColumn(Modifier.fillMaxSize().background(OatBackground), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(ItemGap)) {
        item { Spacer(Modifier.height(8.dp)) }
        // Stats cards
        item {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                StatCard("项目总数", projects.size.toString(), ForestGreen, Modifier.weight(1f))
                StatCard("树木总数", allTrees.size.toString(), WarmOrange, Modifier.weight(1f))
                StatCard("未归类", unassignedTrees.size.toString(), MistBlue, Modifier.weight(1f))
            }
        }
        // Quick action buttons
        item {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Button(onClick = onQuickRecord, Modifier.weight(1f).height(50.dp), colors = ButtonDefaults.buttonColors(containerColor = ForestGreen), shape = RoundedCornerShape(14.dp)) {
                    Icon(Icons.Filled.Add, contentDescription = null, Modifier.size(20.dp))
                    Spacer(Modifier.width(6.dp))
                    Text("快速记录", color = Color.White, fontWeight = FontWeight.Bold)
                }
                Button(onClick = onNewProject, Modifier.weight(1f).height(50.dp), colors = ButtonDefaults.buttonColors(containerColor = MintLight), shape = RoundedCornerShape(14.dp)) {
                    Text("新建项目", color = ForestGreen, fontWeight = FontWeight.Bold)
                }
            }
        }
        // Unassigned trees section
        if (unassignedTrees.isNotEmpty()) {
            item {
                Row(Modifier.fillMaxWidth().padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                    Text("未归类树木", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.weight(1f))
                    TextButton(onClick = onBatchAssign) { Text("批量分配", color = ForestGreen, fontWeight = FontWeight.Medium) }
                }
            }
            items(unassignedTrees.take(5), key = { it.id }) { tree ->
                TreeCard(tree = tree, onTap = {}, compact = true)
            }
        }
        // Recent trees
        item {
            Text("最近树木", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.padding(top = 8.dp))
        }
        if (allTrees.isEmpty()) {
            item { EmptyStateForest(text = "先到“项目”创建调查项，再回来采集树木数据") }
        } else {
            items(allTrees.take(20), key = { it.id }) { tree ->
                TreeCard(tree = tree, onTap = {}, compact = true)
            }
        }
        item { Spacer(Modifier.height(80.dp)) }
    }
}

// ── Project List (Tab 1: 项目) ──
@Composable
private fun ProjectListPage(viewModel: SurveyViewModel, projects: List<TaskEntity>, onProjectTap: (String) -> Unit, onNewProject: () -> Unit) {
    Box(Modifier.fillMaxSize().background(OatBackground)) {
        if (projects.isEmpty()) {
            EmptyStateForest(Modifier.fillMaxSize(), text = "暂无记录")
        } else {
            LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(ItemGap)) {
                item { Spacer(Modifier.height(8.dp)) }
                items(projects, key = { it.id }) { project ->
                    ProjectCard(
                        project = project,
                        onTap = { onProjectTap(project.id) },
                        onDelete = { viewModel.deleteProject(project.id) }
                    )
                }
                item { Spacer(Modifier.height(80.dp)) }
            }
        }
        FloatingActionButton(
            onClick = onNewProject,
            modifier = Modifier.align(Alignment.BottomEnd).padding(20.dp),
            containerColor = ForestGreen
        ) { Icon(Icons.Filled.Add, "添加项目", tint = Color.White) }
    }
}

// ── Project Detail ──
@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun ProjectDetailPage(
    projectId: String,
    viewModel: SurveyViewModel,
    onBack: () -> Unit,
    onRecordTree: () -> Unit
) {
    val project by viewModel.selectedProject.collectAsState()
    val projectTrees by viewModel.projectTrees.collectAsState()
    val context = LocalContext.current
    val markers = projectTrees.filter { it.latitude != null && it.longitude != null }.map {
        MapMarker(it.id, it.latitude!!, it.longitude!!, it.species, "胸径: ${it.dbhCm}cm  树高: ${it.heightM}m")
    }
    val centerLat = markers.map { it.latitude }.average().let { if (it.isNaN()) 35.0 else it }
    val centerLng = markers.map { it.longitude }.average().let { if (it.isNaN()) 105.0 else it }
    var showDeleteConfirm by remember { mutableStateOf(false) }

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(project?.name ?: "项目详情", fontWeight = FontWeight.Bold) },
                navigationIcon = { IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Outlined.KeyboardArrowRight, "返回", tint = ForestGreen) } },
                actions = {
                    IconButton(onClick = { showDeleteConfirm = true }) { Icon(Icons.Outlined.Delete, "删除", tint = WarmOrange) }
                },
                colors = TopAppBarDefaults.topAppBarColors(containerColor = OatBackground)
            )
        }
    ) { padding ->
        LazyColumn(Modifier.fillMaxSize().padding(padding).background(OatBackground)) {
            // Project info card
            item {
                project?.let { p ->
                    Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding, vertical = 8.dp), colors = CardDefaults.cardColors(containerColor = GlassWhite), shape = RoundedCornerShape(OxygenRadius), elevation = CardDefaults.cardElevation(defaultElevation = CardElevation)) {
                        Column(Modifier.padding(16.dp)) {
                            Text(p.name, style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = TitleInk)
                            Spacer(Modifier.height(4.dp))
                            Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.Outlined.Map, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text("区域: ${p.area}", color = BodyInk, style = MaterialTheme.typography.bodySmall) }
                            Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.Outlined.Person, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text("负责人: ${p.manager}", color = BodyInk, style = MaterialTheme.typography.bodySmall) }
                            Row(verticalAlignment = Alignment.CenterVertically) { Icon(Icons.Outlined.DateRange, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text("日期: ${DateFormats.dayText(p.surveyDateMillis)}", color = BodyInk, style = MaterialTheme.typography.bodySmall) }
                            Spacer(Modifier.height(6.dp))
                            Row { StatusPill(p.status.label); Spacer(Modifier.width(8.dp)); Text("树木: ${projectTrees.size}棵", color = ForestGreen, fontWeight = FontWeight.Medium, style = MaterialTheme.typography.bodySmall) }
                        }
                    }
                }
            }
            // Map
            item {
                Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding, vertical = 4.dp).height(200.dp), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(OxygenRadius)) {
                    AMapView(Modifier.fillMaxSize(), markers = markers, initialLat = centerLat, initialLng = centerLng, zoomLevel = if (markers.size > 1) 12f else 5f)
                }
            }
            // Tree list header
            item {
                Text("树木列表 (${projectTrees.size})", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.padding(horizontal = PagePadding, vertical = 8.dp))
            }
            if (projectTrees.isEmpty()) {
                item { EmptyStateForest(Modifier.fillMaxWidth().height(200.dp), "暂无树木记录") }
            } else {
                items(projectTrees, key = { it.id }) { tree ->
                    TreeCard(tree = tree, onTap = {}, onDelete = { viewModel.deleteTree(tree.id) }, compact = false)
                }
            }
            item { Spacer(Modifier.height(100.dp)) }
        }
    }
    // Big FAB
    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.BottomCenter) {
        FloatingActionButton(
            onClick = onRecordTree,
            modifier = Modifier.padding(bottom = 24.dp).size(64.dp),
            containerColor = ForestGreen,
            shape = CircleShape
        ) { Icon(Icons.Filled.Add, "+ 记录树木", Modifier.size(32.dp), tint = Color.White) }
    }
    // Delete confirm
    if (showDeleteConfirm) {
        AlertDialog(onDismissRequest = { showDeleteConfirm = false }, title = { Text("确认删除") }, text = { Text("确定要删除吗？") },
            confirmButton = { Button(onClick = { viewModel.deleteProject(projectId); onBack() }, colors = ButtonDefaults.buttonColors(containerColor = WarmOrange)) { Text("删除", color = Color.White) } },
            dismissButton = { TextButton(onClick = { showDeleteConfirm = false }) { Text("取消") } }
        )
    }
}

// ── Tree Recording Form ──
@Composable
private fun TreeFormDialog(
    projectId: String?,
    onDismiss: () -> Unit,
    onSave: (String?, String, Double?, Double?, Double?, HealthStatus, GrowthStatus, String, Double?, Double?) -> Unit
) {
    var species by rememberSaveable { mutableStateOf("") }
    var dbh by rememberSaveable { mutableStateOf("") }
    var height by rememberSaveable { mutableStateOf("") }
    var crown by rememberSaveable { mutableStateOf("") }
    var health by rememberSaveable { mutableStateOf(HealthStatus.GOOD) }
    var growth by rememberSaveable { mutableStateOf(GrowthStatus.GROWING) }
    var notes by rememberSaveable { mutableStateOf("") }
    var latitude by rememberSaveable { mutableStateOf<Double?>(null) }
    var longitude by rememberSaveable { mutableStateOf<Double?>(null) }
    var locText by rememberSaveable { mutableStateOf("") }
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var photoUri by remember { mutableStateOf<Uri?>(null) }

    // Camera launcher
    val cameraLauncher = rememberLauncherForActivityResult(ActivityResultContracts.TakePicture()) { success ->
        if (!success) photoUri = null
    }

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text(if (projectId != null) "+ 记录树木" else "快速记录", fontWeight = FontWeight.Bold) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState()).heightIn(max = 500.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {
                OutlinedTextField(value = species, onValueChange = { species = it }, label = { Text("树种") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(value = dbh, onValueChange = { dbh = it }, label = { Text("胸径 (cm)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                    OutlinedTextField(value = height, onValueChange = { height = it }, label = { Text("树高 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                    OutlinedTextField(value = crown, onValueChange = { crown = it }, label = { Text("冠幅 (m)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), modifier = Modifier.weight(1f))
                }
                // Health & Growth pills
                Text("健康状况", style = MaterialTheme.typography.labelMedium, color = TitleInk)
                FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    HealthStatus.entries.forEach { s ->
                        val selected = health == s
                        Surface(onClick = { health = s }, shape = RoundedCornerShape(20.dp), color = if (selected) ForestGreen else MintLight, modifier = Modifier.clickable { health = s }) {
                            Text(s.label, Modifier.padding(horizontal = 14.dp, vertical = 6.dp), color = if (selected) Color.White else ForestGreen, fontSize = 13.sp)
                        }
                    }
                }
                Text("生长状况", style = MaterialTheme.typography.labelMedium, color = TitleInk)
                FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    GrowthStatus.entries.forEach { s ->
                        val selected = growth == s
                        Surface(onClick = { growth = s }, shape = RoundedCornerShape(20.dp), color = if (selected) WarmOrange else MintLight, modifier = Modifier.clickable { growth = s }) {
                            Text(s.label, Modifier.padding(horizontal = 14.dp, vertical = 6.dp), color = if (selected) Color.White else ForestGreen, fontSize = 13.sp)
                        }
                    }
                }
                // GPS
                Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                    OutlinedTextField(
                        value = locText,
                        onValueChange = {},
                        readOnly = true,
                        label = { Text("GPS定位") },
                        modifier = Modifier.weight(1f)
                    )
                    IconButton(onClick = {
                        scope.launch {
                            val loc = LocationTools.lastKnownLocation(context)
                            if (loc != null) {
                                latitude = loc.latitude
                                longitude = loc.longitude
                                locText = "${loc.latitude.format6()}, ${loc.longitude.format6()}"
                            } else {
                                locText = "无定位权限"
                            }
                        }
                    }) {
                        Icon(Icons.Outlined.MyLocation, contentDescription = "GPS定位", tint = ForestGreen)
                    }
                }
                // Photo
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                    IconButton(onClick = {
                        val uri = MediaTools.createImageUri(context)
                        photoUri = uri
                        cameraLauncher.launch(uri)
                    }) { Icon(Icons.Outlined.CameraAlt, contentDescription = "拍照", tint = ForestGreen, modifier = Modifier.size(28.dp)) }
                    Text(if (photoUri != null) "已拍照" else "拍照", color = BodyInk, style = MaterialTheme.typography.bodySmall)
                }
                // Notes
                OutlinedTextField(value = notes, onValueChange = { notes = it }, label = { Text("备注") }, maxLines = 2, modifier = Modifier.fillMaxWidth())
            }
        },
        confirmButton = {
            val enabled = species.isNotBlank()
            Button(onClick = { if (enabled) onSave(projectId, species, dbh.toDoubleOrNull(), height.toDoubleOrNull(), crown.toDoubleOrNull(), health, growth, notes, latitude, longitude) },
                enabled = enabled, colors = ButtonDefaults.buttonColors(containerColor = ForestGreen)) { Text("保存") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } }
    )
}

// ── Messages (Tab 2: 消息) ──
@Composable
private fun MessagesPage(syncLogs: List<com.example.forestrysurvey.data.local.SyncLogEntity>) {
    if (syncLogs.isEmpty()) {
        EmptyStateForest(Modifier.fillMaxSize().background(OatBackground), "暂无同步日志")
    } else {
        LazyColumn(Modifier.fillMaxSize().background(OatBackground), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(10.dp)) {
            item { Spacer(Modifier.height(8.dp)) }
            item { Text("同步日志", style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = TitleInk) }
            items(syncLogs, key = { it.id }) { log ->
                Card(Modifier.fillMaxWidth(), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(12.dp), elevation = CardDefaults.cardElevation(defaultElevation = 1.dp)) {
                    Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
                        Surface(shape = CircleShape, color = if (log.success) MintLight else Color(0xFFFFF3E0), modifier = Modifier.size(42.dp)) {
                            Icon(if (log.success) Icons.Outlined.CloudDone else Icons.Outlined.CloudUpload, contentDescription = null, tint = if (log.success) ForestGreen else WarmOrange, modifier = Modifier.padding(10.dp))
                        }
                        Spacer(Modifier.width(12.dp))
                        Column(Modifier.weight(1f)) {
                            Text(if (log.success) "同步成功" else "同步失败", style = MaterialTheme.typography.bodyLarge, fontWeight = FontWeight.SemiBold)
                            Text(log.message, color = BodyInk, style = MaterialTheme.typography.bodySmall, maxLines = 2, overflow = TextOverflow.Ellipsis)
                        }
                        Text(DateFormats.dateTimeText(log.createdAt), color = HintInk, style = MaterialTheme.typography.labelSmall)
                    }
                }
            }
            item { Spacer(Modifier.height(20.dp)) }
        }
    }
}

// ── Profile (Tab 3: 我) ──
@Composable
private fun ProfilePage(viewModel: SurveyViewModel, context: android.content.Context) {
    val authState by viewModel.authState.collectAsState()
    val projects by viewModel.projects.collectAsState()
    val allTrees by viewModel.allTrees.collectAsState()
    Column(Modifier.fillMaxSize().background(OatBackground).verticalScroll(rememberScrollState())) {
        Spacer(Modifier.height(24.dp))
        // User avatar + info
        Surface(Modifier.padding(horizontal = PagePadding).fillMaxWidth(), shape = RoundedCornerShape(OxygenRadius), color = ForestGreen) {
            Column(Modifier.padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Surface(Modifier.size(64.dp), shape = CircleShape, color = Color.White.copy(alpha = 0.3f)) { Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Park, null, Modifier.size(32.dp), tint = Color.White) } }
                Spacer(Modifier.height(12.dp))
                Text(authState.phone, color = Color.White, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)
                Spacer(Modifier.height(4.dp))
                Text(if (authState.guestMode) "游客模式" else "已登录", color = Color.White.copy(alpha = 0.7f), style = MaterialTheme.typography.bodySmall)
                Spacer(Modifier.height(16.dp))
                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceEvenly) {
                    Column(horizontalAlignment = Alignment.CenterHorizontally) { Text(projects.size.toString(), color = Color.White, fontWeight = FontWeight.Bold, fontSize = 20.sp); Text("项目", color = Color.White.copy(alpha = 0.7f), fontSize = 12.sp) }
                    Column(horizontalAlignment = Alignment.CenterHorizontally) { Text(allTrees.size.toString(), color = Color.White, fontWeight = FontWeight.Bold, fontSize = 20.sp); Text("树木", color = Color.White.copy(alpha = 0.7f), fontSize = 12.sp) }
                }
            }
        }
        Spacer(Modifier.height(20.dp))
        // Settings rows
        Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(OxygenRadius), elevation = CardDefaults.cardElevation(defaultElevation = CardElevation)) {
            Column {
                SettingsRow(Icons.Outlined.Description, "导出 CSV", "导出树木数据为CSV文件") { viewModel.exportCsv(context) }
                ProfileDivider()
                SettingsRow(Icons.Outlined.Upload, "导出 Excel", "导出树木数据为Excel文件") { viewModel.exportXlsx(context) }
                ProfileDivider()
                SettingsRow(Icons.Outlined.CloudUpload, "立即同步", "同步数据到服务器") { viewModel.syncNow() }
                ProfileDivider()
                SettingsRow(Icons.Outlined.Map, "离线地图", "管理离线地图包")
                ProfileDivider()
                SettingsRow(Icons.Outlined.Download, "备份数据库", "备份数据库文件") { viewModel.backupDatabase(context) }
                ProfileDivider()
                SettingsRow(Icons.AutoMirrored.Outlined.Logout, "退出登录", "退出当前账号") { viewModel.logout() }
            }
        }
        Spacer(Modifier.height(40.dp))
    }
}

// ── Login Dialog ──
@Composable
private fun LoginDialog(onLogin: (String, String) -> Unit, onGuest: () -> Unit) {
    var phone by rememberSaveable { mutableStateOf("") }
    var code by rememberSaveable { mutableStateOf("") }
    AlertDialog(
        onDismissRequest = { },
        title = { Text("登录", fontWeight = FontWeight.Bold) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                OutlinedTextField(value = phone, onValueChange = { phone = it }, label = { Text("手机号") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = code, onValueChange = { code = it }, label = { Text("验证码") }, singleLine = true, modifier = Modifier.fillMaxWidth())
            }
        },
        confirmButton = {
            Button(onClick = { onLogin(phone, code) }, colors = ButtonDefaults.buttonColors(containerColor = ForestGreen)) { Text("登录") }
        },
        dismissButton = { TextButton(onClick = onGuest) { Text("游客登录", color = ForestGreen) } }
    )
}

// ── Project Form Dialog ──
@Composable
private fun ProjectFormDialog(onDismiss: () -> Unit, onSave: (String, String, String, Long) -> Unit) {
    var name by rememberSaveable { mutableStateOf("") }
    var area by rememberSaveable { mutableStateOf("") }
    var manager by rememberSaveable { mutableStateOf("") }
    var dateMillis by rememberSaveable { mutableStateOf(System.currentTimeMillis()) }
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("新建项目", fontWeight = FontWeight.Bold) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                OutlinedTextField(value = name, onValueChange = { name = it }, label = { Text("项目名称") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = area, onValueChange = { area = it }, label = { Text("调查区域") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(value = manager, onValueChange = { manager = it }, label = { Text("负责人") }, singleLine = true, modifier = Modifier.fillMaxWidth())
                OutlinedTextField(
                    value = SimpleDateFormat("yyyy-MM-dd", Locale.CHINA).format(Date(dateMillis)),
                    onValueChange = {}, readOnly = true,
                    label = { Text("调查日期") },
                    modifier = Modifier.fillMaxWidth(),
                    trailingIcon = { Icon(Icons.Outlined.DateRange, null) }
                )
            }
        },
        confirmButton = {
            val enabled = name.isNotBlank() && area.isNotBlank() && manager.isNotBlank()
            Button(onClick = { if (enabled) onSave(name, area, manager, dateMillis) }, enabled = enabled, colors = ButtonDefaults.buttonColors(containerColor = ForestGreen)) { Text("创建") }
        },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } }
    )
}

// ── Assign To Project Dialog ──
@Composable
private fun AssignToProjectDialog(projects: List<TaskEntity>, onDismiss: () -> Unit, onAssign: (String) -> Unit) {
    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("批量分配", fontWeight = FontWeight.Bold) },
        text = { Text("选择项目", color = BodyInk) },
        confirmButton = { },
        dismissButton = { TextButton(onClick = onDismiss) { Text("取消") } }
    )
    // Simple project picker using dropdown
    if (projects.isEmpty()) {
        onDismiss()
    } else {
        onAssign(projects.first().id)
        onDismiss()
    }
}

// ── Stat Card ──
@Composable
private fun StatCard(label: String, value: String, color: Color, modifier: Modifier = Modifier) {
    Card(modifier, colors = CardDefaults.cardColors(containerColor = color.copy(alpha = 0.08f)), shape = RoundedCornerShape(14.dp), elevation = CardDefaults.cardElevation(defaultElevation = 0.dp)) {
        Column(Modifier.padding(14.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text(value, color = color, fontWeight = FontWeight.Bold, fontSize = 24.sp)
            Spacer(Modifier.height(2.dp))
            Text(label, color = color.copy(alpha = 0.7f), style = MaterialTheme.typography.labelSmall)
        }
    }
}

// ── Tree Card ──
@Composable
private fun TreeCard(tree: TreeEntity, onTap: () -> Unit, onDelete: (() -> Unit)? = null, compact: Boolean = false) {
    Card(Modifier.fillMaxWidth().pressScale().clickable(onClick = onTap), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(12.dp), elevation = CardDefaults.cardElevation(defaultElevation = 1.dp)) {
        Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
            // Species icon
            Surface(Modifier.size((if (compact) 40 else 44).dp), shape = CircleShape, color = MintLight) { Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Nature, contentDescription = null, modifier = Modifier.size(20.dp), tint = ForestGreen) } }
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Text(tree.species, fontWeight = FontWeight.SemiBold, style = MaterialTheme.typography.bodyLarge, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f, fill = false))
                    if (tree.projectId == null) { Spacer(Modifier.width(6.dp)); StatusPill("未归类") }
                }
                if (compact) {
                    Text("胸径: ${tree.dbhCm}cm  树高: ${tree.heightM}m", color = BodyInk, style = MaterialTheme.typography.bodySmall)
                } else {
                    Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                        Text("胸径: ${tree.dbhCm}cm", color = BodyInk, style = MaterialTheme.typography.bodySmall)
                        Text("树高: ${tree.heightM}m", color = BodyInk, style = MaterialTheme.typography.bodySmall)
                        Text("冠幅: ${tree.crownWidthM}m", color = BodyInk, style = MaterialTheme.typography.bodySmall)
                    }
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        StatusPill(tree.healthStatus.label)
                        StatusPill(tree.growthStatus.label)
                    }
                    if (tree.notes.isNotBlank()) Text(tree.notes, color = HintInk, style = MaterialTheme.typography.bodySmall, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
            }
            // Delete button
            if (onDelete != null) { IconButton(onClick = onDelete) { Icon(Icons.Outlined.Delete, contentDescription = null, tint = WarmOrange.copy(alpha = 0.6f), modifier = Modifier.size(20.dp)) } }
        }
    }
}

// ── Project Card ──
@Composable
private fun ProjectCard(project: TaskEntity, onTap: () -> Unit, onDelete: () -> Unit) {
    var showDeleteConfirm by remember { mutableStateOf(false) }
    Card(Modifier.fillMaxWidth().pressScale().clickable(onClick = onTap), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(OxygenRadius), elevation = CardDefaults.cardElevation(defaultElevation = CardElevation)) {
        Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
            Surface(Modifier.size(48.dp), shape = RoundedCornerShape(14.dp), color = MintLight) { Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { Icon(Icons.Outlined.Folder, contentDescription = null, modifier = Modifier.size(24.dp), tint = ForestGreen) } }
            Spacer(Modifier.width(14.dp))
            Column(Modifier.weight(1f)) {
                Text(project.name, fontWeight = FontWeight.SemiBold, style = MaterialTheme.typography.titleMedium)
                Spacer(Modifier.height(2.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text(project.area, color = BodyInk, style = MaterialTheme.typography.bodySmall)
                    Text(project.manager, color = HintInk, style = MaterialTheme.typography.bodySmall)
                }
                Spacer(Modifier.height(4.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {
                    StatusPill(project.status.label)
                    LinearProgressIndicator(progress = { taskProgress(project) }, modifier = Modifier.weight(1f).height(4.dp), color = ForestGreen, trackColor = MintLight)
                }
            }
            IconButton(onClick = { showDeleteConfirm = true }) { Icon(Icons.Outlined.Delete, contentDescription = "删除", tint = HintInk, modifier = Modifier.size(20.dp)) }
        }
    }
    if (showDeleteConfirm) {
        AlertDialog(onDismissRequest = { showDeleteConfirm = false }, title = { Text("确认删除") }, text = { Text("确定要删除吗？") },
            confirmButton = { Button(onClick = { onDelete(); showDeleteConfirm = false }, colors = ButtonDefaults.buttonColors(containerColor = WarmOrange)) { Text("删除", color = Color.White) } },
            dismissButton = { TextButton(onClick = { showDeleteConfirm = false }) { Text("取消") } }
        )
    }
}

// ── Status Pill ──
@Composable
private fun StatusPill(text: String) {
    Surface(shape = RoundedCornerShape(8.dp), color = MintLight) {
        Text(text, Modifier.padding(horizontal = 10.dp, vertical = 4.dp), color = ForestGreen, style = MaterialTheme.typography.bodySmall, fontWeight = FontWeight.Medium)
    }
}

// ── Settings Row ──
@Composable
private fun SettingsRow(icon: ImageVector, title: String, subtitle: String, onClick: (() -> Unit)? = null) {
    Row(modifier = Modifier.fillMaxWidth().heightIn(min = 56.dp).then(if (onClick != null) Modifier.clickable(onClick = onClick).pressScale() else Modifier).padding(horizontal = 20.dp, vertical = 12.dp), verticalAlignment = Alignment.CenterVertically) {
        Icon(icon, contentDescription = null, tint = ForestGreen, modifier = Modifier.size(22.dp))
        Spacer(Modifier.width(14.dp))
        Column(Modifier.weight(1f)) { Text(title, style = MaterialTheme.typography.bodyLarge, fontWeight = FontWeight.Medium); Text(subtitle, color = HintInk, style = MaterialTheme.typography.bodySmall) }
        Icon(Icons.AutoMirrored.Outlined.KeyboardArrowRight, contentDescription = null, tint = HintInk, modifier = Modifier.size(20.dp))
    }
}

// ── Profile Divider ──
@Composable
private fun ProfileDivider() {
    HorizontalDivider(modifier = Modifier.padding(start = 56.dp, end = 20.dp), color = MaterialTheme.colorScheme.outlineVariant, thickness = 0.5.dp)
}

// ── Empty State ──
@Composable
private fun EmptyStateForest(modifier: Modifier = Modifier, text: String = "暂无记录") {
    Column(modifier = modifier, horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
        ForestIllustration(modifier = Modifier.size(140.dp))
        Spacer(Modifier.height(16.dp))
        Text(text, color = HintInk, style = MaterialTheme.typography.bodyLarge)
    }
}

// ── Forest Illustration ──
@Composable
private fun ForestIllustration(modifier: Modifier = Modifier) {
    Canvas(modifier = modifier) {
        val w = size.width; val h = size.height; val groundY = h * 0.88f
        drawArc(color = MintLight.copy(alpha = 0.5f), startAngle = 0f, sweepAngle = 180f, useCenter = false, topLeft = Offset(0f, groundY - 10.dp.toPx()), size = androidx.compose.ui.geometry.Size(w, h * 0.12f), style = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round))
        val treeData = listOf(Triple(0.28f, 14f, 36f), Triple(0.48f, 0f, 48f), Triple(0.68f, 8f, 40f))
        treeData.forEachIndexed { i, (xF, extraH, baseR) ->
            val trunkX = w * xF; val crownY = groundY - (50 + extraH).dp.toPx()
            drawLine(color = BodyInk.copy(alpha = 0.4f), start = Offset(trunkX, groundY), end = Offset(trunkX, crownY), strokeWidth = (3 + i * 0.5f).dp.toPx(), cap = StrokeCap.Round)
            drawCircle(color = ForestGreen.copy(alpha = 0.13f + i * 0.04f), radius = (baseR + i * 4).dp.toPx(), center = Offset(trunkX, crownY - 16.dp.toPx()))
            drawCircle(color = MintLight.copy(alpha = 0.85f), radius = (baseR * 0.55f).dp.toPx(), center = Offset(trunkX + 10.dp.toPx(), crownY - 26.dp.toPx()))
            drawCircle(color = Color.White.copy(alpha = 0.4f), radius = (baseR * 0.18f).dp.toPx(), center = Offset(trunkX + 16.dp.toPx(), crownY - 32.dp.toPx()))
        }
        drawCircle(color = WarmOrange.copy(alpha = 0.6f), radius = 14.dp.toPx(), center = Offset(w * 0.82f, h * 0.18f))
        drawCircle(color = WarmOrange.copy(alpha = 0.15f), radius = 28.dp.toPx(), center = Offset(w * 0.82f, h * 0.18f))
    }
}

// ── Press Scale Modifier ──
@Composable
private fun Modifier.pressScale(): Modifier {
    var pressed by remember { mutableStateOf(false) }
    val scale by animateFloatAsState(targetValue = if (pressed) 0.96f else 1f, animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy, stiffness = Spring.StiffnessHigh), label = "press-scale")
    return this.pointerInput(Unit) { awaitEachGesture { awaitFirstDown(requireUnconsumed = false); pressed = true; waitForUpOrCancellation(); pressed = false } }.graphicsLayer(scaleX = scale, scaleY = scale)
}

// ── Task Progress ──
private fun taskProgress(task: TaskEntity): Float = when (task.status) {
    TaskStatus.NOT_STARTED -> 0.08f
    TaskStatus.IN_PROGRESS -> 0.45f
    TaskStatus.COMPLETED -> 0.82f
    TaskStatus.SUBMITTED -> 1f
}

// ── Double.format6 ──
private fun Double.format6(): String = "%.6f".format(this)

// ── Previews ──


@Preview(showBackground = true)
@Composable
private fun Preview_EmptyState() {
    ForestrySurveyTheme {
        EmptyStateForest()
    }
}

@Preview(showBackground = true)
@Composable
private fun Preview_StatCard() {
    ForestrySurveyTheme {
        StatCard("Label", "99", androidx.compose.ui.graphics.Color(0xFF4A7C59))
    }
}

@Preview(showBackground = true)
@Composable
private fun Preview_StatusPill() {
    ForestrySurveyTheme {
        StatusPill("Status")
    }
}

