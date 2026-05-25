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
    "record_tree": "\u8bb0\u5f55\u6811\u6728",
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
}

lines = []

# ── Dashboard Page ──
lines.append("// ── Dashboard (Tab 0: \u8bb0\u5f55) ──")
lines.append("@Composable")
lines.append("private fun DashboardPage(")
lines.append("    viewModel: SurveyViewModel,")
lines.append("    projects: List<TaskEntity>,")
lines.append("    allTrees: List<TreeEntity>,")
lines.append("    unassignedTrees: List<TreeEntity>,")
lines.append("    onQuickRecord: () -> Unit,")
lines.append("    onNewProject: () -> Unit,")
lines.append("    onProjectTap: (String) -> Unit,")
lines.append("    onBatchAssign: () -> Unit")
lines.append(") {")
lines.append("    LazyColumn(Modifier.fillMaxSize().background(OatBackground), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(ItemGap)) {")
lines.append("        item { Spacer(Modifier.height(8.dp)) }")
lines.append("        // Stats cards")
lines.append("        item {")
lines.append("            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {")
lines.append(f"                StatCard(\"{CN['total_projects']}\", projects.size.toString(), ForestGreen, Modifier.weight(1f))")
lines.append(f"                StatCard(\"{CN['total_trees']}\", allTrees.size.toString(), WarmOrange, Modifier.weight(1f))")
lines.append(f"                StatCard(\"{CN['unassigned']}\", unassignedTrees.size.toString(), MistBlue, Modifier.weight(1f))")
lines.append("            }")
lines.append("        }")
lines.append("        // Quick action buttons")
lines.append("        item {")
lines.append("            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {")
lines.append(f"                Button(onClick = onQuickRecord, Modifier.weight(1f).height(50.dp), colors = ButtonDefaults.buttonColors(containerColor = ForestGreen), shape = RoundedCornerShape(14.dp)) {{")
lines.append(f"                    Icon(Icons.Filled.Add, contentDescription = null, Modifier.size(20.dp))")
lines.append(f"                    Spacer(Modifier.width(6.dp))")
lines.append(f"                    Text(\"{CN['quick_record']}\", color = Color.White, fontWeight = FontWeight.Bold)")
lines.append("                }")
lines.append(f"                Button(onClick = onNewProject, Modifier.weight(1f).height(50.dp), colors = ButtonDefaults.buttonColors(containerColor = MintLight), shape = RoundedCornerShape(14.dp)) {{")
lines.append(f"                    Text(\"{CN['new_project']}\", color = ForestGreen, fontWeight = FontWeight.Bold)")
lines.append("                }")
lines.append("            }")
lines.append("        }")
lines.append("        // Unassigned trees section")
lines.append("        if (unassignedTrees.isNotEmpty()) {")
lines.append("            item {")
lines.append(f"                Row(Modifier.fillMaxWidth().padding(top = 8.dp), verticalAlignment = Alignment.CenterVertically) {{")
lines.append(f"                    Text(\"\u672a\u5f52\u7c7b\u6811\u6728\", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.weight(1f))")
lines.append(f"                    TextButton(onClick = onBatchAssign) {{ Text(\"\u6279\u91cf\u5206\u914d\", color = ForestGreen, fontWeight = FontWeight.Medium) }}")
lines.append("                }")
lines.append("            }")
lines.append("            items(unassignedTrees.take(5), key = { it.id }) { tree ->")
lines.append("                TreeCard(tree = tree, onTap = {}, compact = true)")
lines.append("            }")
lines.append("        }")
lines.append("        // Recent trees")
lines.append("        item {")
lines.append(f"            Text(\"{CN['recent_trees']}\", style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.Bold, color = TitleInk, modifier = Modifier.padding(top = 8.dp))")
lines.append("        }")
lines.append("        if (allTrees.isEmpty()) {")
lines.append(f"            item {{ EmptyStateForest(text = \"{CN['create_project_tip']}\") }}")
lines.append("        } else {")
lines.append("            items(allTrees.take(20), key = { it.id }) { tree ->")
lines.append("                TreeCard(tree = tree, onTap = {}, compact = true)")
lines.append("            }")
lines.append("        }")
lines.append("        item { Spacer(Modifier.height(80.dp)) }")
lines.append("    }")
lines.append("}")
lines.append("")

# ── Project List Page ──
CN_PROJ = "\u9879\u76ee"
CN_DELETE = "\u5220\u9664"
CN_AREA = "\u8c03\u67e5\u533a\u57df"
CN_MGR = "\u8d1f\u8d23\u4eba"
lines.append("// ── Project List (Tab 1: \u9879\u76ee) ──")
lines.append("@Composable")
lines.append(f"private fun ProjectListPage(viewModel: SurveyViewModel, projects: List<TaskEntity>, onProjectTap: (String) -> Unit, onNewProject: () -> Unit) {{")
lines.append(f"    Box(Modifier.fillMaxSize().background(OatBackground)) {{")
lines.append(f"        if (projects.isEmpty()) {{")
lines.append(f"            EmptyStateForest(Modifier.fillMaxSize(), text = \"{CN['no_records']}\")")
lines.append(f"        }} else {{")
lines.append(f"            LazyColumn(Modifier.fillMaxSize(), contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(ItemGap)) {{")
lines.append(f"                item {{ Spacer(Modifier.height(8.dp)) }}")
lines.append(f"                items(projects, key = {{ it.id }}) {{ project ->")
lines.append(f"                    ProjectCard(")
lines.append(f"                        project = project,")
lines.append(f"                        onTap = {{ onProjectTap(project.id) }},")
lines.append(f"                        onDelete = {{ viewModel.deleteProject(project.id) }}")
lines.append(f"                    )")
lines.append(f"                }}")
lines.append(f"                item {{ Spacer(Modifier.height(80.dp)) }}")
lines.append(f"            }}")
lines.append(f"        }}")
lines.append(f"        FloatingActionButton(")
lines.append(f"            onClick = onNewProject,")
lines.append(f"            modifier = Modifier.align(Alignment.BottomEnd).padding(20.dp),")
lines.append(f"            containerColor = ForestGreen")
lines.append(f"        ) {{ Icon(Icons.Filled.Add, \"{CN['add_project']}\", tint = Color.White) }}")
lines.append(f"    }}")
lines.append(f"}}")
lines.append("")

content = "\n".join(lines)
base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui"
path = os.path.join(base, "ForestrySurveyApp.kt")
with open(path, "a", encoding="utf-8") as f:
    f.write("\n" + content)
print(f"Part 2 appended: {len(content)} chars")
