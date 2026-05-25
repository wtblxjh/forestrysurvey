package com.example.forestrysurvey.data.local

import androidx.room.Entity
import androidx.room.ForeignKey
import androidx.room.Index
import androidx.room.PrimaryKey
import com.example.forestrysurvey.domain.HealthStatus
import com.example.forestrysurvey.domain.GrowthStatus
import com.example.forestrysurvey.domain.MediaType
import com.example.forestrysurvey.domain.SyncState
import com.example.forestrysurvey.domain.TaskStatus
import java.util.UUID

@Entity(tableName = "tasks")
data class TaskEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val name: String,
    val area: String,
    val manager: String,
    val surveyDateMillis: Long,
    val status: TaskStatus = TaskStatus.NOT_STARTED,
    val createdAt: Long = System.currentTimeMillis(),
    val updatedAt: Long = System.currentTimeMillis(),
    val syncState: SyncState = SyncState.PENDING
)

@Entity(
    tableName = "plots",
    foreignKeys = [
        ForeignKey(
            entity = TaskEntity::class,
            parentColumns = ["id"],
            childColumns = ["taskId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index("taskId"), Index(value = ["taskId", "code"], unique = true)]
)
data class PlotEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val taskId: String,
    val code: String,
    val latitude: Double,
    val longitude: Double,
    val altitude: Double?,
    val slope: Double?,
    val aspect: String,
    val soilType: String,
    val vegetationType: String,
    val notes: String = "",
    val updatedAt: Long = System.currentTimeMillis(),
    val syncState: SyncState = SyncState.PENDING
)

@Entity(
    tableName = "tree_records",
    foreignKeys = [
        ForeignKey(
            entity = TaskEntity::class,
            parentColumns = ["id"],
            childColumns = ["projectId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index("projectId")]
)
data class TreeEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val projectId: String? = null,
    val species: String,
    val dbhCm: Double,
    val heightM: Double,
    val crownWidthM: Double,
    val healthStatus: HealthStatus,
    val growthStatus: GrowthStatus,
    val notes: String = "",
    val latitude: Double? = null,
    val longitude: Double? = null,
    val updatedAt: Long = System.currentTimeMillis(),
    val syncState: SyncState = SyncState.PENDING
)

@Entity(
    tableName = "media_records",
    indices = [Index("taskId"), Index("plotId"), Index("treeId")]
)
data class MediaEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val taskId: String?,
    val plotId: String?,
    val treeId: String?,
    val uri: String,
    val type: MediaType,
    val latitude: Double?,
    val longitude: Double?,
    val capturedAt: Long = System.currentTimeMillis(),
    val hasGpsWatermark: Boolean = false,
    val syncState: SyncState = SyncState.PENDING
)

@Entity(
    tableName = "track_points",
    foreignKeys = [
        ForeignKey(
            entity = TaskEntity::class,
            parentColumns = ["id"],
            childColumns = ["taskId"],
            onDelete = ForeignKey.CASCADE
        )
    ],
    indices = [Index("taskId")]
)
data class TrackPointEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val taskId: String,
    val latitude: Double,
    val longitude: Double,
    val altitude: Double?,
    val accuracy: Float?,
    val recordedAt: Long = System.currentTimeMillis()
)

@Entity(tableName = "offline_map_packages")
data class OfflineMapPackageEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val name: String,
    val region: String,
    val filePath: String,
    val sizeBytes: Long,
    val downloadedAt: Long = System.currentTimeMillis(),
    val enabled: Boolean = true
)

@Entity(tableName = "sync_logs")
data class SyncLogEntity(
    @PrimaryKey val id: String = UUID.randomUUID().toString(),
    val message: String,
    val success: Boolean,
    val createdAt: Long = System.currentTimeMillis()
)
