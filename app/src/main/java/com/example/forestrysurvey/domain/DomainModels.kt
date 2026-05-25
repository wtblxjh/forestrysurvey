package com.example.forestrysurvey.domain

enum class TaskStatus(val label: String) {
    NOT_STARTED("未开始"),
    IN_PROGRESS("进行中"),
    COMPLETED("已完成"),
    SUBMITTED("已提交")
}

enum class HealthStatus(val label: String) {
    GOOD("健康"),
    NORMAL("一般"),
    DISEASED("病虫害"),
    DEAD("枯死")
}

enum class GrowthStatus(val label: String) {
    SAPLING("幼树"),
    GROWING("生长期"),
    MATURE("成熟"),
    DECLINING("衰退")
}

enum class SyncState(val label: String) {
    LOCAL_ONLY("仅本地"),
    PENDING("待同步"),
    SYNCED("已同步"),
    FAILED("同步失败")
}

enum class MediaType(val label: String) {
    PHOTO("照片"),
    VIDEO("视频")
}

data class ValidationResult(
    val valid: Boolean,
    val message: String = ""
)

object SurveyValidator {
    fun task(name: String, area: String, manager: String): ValidationResult = when {
        name.isBlank() -> ValidationResult(false, "请填写任务名称")
        area.isBlank() -> ValidationResult(false, "请填写调查区域")
        manager.isBlank() -> ValidationResult(false, "请填写负责人")
        else -> ValidationResult(true)
    }

    fun plot(code: String, latitude: Double?, longitude: Double?, slope: Double?): ValidationResult = when {
        code.isBlank() -> ValidationResult(false, "请填写样地编号")
        latitude == null || latitude !in -90.0..90.0 -> ValidationResult(false, "纬度范围应为 -90 到 90")
        longitude == null || longitude !in -180.0..180.0 -> ValidationResult(false, "经度范围应为 -180 到 180")
        slope != null && slope !in 0.0..90.0 -> ValidationResult(false, "坡度范围应为 0 到 90 度")
        else -> ValidationResult(true)
    }

    fun tree(species: String, dbhCm: Double?, heightM: Double?, crownWidthM: Double?): ValidationResult = when {
        species.isBlank() -> ValidationResult(false, "请填写树种")
        dbhCm == null || dbhCm !in 0.0..1000.0 -> ValidationResult(false, "胸径范围应为 0 到 1000cm")
        heightM == null || heightM !in 0.0..80.0 -> ValidationResult(false, "树高范围应为 0 到 80m")
        crownWidthM == null || crownWidthM !in 0.0..30.0 -> ValidationResult(false, "冠幅范围应为 0 到 30m")
        else -> ValidationResult(true)
    }
}
