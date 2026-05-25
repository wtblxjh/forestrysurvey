package com.example.forestrysurvey.ui

import android.app.Application
import android.net.Uri
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import com.example.forestrysurvey.ForestrySurveyApplication
import com.example.forestrysurvey.domain.HealthStatus
import com.example.forestrysurvey.domain.GrowthStatus
import com.example.forestrysurvey.domain.MediaType
import com.example.forestrysurvey.domain.TaskStatus
import com.example.forestrysurvey.util.LocationTools
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

data class AuthState(
    val signedIn: Boolean = false,
    val guestMode: Boolean = false,
    val phone: String = ""
)

@OptIn(ExperimentalCoroutinesApi::class)
class SurveyViewModel(application: Application) : AndroidViewModel(application) {
    private val app = application as ForestrySurveyApplication
    private val surveyRepository = app.surveyRepository
    private val exportRepository = app.exportRepository
    private val syncRepository = app.syncRepository
    private val aiRepository = app.aiRepository

    private val _authState = MutableStateFlow(AuthState())
    val authState: StateFlow<AuthState> = _authState.asStateFlow()

    private val _selectedProjectId = MutableStateFlow<String?>(null)
    val selectedProjectId: StateFlow<String?> = _selectedProjectId.asStateFlow()

    private val _message = MutableStateFlow<String?>(null)
    val message: StateFlow<String?> = _message.asStateFlow()

    val projects = surveyRepository.observeTasks()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val selectedProject = combine(projects, selectedProjectId) { list, id ->
        list.firstOrNull { it.id == id } ?: list.firstOrNull()
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), null)

    val projectTrees = selectedProjectId.flatMapLatest { id ->
        if (id != null) surveyRepository.observeTreesByProject(id)
        else flowOf(emptyList())
    }.stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val unassignedTrees = surveyRepository.observeUnassignedTrees()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val allTrees = surveyRepository.observeAllTrees()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val offlineMaps = surveyRepository.observeOfflineMaps()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    val syncLogs = surveyRepository.observeSyncLogs()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    init {
        viewModelScope.launch {
            projects.collect { list ->
                if (_selectedProjectId.value == null && list.isNotEmpty()) {
                    _selectedProjectId.value = list.first().id
                }
            }
        }
    }

    fun login(phone: String, code: String) {
        if (phone.trim().length < 11 || code.trim().length < 4) { showMessage("请输入手机号和验证码"); return }
        _authState.value = AuthState(signedIn = true, guestMode = false, phone = phone.trim())
        showMessage("登录成功")
    }

    fun guestLogin() {
        _authState.value = AuthState(signedIn = true, guestMode = true, phone = "游客")
        showMessage("已以游客模式登录，数据仅保存在本地")
    }

    fun logout() {
        _authState.value = AuthState()
        _selectedProjectId.value = null
        showMessage("已退出登录")
    }

    fun selectProject(projectId: String?) { _selectedProjectId.value = projectId }

    fun createProject(name: String, area: String, manager: String, surveyDateMillis: Long) {
        viewModelScope.launch {
            surveyRepository.createProject(name, area, manager, surveyDateMillis, _authState.value.guestMode)
                .onSuccess { id -> _selectedProjectId.value = id; showMessage("项目已创建") }
                .onFailure { showMessage(it.message ?: "项目创建失败") }
        }
    }

    fun deleteProject(projectId: String) {
        viewModelScope.launch {
            surveyRepository.deleteProject(projectId)
            showMessage("项目已删除")
        }
    }

    fun createTree(projectId: String?, species: String, dbhCm: Double?, heightM: Double?, crownWidthM: Double?,
                   healthStatus: HealthStatus, growthStatus: GrowthStatus, notes: String,
                   latitude: Double? = null, longitude: Double? = null) {
        viewModelScope.launch {
            surveyRepository.createTree(projectId, species, dbhCm, heightM, crownWidthM,
                healthStatus, growthStatus, notes, latitude, longitude, _authState.value.guestMode)
                .onSuccess { if (projectId != null) surveyRepository.updateTaskStatus(projectId, TaskStatus.IN_PROGRESS, _authState.value.guestMode); showMessage("树木已保存") }
                .onFailure { showMessage(it.message ?: "树木保存失败") }
        }
    }

    fun createQuickTree(species: String, dbhCm: Double?, heightM: Double?, crownWidthM: Double?,
                        healthStatus: HealthStatus, growthStatus: GrowthStatus, notes: String,
                        latitude: Double? = null, longitude: Double? = null) {
        createTree(null, species, dbhCm, heightM, crownWidthM, healthStatus, growthStatus, notes, latitude, longitude)
    }

    fun deleteTree(treeId: String) {
        viewModelScope.launch { surveyRepository.deleteTree(treeId)
            showMessage("树木已删除")
        }
    }

    fun assignTreeToProject(treeId: String, projectId: String) {
        viewModelScope.launch { surveyRepository.assignTreeToProject(treeId, projectId)
            showMessage("树木已分配到项目")
        }
    }

    fun batchAssignUnassignedTrees(projectId: String) {
        viewModelScope.launch { surveyRepository.batchAssignUnassignedTrees(projectId)
            showMessage("未归类树木已批量分配")
        }
    }

    fun unassignTree(treeId: String) {
        viewModelScope.launch { surveyRepository.unassignTree(treeId)
            showMessage("树木已移出项目")
        }
    }

    fun exportCsv(context: android.content.Context) {
        viewModelScope.launch {
            runCatching {
                val file = exportRepository.exportCsv(context)
                showMessage("CSV已导出：" + file.name)
            }.onFailure { showMessage(it.message ?: "导出失败") }
        }
    }

    fun exportXlsx(context: android.content.Context) {
        viewModelScope.launch {
            runCatching {
                val file = exportRepository.exportXlsx(context)
                showMessage("Excel已导出：" + file.name)
            }.onFailure { showMessage(it.message ?: "导出失败") }
        }
    }

    fun backupDatabase(context: android.content.Context) {
        viewModelScope.launch {
            runCatching {
                val file = exportRepository.backupDatabase(context)
                showMessage("数据库备份：" + file.name)
            }.onFailure { showMessage(it.message ?: "备份失败") }
        }
    }

    fun syncNow() {
        if (authState.value.guestMode) { showMessage("游客模式不会上传数据，请登录后同步"); return }
        viewModelScope.launch {
            syncRepository.syncAll()
                .onSuccess { showMessage(it) }
                .onFailure { showMessage(it.message ?: "同步失败") }
        }
    }

    fun addOfflineMap(name: String, region: String, filePath: String, sizeBytes: Long) {
        viewModelScope.launch {
            val result = surveyRepository.addOfflineMap(name, region, filePath, sizeBytes)
            showMessage(if (result.valid) "离线地图包已登记" else result.message)
        }
    }

    fun deleteOfflineMap(mapId: String) {
        viewModelScope.launch { surveyRepository.deleteOfflineMap(mapId)
            showMessage("离线地图包已移除")
        }
    }

    fun identifyTree(uri: String, latitude: Double?, longitude: Double?) {
        viewModelScope.launch {
            val result = aiRepository.identifyTree(uri, latitude, longitude)
            showMessage("识别结果：" + result.name + "，置信度 " + (result.confidence * 100).toInt() + "%。" + result.suggestion)
        }
    }

    fun identifyDisease(uri: String, latitude: Double?, longitude: Double?) {
        viewModelScope.launch {
            val result = aiRepository.identifyDisease(uri, latitude, longitude)
            showMessage("病虫害识别：" + result.name + "，置信度 " + (result.confidence * 100).toInt() + "%。" + result.suggestion)
        }
    }

    fun addMedia(taskId: String?, treeId: String?, uri: String, type: MediaType, lat: Double?, lng: Double?, watermark: Boolean) {
        viewModelScope.launch { surveyRepository.addMedia(taskId, null, treeId, uri, type, lat, lng, watermark, _authState.value.guestMode) }
    }

    fun addTrackPoint(taskId: String, lat: Double, lng: Double, alt: Double?, acc: Float?) {
        viewModelScope.launch { surveyRepository.addTrackPoint(taskId, lat, lng, alt, acc) }
    }

    fun consumeMessage() { _message.value = null }

    private fun showMessage(text: String) { _message.value = text }
}

class SurveyViewModelFactory(private val application: ForestrySurveyApplication) : ViewModelProvider.Factory {
    @Suppress("UNCHECKED_CAST")
    override fun <T : ViewModel> create(modelClass: Class<T>): T {
        if (modelClass.isAssignableFrom(SurveyViewModel::class.java)) return SurveyViewModel(application) as T
        error("Unknown ViewModel: \$modelClass")
    }
}