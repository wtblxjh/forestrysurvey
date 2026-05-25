# 林业资源智能调查 Android App

Kotlin + Jetpack Compose + Room + Retrofit 的离线优先林业调查 App 工程，最低支持 Android 10（API 29）。

## 已实现的 MVP 功能

- 手机号验证码登录界面与游客模式入口
- 调查任务新建、搜索、区域筛选、状态流转
- 样地信息录入与逻辑校验
- 林木信息录入与胸径/树高/冠幅范围校验
- 本地 Room 数据库，支持离线新增、编辑基础数据
- GPS 定位点采集、轨迹点记录、Compose 离线地图占位面板
- 拍照/录像附件采集，照片写入经纬度水印
- CSV 与 XLSX 导出
- Retrofit 在线同步骨架与同步日志
- 本地数据库备份
- 离线地图包登记管理入口
- AI 林木/病虫害识别入口与可替换服务层

## 构建 APK

1. 安装 Android Studio 或 Android SDK Command-line Tools。
2. 确认 `local.properties` 中有正确的 `sdk.dir`。
3. 在项目根目录执行：

```powershell
.\gradlew.bat assembleDebug
```

APK 输出路径：

```text
app/build/outputs/apk/debug/app-debug.apk
```

## 地图 SDK 接入说明

当前工程把地图能力封装在采集页面的 `SurveyMapPanel` 和离线地图包数据模型中，便于无 Key 环境下直接编译。接入高德或百度时建议新增 `MapProvider` 实现：

- 高德：配置开发者 Key、引入官方 Maven 依赖、替换 `SurveyMapPanel`
- 百度：配置 AK、引入官方 SDK、替换 `SurveyMapPanel`
- 离线包：继续复用 `OfflineMapPackageEntity` 做下载/启用状态管理

## 同步服务

默认同步地址位于 `app/build.gradle.kts` 的 `SYNC_BASE_URL`。实际部署时替换为你的服务器地址，并让服务端实现 `POST /survey/sync`。

## 网页管理后台

已内置零依赖网页后台，双击项目根目录的 `启动网页管理后台.bat` 即可启动。

- 电脑访问：`http://127.0.0.1:8080/`
- 局域网访问：启动后控制台会显示 `http://电脑IP:8080/`
- 手机 App 同步：打开后台后，在 App 的“数据管理”页点击“立即同步”
- 后台数据文件：`web-admin/data/survey-data.json`
- Excel 导出：网页右上角“导出 Excel”

后台兼容 App 的 `POST /api/survey/sync` 接口，并提供局域网自动发现服务（UDP `19008`）。
