import os

repo = """package com.example.forestrysurvey.data.repository

import com.example.forestrysurvey.data.local.MediaEntity
import com.example.forestrysurvey.data.local.OfflineMapPackageEntity
import com.example.forestrysurvey.data.local.PlotEntity
import com.example.forestrysurvey.data.local.SurveyDao
import com.example.forestrysurvey.data.local.TaskEntity
import com.example.forestrysurvey.data.local.TrackPointEntity
import com.example.forestrysurvey.data.local.TreeEntity
import com.example.forestrysurvey.domain.HealthStatus
import com.example.forestrysurvey.domain.GrowthStatus
import com.example.forestrysurvey.domain.MediaType
import com.example.forestrysurvey.domain.SyncState
import com.example.forestrysurvey.domain.SurveyValidator
import com.example.forestrysurvey.domain.TaskStatus
import com.example.forestrysurvey.domain.ValidationResult
import kotlinx.coroutines.flow.Flow

class SurveyRepository(private val dao: SurveyDao) {

    // ── Tasks (projects) ──
    fun observeTasks() = dao.observeTasks()

    suspend fun createProject(
        name: String,
        area: String,
        manager: String,
        surveyDateMillis: Long,
        guestMode: Boolean
    ): Result<String> {
        val validation = SurveyValidator.task(name, area, manager)
        if (!validation.valid) return Result.failure(IllegalArgumentException(validation.message))
        val task = TaskEntity(
            name = name.trim(),
            area = area.trim(),
            manager = manager.trim(),
            surveyDateMillis = surveyDateMillis,
            syncState = if (guestMode) SyncState.LOCAL_ONLY else SyncState.PENDING
        )
        dao.upsertTask(task)
        return Result.success(task.id)
    }

    suspend fun updateTaskStatus(taskId: String, status: TaskStatus, guestMode: Boolean = false) {
        val syncState = if (guestMode) SyncState.LOCAL_ONLY else SyncState.PENDING
        dao.updateTaskStatus(taskId, status, syncState, System.currentTimeMillis())
    }

    suspend fun deleteProject(taskId: String) = dao.deleteTaskById(taskId)

    // ── Plots (kept for backward compat, not used in new UI) ──
    fun observePlots(taskId: String) = dao.observePlots(taskId)
    fun observeAllPlots() = dao.observeAllPlots()

    // ── Trees ──
    fun observeAllTrees(): Flow<List<TreeEntity>> = dao.observeAllTrees()
    fun observeTreesByProject(projectId: String): Flow<List<TreeEntity>> = dao.observeTreesByProject(projectId)
    fun observeUnassignedTrees(): Flow<List<TreeEntity>> = dao.observeUnassignedTrees()

    suspend fun createTree(
        projectId: String?,
        species: String,
        dbhCm: Double?,
        heightM: Double?,
        crownWidthM: Double?,
        healthStatus: HealthStatus,
        growthStatus: GrowthStatus,
        notes: String,
        latitude: Double? = null,
        longitude: Double? = null,
        guestMode: Boolean = false
    ): Result<String> {
        val validation = SurveyValidator.tree(species, dbhCm, heightM, crownWidthM)
        if (!validation.valid) return Result.failure(IllegalArgumentException(validation.message))
        val tree = TreeEntity(
            projectId = projectId,
            species = species.trim(),
            dbhCm = dbhCm ?: 0.0,
            heightM = heightM ?: 0.0,
            crownWidthM = crownWidthM ?: 0.0,
            healthStatus = healthStatus,
            growthStatus = growthStatus,
            notes = notes.trim(),
            latitude = latitude,
            longitude = longitude,
            syncState = if (guestMode) SyncState.LOCAL_ONLY else SyncState.PENDING
        )
        dao.upsertTree(tree)
        return Result.success(tree.id)
    }

    suspend fun deleteTree(treeId: String) = dao.deleteTreeById(treeId)

    suspend fun assignTreeToProject(treeId: String, projectId: String) =
        dao.assignTreeToProject(treeId, projectId)

    suspend fun unassignTree(treeId: String) = dao.unassignTree(treeId)

    suspend fun batchAssignUnassignedTrees(projectId: String) =
        dao.batchAssignUnassignedTrees(projectId)

    // ── Media ──
    suspend fun addMedia(
        taskId: String?,
        plotId: String?,
        treeId: String?,
        uri: String,
        type: MediaType,
        latitude: Double?,
        longitude: Double?,
        hasGpsWatermark: Boolean,
        guestMode: Boolean
    ) {
        dao.upsertMedia(
            MediaEntity(
                taskId = taskId,
                plotId = plotId,
                treeId = treeId,
                uri = uri,
                type = type,
                latitude = latitude,
                longitude = longitude,
                hasGpsWatermark = hasGpsWatermark,
                syncState = if (guestMode) SyncState.LOCAL_ONLY else SyncState.PENDING
            )
        )
    }

    // ── Track ──
    fun observeTrack(taskId: String) = dao.observeTrack(taskId)

    suspend fun addTrackPoint(
        taskId: String,
        latitude: Double,
        longitude: Double,
        altitude: Double?,
        accuracy: Float?
    ) {
        dao.upsertTrackPoint(
            TrackPointEntity(
                taskId = taskId,
                latitude = latitude,
                longitude = longitude,
                altitude = altitude,
                accuracy = accuracy
            )
        )
    }

    // ── Offline Maps ──
    fun observeOfflineMaps() = dao.observeOfflineMaps()

    suspend fun addOfflineMap(name: String, region: String, filePath: String, sizeBytes: Long): ValidationResult {
        return when {
            name.isBlank() -> ValidationResult(false, "请填写地图包名称")
            region.isBlank() -> ValidationResult(false, "请填写覆盖区域")
            filePath.isBlank() -> ValidationResult(false, "请填写本地文件路径")
            else -> {
                dao.upsertOfflineMap(
                    OfflineMapPackageEntity(
                        name = name.trim(),
                        region = region.trim(),
                        filePath = filePath.trim(),
                        sizeBytes = sizeBytes
                    )
                )
                ValidationResult(true)
            }
        }
    }

    suspend fun deleteOfflineMap(mapId: String) = dao.deleteOfflineMapById(mapId)

    // ── Sync Logs ──
    fun observeSyncLogs() = dao.observeSyncLogs()

    // ── Snapshots (for export / sync) ──
    suspend fun getTasksSnapshot() = dao.getTasksSnapshot()
    suspend fun getPlotsSnapshot() = dao.getPlotsSnapshot()
    suspend fun getTreesSnapshot() = dao.getTreesSnapshot()
    suspend fun getTreesByProjectSnapshot(projectId: String) = dao.getTreesByProjectSnapshot(projectId)
    suspend fun getTreeCountByProject(projectId: String) = dao.getTreeCountByProject(projectId)
    suspend fun getUnassignedTreeCount() = dao.getUnassignedTreeCount()
    suspend fun getTotalTreeCount() = dao.getTotalTreeCount()
    suspend fun getTaskCount() = dao.getTaskCount()
}

base = r"C:\\Users\\wtblx\\Documents\\forstapp\\app\\src\\main\\java\\com\\example\\forestrysurvey"
with open(os.path.join(base, "data", "repository", "SurveyRepository.kt"), "w", encoding="utf-8") as f:
    f.write(repo)
print("SurveyRepository.kt done")
