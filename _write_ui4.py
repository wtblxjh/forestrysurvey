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
    "record_tree": "+ \u8bb0\u5f55\u6811\u6728",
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
    "sync_success": "\u540c\u6b65\u6210\u529f",
    "sync_failed": "\u540c\u6b65\u5931\u8d25",
    "today_records": "\u4eca\u65e5\u8bb0\u5f55",
    "project_stat": "\u9879\u76ee\u7edf\u8ba1",
    "area_label": "\u533a\u57df",
    "manager_label": "\u8d1f\u8d23\u4eba",
    "date_label": "\u65e5\u671f",
    "status_label": "\u72b6\u6001",
    "back": "\u8fd4\u56de",
    "locating": "\u5b9a\u4f4d\u4e2d...",
    "loc_ok": "\u5b9a\u4f4d\u6210\u529f",
    "loc_no_permission": "\u65e0\u5b9a\u4f4d\u6743\u9650",
}

lines = []

# ── Tree Form Dialog ──
lines.append("// ── Tree Recording Form ──")
lines.append("@Composable")
lines.append("private fun TreeFormDialog(")
lines.append("    projectId: String?,")
lines.append("    onDismiss: () -> Unit,")
lines.append("    onSave: (String?, String, Double?, Double?, Double?, HealthStatus, GrowthStatus, String, Double?, Double?) -> Unit")
lines.append(") {")
lines.append("    var species by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    var dbh by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    var height by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    var crown by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    var health by rememberSaveable { mutableStateOf(HealthStatus.GOOD) }")
lines.append("    var growth by rememberSaveable { mutableStateOf(GrowthStatus.GROWING) }")
lines.append("    var notes by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    var latitude by rememberSaveable { mutableStateOf<Double?>(null) }")
lines.append("    var longitude by rememberSaveable { mutableStateOf<Double?>(null) }")
lines.append("    var locText by rememberSaveable { mutableStateOf(\"\") }")
lines.append("    val context = LocalContext.current")
lines.append("    val scope = rememberCoroutineScope()")
lines.append("    var photoUri by remember { mutableStateOf<Uri?>(null) }")
lines.append("")
lines.append("    // Camera launcher")
lines.append("    val cameraLauncher = rememberLauncherForActivityResult(ActivityResultContracts.TakePicture()) { success ->")
lines.append("        if (!success) photoUri = null")
lines.append("    }")
lines.append("")
lines.append("    AlertDialog(")
lines.append("        onDismissRequest = onDismiss,")
lines.append(f"        title = {{ Text(if (projectId != null) \"{CN['record_tree']}\" else \"{CN['quick_record']}\", fontWeight = FontWeight.Bold) }},")
lines.append("        text = {")
lines.append("            Column(Modifier.verticalScroll(rememberScrollState()).heightIn(max = 500.dp), verticalArrangement = Arrangement.spacedBy(10.dp)) {")
lines.append(f"                OutlinedTextField(species, {{ species = it }}, label = {{ Text(\"{CN['species']}\") }}, singleLine = true, Modifier.fillMaxWidth())")
lines.append(f"                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {{")
lines.append(f"                    OutlinedTextField(dbh, {{ dbh = it }}, label = {{ Text(\"{CN['dbh']}\") }}, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))")
lines.append(f"                    OutlinedTextField(height, {{ height = it }}, label = {{ Text(\"{CN['height']}\") }}, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))")
lines.append(f"                    OutlinedTextField(crown, {{ crown = it }}, label = {{ Text(\"{CN['crown']}\") }}, singleLine = true, keyboardOptions = KeyboardOptions(KeyboardType.Decimal), Modifier.weight(1f))")
lines.append(f"                }}")
lines.append("                // Health & Growth pills")
lines.append(f"                Text(\"{CN['health']}\", style = MaterialTheme.typography.labelMedium, color = TitleInk)")
lines.append("                FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {")
lines.append("                    HealthStatus.entries.forEach { s ->")
lines.append("                        val selected = health == s")
lines.append("                        Surface(onClick = { health = s }, shape = RoundedCornerShape(20.dp), color = if (selected) ForestGreen else MintLight, modifier = Modifier.clickable { health = s }) {")
lines.append("                            Text(s.label, Modifier.padding(horizontal = 14.dp, vertical = 6.dp), color = if (selected) Color.White else ForestGreen, fontSize = 13.sp)")
lines.append("                        }")
lines.append("                    }")
lines.append("                }")
lines.append(f"                Text(\"{CN['growth']}\", style = MaterialTheme.typography.labelMedium, color = TitleInk)")
lines.append("                FlowRow(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {")
lines.append("                    GrowthStatus.entries.forEach { s ->")
lines.append("                        val selected = growth == s")
lines.append("                        Surface(onClick = { growth = s }, shape = RoundedCornerShape(20.dp), color = if (selected) WarmOrange else MintLight, modifier = Modifier.clickable { growth = s }) {")
lines.append("                            Text(s.label, Modifier.padding(horizontal = 14.dp, vertical = 6.dp), color = if (selected) Color.White else ForestGreen, fontSize = 13.sp)")
lines.append("                        }")
lines.append("                    }")
lines.append("                }")
lines.append("                // GPS")
lines.append(f"                OutlinedTextField(locText, {{ }}, readOnly = true, label = {{ Text(\"{CN['gps']}\") }},")
lines.append("                    trailingIcon = {")
lines.append("                        IconButton(onClick = {")
lines.append("                            scope.launch {")
lines.append("                                val loc = LocationTools.lastKnownLocation(context)")
lines.append("                                if (loc != null) { latitude = loc.latitude; longitude = loc.longitude")
lines.append(f"                                    locText = \"\u0024{{loc.latitude.format6()}}, \u0024{{loc.longitude.format6()}}\"")
lines.append(f"                                }} else {{ locText = \"{CN['loc_no_permission']}\" }}")
lines.append("                            }")
lines.append(f"                        }}) {{ Icon(Icons.Outlined.MyLocation, \"{CN['gps']}\", tint = ForestGreen) }}")
lines.append("                    },")
lines.append(f"                    Modifier.fillMaxWidth())")
lines.append("                // Photo")
lines.append("                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp), verticalAlignment = Alignment.CenterVertically) {")
lines.append(f"                    IconButton(onClick = {{")
lines.append(f"                        val uri = MediaTools.createImageUri(context)")
lines.append(f"                        photoUri = uri")
lines.append(f"                        cameraLauncher.launch(uri)")
lines.append(f"                    }}) {{ Icon(Icons.Outlined.CameraAlt, \"{CN['photo']}\", tint = ForestGreen, Modifier.size(28.dp)) }}")
lines.append(f"                    Text(if (photoUri != null) \"\u5df2\u62cd\u7167\" else \"{CN['photo']}\", color = BodyInk, style = MaterialTheme.typography.bodySmall)")
lines.append("                }")
lines.append("                // Notes")
lines.append(f"                OutlinedTextField(notes, {{ notes = it }}, label = {{ Text(\"{CN['notes']}\") }}, maxLines = 2, Modifier.fillMaxWidth())")
lines.append(f"            }}")
lines.append("        },")
lines.append("        confirmButton = {")
lines.append(f"            val enabled = species.isNotBlank()")
lines.append(f"            Button(onClick = {{ if (enabled) onSave(projectId, species, dbh.toDoubleOrNull(), height.toDoubleOrNull(), crown.toDoubleOrNull(), health, growth, notes, latitude, longitude) }},")
lines.append(f"                enabled = enabled, colors = ButtonDefaults.buttonColors(containerColor = ForestGreen)) {{ Text(\"{CN['save']}\") }}")
lines.append("        },")
lines.append(f"        dismissButton = {{ TextButton(onClick = onDismiss) {{ Text(\"{CN['cancel']}\") }} }}")
lines.append("    )")
lines.append("}")
lines.append("")

# ── Messages Page ──
lines.append("// ── Messages (Tab 2: \u6d88\u606f) ──")
lines.append("@Composable")
lines.append("private fun MessagesPage(syncLogs: List<com.example.forestrysurvey.data.local.SyncLogEntity>) {")
lines.append("    if (syncLogs.isEmpty()) {")
lines.append(f"        EmptyStateForest(Modifier.fillMaxSize().background(OatBackground), \"{CN['no_sync_logs']}\")")
lines.append("    } else {")
lines.append(f"        LazyColumn(Modifier.fillMaxSize().background(OatBackground), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(10.dp)) {{")
lines.append(f"            item {{ Spacer(Modifier.height(8.dp)) }}")
lines.append(f"            item {{ Text(\"{CN['sync_logs']}\", style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = TitleInk) }}")
lines.append("            items(syncLogs, key = { it.id }) { log ->")
lines.append("                Card(Modifier.fillMaxWidth(), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(12.dp), elevation = CardDefaults.cardElevation(defaultElevation = 1.dp)) {")
lines.append("                    Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {")
lines.append(f"                        Surface(shape = CircleShape, color = if (log.success) MintLight else Color(0xFFFFF3E0), modifier = Modifier.size(42.dp)) {{")
lines.append("                            Icon(if (log.success) Icons.Outlined.CloudDone else Icons.Outlined.CloudUpload, null, tint = if (log.success) ForestGreen else WarmOrange, Modifier.padding(10.dp))")
lines.append("                        }")
lines.append("                        Spacer(Modifier.width(12.dp))")
lines.append("                        Column(Modifier.weight(1f)) {")
lines.append(f"                            Text(if (log.success) \"{CN['sync_success']}\" else \"{CN['sync_failed']}\", style = MaterialTheme.typography.bodyLarge, fontWeight = FontWeight.SemiBold)")
lines.append("                            Text(log.message, color = BodyInk, style = MaterialTheme.typography.bodySmall, maxLines = 2, overflow = TextOverflow.Ellipsis)")
lines.append("                        }")
lines.append("                        Text(DateFormats.dateTimeText(log.createdAt), color = HintInk, style = MaterialTheme.typography.labelSmall)")
lines.append("                    }")
lines.append("                }")
lines.append("            }")
lines.append(f"            item {{ Spacer(Modifier.height(20.dp)) }}")
lines.append("        }")
lines.append("    }")
lines.append("}")
lines.append("")

# ── Profile Page ──
lines.append("// ── Profile (Tab 3: \u6211) ──")
lines.append("@Composable")
lines.append("private fun ProfilePage(viewModel: SurveyViewModel, context: android.content.Context) {")
lines.append("    val authState by viewModel.authState.collectAsState()")
lines.append("    val projects by viewModel.projects.collectAsState()")
lines.append("    val allTrees by viewModel.allTrees.collectAsState()")
lines.append("    Column(Modifier.fillMaxSize().background(OatBackground).verticalScroll(rememberScrollState())) {")
lines.append("        Spacer(Modifier.height(24.dp))")
lines.append("        // User avatar + info")
lines.append(f"        Surface(Modifier.padding(horizontal = PagePadding).fillMaxWidth(), shape = RoundedCornerShape(OxygenRadius), color = ForestGreen) {{")
lines.append(f"            Column(Modifier.padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {{")
lines.append(f"                Surface(Modifier.size(64.dp), shape = CircleShape, color = Color.White.copy(alpha = 0.3f)) {{ Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {{ Icon(Icons.Outlined.Park, null, Modifier.size(32.dp), tint = Color.White) }} }}")
lines.append(f"                Spacer(Modifier.height(12.dp))")
lines.append(f"                Text(authState.phone, color = Color.White, style = MaterialTheme.typography.titleLarge, fontWeight = FontWeight.Bold)")
lines.append(f"                Spacer(Modifier.height(4.dp))")
lines.append(f"                Text(if (authState.guestMode) \"\u6e38\u5ba2\u6a21\u5f0f\" else \"\u5df2\u767b\u5f55\", color = Color.White.copy(alpha = 0.7f), style = MaterialTheme.typography.bodySmall)")
lines.append(f"                Spacer(Modifier.height(16.dp))")
lines.append(f"                Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceEvenly) {{")
lines.append(f"                    Column(horizontalAlignment = Alignment.CenterHorizontally) {{ Text(projects.size.toString(), color = Color.White, fontWeight = FontWeight.Bold, fontSize = 20.sp); Text(\"\u9879\u76ee\", color = Color.White.copy(alpha = 0.7f), fontSize = 12.sp) }}")
lines.append(f"                    Column(horizontalAlignment = Alignment.CenterHorizontally) {{ Text(allTrees.size.toString(), color = Color.White, fontWeight = FontWeight.Bold, fontSize = 20.sp); Text(\"\u6811\u6728\", color = Color.White.copy(alpha = 0.7f), fontSize = 12.sp) }}")
lines.append(f"                }}")
lines.append(f"            }}")
lines.append(f"        }}")
lines.append("        Spacer(Modifier.height(20.dp))")
lines.append("        // Settings rows")
lines.append(f"        Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(OxygenRadius), elevation = CardDefaults.cardElevation(defaultElevation = CardElevation)) {{")
lines.append(f"            Column {{")
lines.append(f"                SettingsRow(Icons.Outlined.Description, \"{CN['export_csv']}\", \"\u5bfc\u51fa\u6811\u6728\u6570\u636e\u4e3aCSV\u6587\u4ef6\") {{ viewModel.exportCsv(context) }}")
lines.append(f"                ProfileDivider()")
lines.append(f"                SettingsRow(Icons.Outlined.Upload, \"{CN['export_xlsx']}\", \"\u5bfc\u51fa\u6811\u6728\u6570\u636e\u4e3aExcel\u6587\u4ef6\") {{ viewModel.exportXlsx(context) }}")
lines.append(f"                ProfileDivider()")
lines.append(f"                SettingsRow(Icons.Outlined.CloudUpload, \"{CN['sync_now']}\", \"\u540c\u6b65\u6570\u636e\u5230\u670d\u52a1\u5668\") {{ viewModel.syncNow() }}")
lines.append(f"                ProfileDivider()")
lines.append(f"                SettingsRow(Icons.Outlined.Map, \"{CN['offline_maps']}\", \"\u7ba1\u7406\u79bb\u7ebf\u5730\u56fe\u5305\")")
lines.append(f"                ProfileDivider()")
lines.append(f"                SettingsRow(Icons.Outlined.Download, \"{CN['backup_db']}\", \"\u5907\u4efd\u6570\u636e\u5e93\u6587\u4ef6\") {{ viewModel.backupDatabase(context) }}")
lines.append(f"                ProfileDivider()")
lines.append(f"                SettingsRow(Icons.AutoMirrored.Outlined.Logout, \"{CN['logout']}\", \"\u9000\u51fa\u5f53\u524d\u8d26\u53f7\") {{ viewModel.logout() }}")
lines.append(f"            }}")
lines.append(f"        }}")
lines.append("        Spacer(Modifier.height(40.dp))")
lines.append("    }")
lines.append("}")
lines.append("")

content = "\n".join(lines)
base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"
path = os.path.join(base, "ForestrySurveyApp.kt")
with open(path, "a", encoding="utf-8") as f:
    f.write("\n" + content)
print(f"Part 4 appended: {len(content)} chars")
