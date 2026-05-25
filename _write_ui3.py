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

# ── Project Detail Page ──
lines.append("// ── Project Detail ──")
lines.append("@OptIn(ExperimentalMaterial3Api::class)")
lines.append("@Composable")
lines.append("private fun ProjectDetailPage(")
lines.append("    projectId: String,")
lines.append("    viewModel: SurveyViewModel,")
lines.append("    onBack: () -> Unit,")
lines.append("    onRecordTree: () -> Unit")
lines.append(") {")
lines.append("    val project by viewModel.selectedProject.collectAsState()")
lines.append("    val projectTrees by viewModel.projectTrees.collectAsState()")
lines.append("    val context = LocalContext.current")
lines.append("    val markers = projectTrees.filter { it.latitude != null && it.longitude != null }.map {")
lines.append("        MapMarker(it.id, it.latitude!!, it.longitude!!, it.species, \"\u80f8\u5f84: \u0024{it.dbhCm}cm  \u6811\u9ad8: \u0024{it.heightM}m\")")
lines.append("    }")
lines.append("    val centerLat = markers.map { it.latitude }.average().let { if (it.isNaN()) 35.0 else it }")
lines.append("    val centerLng = markers.map { it.longitude }.average().let { if (it.isNaN()) 105.0 else it }")
lines.append("    var showDeleteConfirm by remember { mutableStateOf(false) }")
lines.append("")
lines.append(f"    Scaffold(")
lines.append(f"        topBar = {{")
lines.append(f"            TopAppBar(")
lines.append(f"                title = {{ Text(project?.name ?: \"{CN['project_detail']}\", fontWeight = FontWeight.Bold) }},")
lines.append(f"                navigationIcon = {{ IconButton(onClick = onBack) {{ Icon(Icons.AutoMirrored.Outlined.KeyboardArrowRight, \"{CN['back']}\", tint = ForestGreen) }} }},")
lines.append(f"                actions = {{")
lines.append(f"                    IconButton(onClick = {{ showDeleteConfirm = true }}) {{ Icon(Icons.Outlined.Delete, \"{CN['delete']}\", tint = WarmOrange) }}")
lines.append(f"                }},")
lines.append(f"                colors = TopAppBarDefaults.topAppBarColors(containerColor = OatBackground)")
lines.append(f"            )")
lines.append(f"        }}")
lines.append(f"    ) {{ padding ->")
lines.append(f"        LazyColumn(Modifier.fillMaxSize().padding(padding).background(OatBackground)) {{")
lines.append("            // Project info card")
lines.append(f"            item {{")
lines.append("                project?.let { p ->")
lines.append(f"                    Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding, vertical = 8.dp), colors = CardDefaults.cardColors(containerColor = GlassWhite), shape = RoundedCornerShape(OxygenRadius), elevation = CardDefaults.cardElevation(defaultElevation = CardElevation)) {{")
lines.append(f"                        Column(Modifier.padding(16.dp)) {{")
lines.append(f"                            Text(p.name, style = MaterialTheme.typography.headlineMedium, fontWeight = FontWeight.Bold, color = TitleInk)")
lines.append(f"                            Spacer(Modifier.height(4.dp))")
lines.append(f"                            Row(verticalAlignment = Alignment.CenterVertically) {{ Icon(Icons.Outlined.Map, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text(\"{CN['area_label']}: \u0024{{p.area}}\", color = BodyInk, style = MaterialTheme.typography.bodySmall) }}")
lines.append(f"                            Row(verticalAlignment = Alignment.CenterVertically) {{ Icon(Icons.Outlined.Person, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text(\"{CN['manager_label']}: \u0024{{p.manager}}\", color = BodyInk, style = MaterialTheme.typography.bodySmall) }}")
lines.append(f"                            Row(verticalAlignment = Alignment.CenterVertically) {{ Icon(Icons.Outlined.DateRange, null, Modifier.size(16.dp), tint = HintInk); Spacer(Modifier.width(4.dp)); Text(\"{CN['date_label']}: \u0024{{DateFormats.dayText(p.surveyDateMillis)}}\", color = BodyInk, style = MaterialTheme.typography.bodySmall) }}")
lines.append(f"                            Spacer(Modifier.height(6.dp))")
lines.append(f"                            Row {{ StatusPill(p.status.label); Spacer(Modifier.width(8.dp)); Text(\"\u6811\u6728: \u0024{{projectTrees.size}}\u68f5\", color = ForestGreen, fontWeight = FontWeight.Medium, style = MaterialTheme.typography.bodySmall) }}")
lines.append(f"                        }}")
lines.append(f"                    }}")
lines.append(f"                }}")
lines.append(f"            }}")
lines.append("            // Map")
lines.append(f"            item {{")
lines.append(f"                Card(Modifier.fillMaxWidth().padding(horizontal = PagePadding, vertical = 4.dp).height(200.dp), colors = CardDefaults.cardColors(containerColor = Color.White), shape = RoundedCornerShape(OxygenRadius)) {{")
lines.append(f"                    AMapView(Modifier.fillMaxSize(), markers = markers, initialLat = centerLat, initialLng = centerLng, zoomLevel = if (markers.size > 1) 12f else 5f)")
lines.append(f"                }}")
lines.append(f"            }}")
lines.append("            // Tree list header")
lines.append(f"            item {{")
lines.append(f"                Text(\"\u6811\u6728\u5217\u8868 (\u0024{{projectTrees.size}})\", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.padding(horizontal = PagePadding, vertical = 8.dp))")
lines.append(f"            }}")
lines.append("            if (projectTrees.isEmpty()) {")
lines.append(f"                item {{ EmptyStateForest(Modifier.fillMaxWidth().height(200.dp), \"{CN['no_trees']}\") }}")
lines.append("            } else {")
lines.append("                items(projectTrees, key = { it.id }) { tree ->")
lines.append("                    TreeCard(tree = tree, onTap = {}, onDelete = { viewModel.deleteTree(tree.id) }, compact = false)")
lines.append("                }")
lines.append("            }")
lines.append(f"            item {{ Spacer(Modifier.height(100.dp)) }}")
lines.append(f"        }}")
lines.append(f"    }}")
lines.append("    // Big FAB")
lines.append(f"    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.BottomCenter) {{")
lines.append(f"        FloatingActionButton(")
lines.append(f"            onClick = onRecordTree,")
lines.append(f"            modifier = Modifier.padding(bottom = 24.dp).size(64.dp),")
lines.append(f"            containerColor = ForestGreen,")
lines.append(f"            shape = CircleShape")
lines.append(f"        ) {{ Icon(Icons.Filled.Add, \"{CN['record_tree']}\", Modifier.size(32.dp), tint = Color.White) }}")
lines.append(f"    }}")
lines.append("    // Delete confirm")
lines.append(f"    if (showDeleteConfirm) {{")
lines.append(f"        AlertDialog(onDismissRequest = {{ showDeleteConfirm = false }}, title = {{ Text(\"{CN['confirm_delete']}\") }}, text = {{ Text(\"{CN['confirm_delete_msg']}\") }},")
lines.append(f"            confirmButton = {{ Button(onClick = {{ viewModel.deleteProject(projectId); onBack() }}, colors = ButtonDefaults.buttonColors(containerColor = WarmOrange)) {{ Text(\"{CN['delete']}\", color = Color.White) }} }},")
lines.append(f"            dismissButton = {{ TextButton(onClick = {{ showDeleteConfirm = false }}) {{ Text(\"{CN['cancel']}\") }} }}")
lines.append(f"        )")
lines.append(f"    }}")
lines.append(f"}}")
lines.append("")

content = "\n".join(lines)
base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"
path = os.path.join(base, "ForestrySurveyApp.kt")
with open(path, "a", encoding="utf-8") as f:
    f.write("\n" + content)
print(f"Part 3 appended: {len(content)} chars")
