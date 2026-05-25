# 林业资源调查网页管理后台

这是与 Android App 配套的本地管理后台，包含网页界面和同步 API。

## 启动

双击项目根目录的 `启动网页管理后台.bat`，或在命令行执行：

```powershell
python web-admin/server.py --open
```

启动后浏览器会打开：

```text
http://127.0.0.1:8080/
```

## 与手机 App 同步

后台服务会监听：

- HTTP API：`http://电脑IP:8080/api/`
- 局域网自动发现：UDP `19008`

更新后的 Android App 点击“数据管理 -> 立即同步”时，会先在局域网内自动发现后台服务，成功后上传任务、样地、林木、影像和轨迹数据。

## 数据文件

后台数据保存在：

```text
web-admin/data/survey-data.json
```

## 导出

网页右上角提供：

- 导出 Excel：`/api/survey/export.xlsx`
- 导出 CSV：`/api/survey/export.csv`
