import os

base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey"

# ──────────────────────────────────────────────
# 1. SurveyDao.kt
# ──────────────────────────────────────────────
dao = """package com.example.forestrysurvey.data.local

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import com.example.forestrysurvey.domain.SyncState
import com.example.forestrysurvey.domain.TaskStatus
import kotlinx.coroutines.flow.Flow

@Dao
interface SurveyDao {
    @Query("SELECT * FROM tasks ORDER BY updatedAt DESC")
    fun observeTasks(): Flow<List<TaskEntity>>

    @Query("SELECT * FROM plots WHERE taskId = :taskId ORDER BY updatedAt DESC")
    fun observePlots(taskId: String): Flow<List<PlotEntity>>

    @Query("SELECT * FROM tree_records WHERE projectId = :projectId ORDER BY updatedAt DESC")
    fun observeTreesByProject(projectId: String): Flow<List<TreeEntity>>

    @Query("SELECT * FROM tree_records WHERE projectId IS NULL ORDER BY updatedAt DESC")
    fun observeUnassignedTrees(): Flow<List<TreeEntity>>

    @Query("SELECT * FROM tree_records ORDER BY updatedAt DESC")
    fun observeAllTrees(): Flow<List<TreeEntity>>

    @Query("SELECT * FROM plots ORDER BY updatedAt DESC")
    fun observeAllPlots(): Flow<List<PlotEntity>>

    @Query("SELECT * FROM track_points WHERE taskId = :taskId ORDER BY recordedAt ASC")
    fun observeTrack(taskId: String): Flow<List<TrackPointEntity>>

    @Query("SELECT * FROM offline_map_packages ORDER BY downloadedAt DESC")
    fun observeOfflineMaps(): Flow<List<OfflineMapPackageEntity>>

    @Query("SELECT * FROM sync_logs ORDER BY createdAt DESC LIMIT 30")
    fun observeSyncLogs(): Flow<List<SyncLogEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertTask(task: TaskEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertPlot(plot: PlotEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertTree(tree: TreeEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertMedia(media: MediaEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertTrackPoint(point: TrackPointEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun upsertOfflineMap(map: OfflineMapPackageEntity)

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun addSyncLog(log: SyncLogEntity)

    @Delete
    suspend fun deleteTask(task: TaskEntity)

    @Query("DELETE FROM tasks WHERE id = :taskId")
    suspend fun deleteTaskById(taskId: String)

    @Query("DELETE FROM plots WHERE id = :plotId")
    suspend fun deletePlotById(plotId: String)

    @Query("DELETE FROM tree_records WHERE id = :treeId")
    suspend fun deleteTreeById(treeId: String)

    @Query("UPDATE tree_records SET projectId = :projectId WHERE id = :treeId")
    suspend fun assignTreeToProject(treeId: String, projectId: String)

    @Query("UPDATE tree_records SET projectId = NULL WHERE id = :treeId")
    suspend fun unassignTree(treeId: String)

    @Query("UPDATE tree_records SET projectId = :projectId WHERE projectId IS NULL")
    suspend fun batchAssignUnassignedTrees(projectId: String)

    @Query("DELETE FROM offline_map_packages WHERE id = :mapId")
    suspend fun deleteOfflineMapById(mapId: String)

    @Query("UPDATE tasks SET status = :status, syncState = :syncState, updatedAt = :updatedAt WHERE id = :taskId")
    suspend fun updateTaskStatus(taskId: String, status: TaskStatus, syncState: SyncState, updatedAt: Long)

    @Query("SELECT * FROM tasks ORDER BY updatedAt DESC")
    suspend fun getTasksSnapshot(): List<TaskEntity>

    @Query("SELECT * FROM plots ORDER BY updatedAt DESC")
    suspend fun getPlotsSnapshot(): List<PlotEntity>

    @Query("SELECT * FROM tree_records ORDER BY updatedAt DESC")
    suspend fun getTreesSnapshot(): List<TreeEntity>

    @Query("SELECT * FROM tree_records WHERE projectId = :projectId ORDER BY updatedAt DESC")
    suspend fun getTreesByProjectSnapshot(projectId: String): List<TreeEntity>

    @Query("SELECT COUNT(*) FROM tree_records WHERE projectId = :projectId")
    suspend fun getTreeCountByProject(projectId: String): Int

    @Query("SELECT COUNT(*) FROM tree_records WHERE projectId IS NULL")
    suspend fun getUnassignedTreeCount(): Int

    @Query("SELECT COUNT(*) FROM tree_records")
    suspend fun getTotalTreeCount(): Int

    @Query("SELECT COUNT(*) FROM tasks")
    suspend fun getTaskCount(): Int

    @Query("SELECT * FROM media_records ORDER BY capturedAt DESC")
    suspend fun getMediaSnapshot(): List<MediaEntity>

    @Query("SELECT * FROM track_points ORDER BY recordedAt ASC")
    suspend fun getTrackSnapshot(): List<TrackPointEntity>

    @Query("UPDATE tasks SET syncState = 'SYNCED' WHERE syncState IN ('PENDING', 'FAILED')")
    suspend fun markTasksSynced()

    @Query("UPDATE plots SET syncState = 'SYNCED' WHERE syncState IN ('PENDING', 'FAILED')")
    suspend fun markPlotsSynced()

    @Query("UPDATE tree_records SET syncState = 'SYNCED' WHERE syncState IN ('PENDING', 'FAILED')")
    suspend fun markTreesSynced()

    @Query("UPDATE media_records SET syncState = 'SYNCED' WHERE syncState IN ('PENDING', 'FAILED')")
    suspend fun markMediaSynced()
}
"""

with open(os.path.join(base, "data", "local", "SurveyDao.kt"), "w", encoding="utf-8") as f:
    f.write(dao)
print("1/6 SurveyDao.kt done")
