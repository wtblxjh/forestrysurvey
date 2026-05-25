import os, sys
sys.stdout.reconfigure(encoding='utf-8')

base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"

lines = []
lines.append("package com.example.forestrysurvey.ui")
lines.append("")
lines.append("import android.app.Application")
lines.append("import android.net.Uri")
lines.append("import androidx.lifecycle.AndroidViewModel")
lines.append("import androidx.lifecycle.ViewModel")
lines.append("import androidx.lifecycle.ViewModelProvider")
lines.append("import androidx.lifecycle.viewModelScope")
lines.append("import com.example.forestrysurvey.ForestrySurveyApplication")
lines.append("import com.example.forestrysurvey.domain.HealthStatus")
lines.append("import com.example.forestrysurvey.domain.GrowthStatus")
lines.append("import com.example.forestrysurvey.domain.MediaType")
lines.append("import com.example.forestrysurvey.domain.TaskStatus")
lines.append("import com.example.forestrysurvey.util.LocationTools")
lines.append("import kotlinx.coroutines.ExperimentalCoroutinesApi")
lines.append("import kotlinx.coroutines.flow.MutableStateFlow")
lines.append("import kotlinx.coroutines.flow.SharingStarted")
lines.append("import kotlinx.coroutines.flow.StateFlow")
lines.append("import kotlinx.coroutines.flow.asStateFlow")
lines.append("import kotlinx.coroutines.flow.combine")
lines.append("import kotlinx.coroutines.flow.flatMapLatest")
lines.append("import kotlinx.coroutines.flow.flowOf")
lines.append("import kotlinx.coroutines.flow.stateIn")
lines.append("import kotlinx.coroutines.launch")
lines.append("")

# data class
lines.append("data class AuthState(")
lines.append("    val signedIn: Boolean = false,")
lines.append("    val guestMode: Boolean = false,")
lines.append("    val phone: String = \"\"")
lines.append(")")
lines.append("")

lines.append("@OptIn(ExperimentalCoroutinesApi::class)")
lines.append("class SurveyViewModel(application: Application) : AndroidViewModel(application) {")

# fields
lines.append("    private val app = application as ForestrySurveyApplication")
lines.append("    private val surveyRepository = app.surveyRepository")
lines.append("    private val exportRepository = app.exportRepository")
lines.append("    private val syncRepository = app.syncRepository")
lines.append("    private val aiRepository = app.aiRepository")
lines.append("")
lines.append("    private val _authState = MutableStateFlow(AuthState())")
lines.append("    val authState: StateFlow<AuthState> = _authState.asStateFlow()")
lines.append("")
lines.append("    private val _selectedProjectId = MutableStateFlow<String?>(null)")
lines.append("    val selectedProjectId: StateFlow<String?> = _selectedProjectId.asStateFlow()")
lines.append("")
lines.append("    private val _message = MutableStateFlow<String?>(null)")
lines.append("    val message: StateFlow<String?> = _message.asStateFlow()")
lines.append("")
lines.append("    val projects = surveyRepository.observeTasks()")
lines.append("        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")
lines.append("    val selectedProject = combine(projects, selectedProjectId) { list, id ->")
lines.append("        list.firstOrNull { it.id == id } ?: list.firstOrNull()")
lines.append("    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)")
lines.append("")
lines.append("    val projectTrees = selectedProjectId.flatMapLatest { id ->")
lines.append("        if (id != null) surveyRepository.observeTreesByProject(id)")
lines.append("        else flowOf(emptyList())")
lines.append("    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")
lines.append("    val unassignedTrees = surveyRepository.observeUnassignedTrees()")
lines.append("        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")
lines.append("    val allTrees = surveyRepository.observeAllTrees()")
lines.append("        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")
lines.append("    val offlineMaps = surveyRepository.observeOfflineMaps()")
lines.append("        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")
lines.append("    val syncLogs = surveyRepository.observeSyncLogs()")
lines.append("        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())")
lines.append("")

# init
lines.append("    init {")
lines.append("        viewModelScope.launch {")
lines.append("            projects.collect { list ->")
lines.append("                if (_selectedProjectId.value == null && list.isNotEmpty()) {")
lines.append("                    _selectedProjectId.value = list.first().id")
lines.append("                }")
lines.append("            }")
lines.append("        }")
lines.append("    }")

# Chinese helper
CN = {
    "login_ok": "\u767b\u5f55\u6210\u529f",
    "guest_ok": "\u5df2\u4ee5\u6e38\u5ba2\u6a21\u5f0f\u767b\u5f55\uff0c\u6570\u636e\u4ec5\u4fdd\u5b58\u5728\u672c\u5730",
    "logged_out": "\u5df2\u9000\u51fa\u767b\u5f55",
    "enter_phone": "\u8bf7\u8f93\u5165\u624b\u673a\u53f7\u548c\u9a8c\u8bc1\u7801",
    "project_created": "\u9879\u76ee\u5df2\u521b\u5efa",
    "project_failed": "\u9879\u76ee\u521b\u5efa\u5931\u8d25",
    "project_deleted": "\u9879\u76ee\u5df2\u5220\u9664",
    "tree_saved": "\u6811\u6728\u5df2\u4fdd\u5b58",
    "tree_failed": "\u6811\u6728\u4fdd\u5b58\u5931\u8d25",
    "tree_deleted": "\u6811\u6728\u5df2\u5220\u9664",
    "tree_assigned": "\u6811\u6728\u5df2\u5206\u914d\u5230\u9879\u76ee",
    "trees_batched": "\u672a\u5f52\u7c7b\u6811\u6728\u5df2\u6279\u91cf\u5206\u914d",
    "tree_unassigned": "\u6811\u6728\u5df2\u79fb\u51fa\u9879\u76ee",
    "csv_ok": "CSV\u5df2\u5bfc\u51fa\uff1a",
    "xlsx_ok": "Excel\u5df2\u5bfc\u51fa\uff1a",
    "db_backup": "\u6570\u636e\u5e93\u5907\u4efd\uff1a",
    "export_fail": "\u5bfc\u51fa\u5931\u8d25",
    "backup_fail": "\u5907\u4efd\u5931\u8d25",
    "guest_no_sync": "\u6e38\u5ba2\u6a21\u5f0f\u4e0d\u4f1a\u4e0a\u4f20\u6570\u636e\uff0c\u8bf7\u767b\u5f55\u540e\u540c\u6b65",
    "sync_fail": "\u540c\u6b65\u5931\u8d25",
    "offline_added": "\u79bb\u7ebf\u5730\u56fe\u5305\u5df2\u767b\u8bb0",
    "offline_removed": "\u79bb\u7ebf\u5730\u56fe\u5305\u5df2\u79fb\u9664",
    "ai_tree": "\u8bc6\u522b\u7ed3\u679c\uff1a",
    "ai_disease": "\u75c5\u866b\u5bb3\u8bc6\u522b\uff1a",
    "guest": "\u6e38\u5ba2",
}

# auth methods
lines.append("")
lines.append("    fun login(phone: String, code: String) {")
lines.append(f"        if (phone.trim().length < 11 || code.trim().length < 4) {{ showMessage(\"{CN['enter_phone']}\"); return }}")
lines.append("        _authState.value = AuthState(signedIn = true, guestMode = false, phone = phone.trim())")
lines.append(f"        showMessage(\"{CN['login_ok']}\")")
lines.append("    }")
lines.append("")
lines.append("    fun guestLogin() {")
lines.append(f"        _authState.value = AuthState(signedIn = true, guestMode = true, phone = \"{CN['guest']}\")")
lines.append(f"        showMessage(\"{CN['guest_ok']}\")")
lines.append("    }")
lines.append("")
lines.append("    fun logout() {")
lines.append("        _authState.value = AuthState()")
lines.append("        _selectedProjectId.value = null")
lines.append(f"        showMessage(\"{CN['logged_out']}\")")
lines.append("    }")

# project methods
lines.append("")
lines.append("    fun selectProject(projectId: String?) { _selectedProjectId.value = projectId }")
lines.append("")
lines.append("    fun createProject(name: String, area: String, manager: String, surveyDateMillis: Long) {")
lines.append("        viewModelScope.launch {")
lines.append("            surveyRepository.createProject(name, area, manager, surveyDateMillis, _authState.value.guestMode)")
lines.append(f"                .onSuccess {{ id -> _selectedProjectId.value = id; showMessage(\"{CN['project_created']}\") }}")
lines.append(f"                .onFailure {{ showMessage(it.message ?: \"{CN['project_failed']}\") }}")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun deleteProject(projectId: String) {")
lines.append("        viewModelScope.launch {")
lines.append("            surveyRepository.deleteProject(projectId)")
lines.append(f"            showMessage(\"{CN['project_deleted']}\")")
lines.append("        }")
lines.append("    }")

# tree methods
lines.append("")
lines.append("    fun createTree(projectId: String?, species: String, dbhCm: Double?, heightM: Double?, crownWidthM: Double?,")
lines.append("                   healthStatus: HealthStatus, growthStatus: GrowthStatus, notes: String,")
lines.append("                   latitude: Double? = null, longitude: Double? = null) {")
lines.append("        viewModelScope.launch {")
lines.append("            surveyRepository.createTree(projectId, species, dbhCm, heightM, crownWidthM,")
lines.append("                healthStatus, growthStatus, notes, latitude, longitude, _authState.value.guestMode)")
lines.append(f"                .onSuccess {{ if (projectId != null) surveyRepository.updateTaskStatus(projectId, TaskStatus.IN_PROGRESS, _authState.value.guestMode); showMessage(\"{CN['tree_saved']}\") }}")
lines.append(f"                .onFailure {{ showMessage(it.message ?: \"{CN['tree_failed']}\") }}")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun createQuickTree(species: String, dbhCm: Double?, heightM: Double?, crownWidthM: Double?,")
lines.append("                        healthStatus: HealthStatus, growthStatus: GrowthStatus, notes: String,")
lines.append("                        latitude: Double? = null, longitude: Double? = null) {")
lines.append("        createTree(null, species, dbhCm, heightM, crownWidthM, healthStatus, growthStatus, notes, latitude, longitude)")
lines.append("    }")
lines.append("")
lines.append("    fun deleteTree(treeId: String) {")
lines.append("        viewModelScope.launch { surveyRepository.deleteTree(treeId)")
lines.append(f"            showMessage(\"{CN['tree_deleted']}\")")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun assignTreeToProject(treeId: String, projectId: String) {")
lines.append("        viewModelScope.launch { surveyRepository.assignTreeToProject(treeId, projectId)")
lines.append(f"            showMessage(\"{CN['tree_assigned']}\")")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun batchAssignUnassignedTrees(projectId: String) {")
lines.append("        viewModelScope.launch { surveyRepository.batchAssignUnassignedTrees(projectId)")
lines.append(f"            showMessage(\"{CN['trees_batched']}\")")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun unassignTree(treeId: String) {")
lines.append("        viewModelScope.launch { surveyRepository.unassignTree(treeId)")
lines.append(f"            showMessage(\"{CN['tree_unassigned']}\")")
lines.append("        }")
lines.append("    }")

# export
lines.append("")
lines.append("    fun exportCsv(context: android.content.Context) {")
lines.append("        viewModelScope.launch {")
lines.append("            runCatching {")
lines.append("                val file = exportRepository.exportCsv(context)")
lines.append(f"                showMessage(\"{CN['csv_ok']}\" + file.name)")
lines.append(f"            }}.onFailure {{ showMessage(it.message ?: \"{CN['export_fail']}\") }}")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun exportXlsx(context: android.content.Context) {")
lines.append("        viewModelScope.launch {")
lines.append("            runCatching {")
lines.append("                val file = exportRepository.exportXlsx(context)")
lines.append(f"                showMessage(\"{CN['xlsx_ok']}\" + file.name)")
lines.append(f"            }}.onFailure {{ showMessage(it.message ?: \"{CN['export_fail']}\") }}")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun backupDatabase(context: android.content.Context) {")
lines.append("        viewModelScope.launch {")
lines.append("            runCatching {")
lines.append("                val file = exportRepository.backupDatabase(context)")
lines.append(f"                showMessage(\"{CN['db_backup']}\" + file.name)")
lines.append(f"            }}.onFailure {{ showMessage(it.message ?: \"{CN['backup_fail']}\") }}")
lines.append("        }")
lines.append("    }")

# sync
lines.append("")
lines.append("    fun syncNow() {")
lines.append(f"        if (authState.value.guestMode) {{ showMessage(\"{CN['guest_no_sync']}\"); return }}")
lines.append("        viewModelScope.launch {")
lines.append("            syncRepository.syncAll()")
lines.append("                .onSuccess { showMessage(it) }")
lines.append(f"                .onFailure {{ showMessage(it.message ?: \"{CN['sync_fail']}\") }}")
lines.append("        }")
lines.append("    }")

# offline maps
lines.append("")
lines.append("    fun addOfflineMap(name: String, region: String, filePath: String, sizeBytes: Long) {")
lines.append("        viewModelScope.launch {")
lines.append("            val result = surveyRepository.addOfflineMap(name, region, filePath, sizeBytes)")
lines.append(f"            showMessage(if (result.valid) \"{CN['offline_added']}\" else result.message)")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun deleteOfflineMap(mapId: String) {")
lines.append("        viewModelScope.launch { surveyRepository.deleteOfflineMap(mapId)")
lines.append(f"            showMessage(\"{CN['offline_removed']}\")")
lines.append("        }")
lines.append("    }")

# AI
lines.append("")
lines.append("    fun identifyTree(uri: String, latitude: Double?, longitude: Double?) {")
lines.append("        viewModelScope.launch {")
lines.append("            val result = aiRepository.identifyTree(uri, latitude, longitude)")
lines.append(f"            showMessage(\"{CN['ai_tree']}\" + result.name + \"，置信度 \" + (result.confidence * 100).toInt() + \"%。\" + result.suggestion)")
lines.append("        }")
lines.append("    }")
lines.append("")
lines.append("    fun identifyDisease(uri: String, latitude: Double?, longitude: Double?) {")
lines.append("        viewModelScope.launch {")
lines.append("            val result = aiRepository.identifyDisease(uri, latitude, longitude)")
lines.append(f"            showMessage(\"{CN['ai_disease']}\" + result.name + \"，置信度 \" + (result.confidence * 100).toInt() + \"%。\" + result.suggestion)")
lines.append("        }")
lines.append("    }")

# media
lines.append("")
lines.append("    fun addMedia(taskId: String?, treeId: String?, uri: String, type: MediaType, lat: Double?, lng: Double?, watermark: Boolean) {")
lines.append("        viewModelScope.launch { surveyRepository.addMedia(taskId, null, treeId, uri, type, lat, lng, watermark, _authState.value.guestMode) }")
lines.append("    }")

# track
lines.append("")
lines.append("    fun addTrackPoint(taskId: String, lat: Double, lng: Double, alt: Double?, acc: Float?) {")
lines.append("        viewModelScope.launch { surveyRepository.addTrackPoint(taskId, lat, lng, alt, acc) }")
lines.append("    }")

# message
lines.append("")
lines.append("    fun consumeMessage() { _message.value = null }")
lines.append("")
lines.append("    private fun showMessage(text: String) { _message.value = text }")
lines.append("}")

# factory
lines.append("")
lines.append("class SurveyViewModelFactory(private val application: ForestrySurveyApplication) : ViewModelProvider.Factory {")
lines.append("    @Suppress(\"UNCHECKED_CAST\")")
lines.append("    override fun <T : ViewModel> create(modelClass: Class<T>): T {")
lines.append("        if (modelClass.isAssignableFrom(SurveyViewModel::class.java)) return SurveyViewModel(application) as T")
lines.append("        error(\"Unknown ViewModel: \$modelClass\")")
lines.append("    }")
lines.append("}")

content = "\n".join(lines)
path = os.path.join(base, "SurveyViewModel.kt")
with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print(f"SurveyViewModel.kt written: {len(content)} chars")
