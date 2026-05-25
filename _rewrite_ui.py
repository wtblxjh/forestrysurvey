import re

path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# === 1. Change RecordsPage to show all trees ===
# Replace the RecordsPage function content
old_records = '''private fun RecordsPage(tasks: List<TaskEntity>, selectedTask: TaskEntity?, onSelectTask: (String) -> Unit, onAddTask: () -> Unit) {'''
new_records = '''private fun RecordsPage(allTrees: List<TreeEntity>, tasks: List<TaskEntity>, onSelectTree: (TreeEntity) -> Unit, onAddTask: () -> Unit) {'''

content = content.replace(old_records, new_records)

# Replace RecordsPage body - the search and list part
# The RecordsPage body starts with Column and has search/tab logic
# We need to replace it to show trees instead

old_body_start = content.find('Column(modifier = Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {')
records_page_start = content.find('private fun RecordsPage')
records_section = content[records_page_start:]

# Extract the old body and replace with tree-focused version
# Actually, let me just rewrite the RecordsPage completely by replacing its implementation
# between the function signature and the "}" before "private fun ProjectsPage"

# Find RecordsPage end
projects_page_idx = content.find('private fun ProjectsPage')
records_func_end = content.rfind('}', records_page_start, projects_page_idx)
# Go back to find the closing brace of the function
brace_count = 0
for i in range(records_func_end, records_page_start, -1):
    if content[i] == '}':
        brace_count += 1
    elif content[i] == '{':
        brace_count -= 1
        if brace_count == 0:
            records_func_end = i
            break

# The RecordsPage function body starts after the signature
sig_end = content.find('{', records_page_start) + 1
old_body = content[sig_end:records_func_end]

new_body = '''
    var searchQuery by rememberSaveable { mutableStateOf("") }
    val filteredTrees = allTrees.filter { 
        val match = it.species.contains(searchQuery, ignoreCase = true) || searchQuery.isBlank()
        match
    }
    Column(modifier = Modifier.fillMaxSize().background(MaterialTheme.colorScheme.background)) {
        // Search bar
        Surface(modifier = Modifier.fillMaxWidth(), color = MaterialTheme.colorScheme.surface, shadowElevation = 2.dp) {
            Row(modifier = Modifier.fillMaxWidth().padding(horizontal = PagePadding, vertical = 10.dp).height(44.dp).clip(RoundedCornerShape(OxygenRadius)).background(MaterialTheme.colorScheme.surfaceVariant).padding(horizontal = 14.dp), verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Outlined.Search, contentDescription = null, tint = HintInk, modifier = Modifier.size(20.dp))
                Spacer(Modifier.width(8.dp))
                Text(if (searchQuery.isEmpty()) "搜索树种、项目名称..." else searchQuery, color = if (searchQuery.isEmpty()) HintInk else MaterialTheme.colorScheme.onSurface, style = MaterialTheme.typography.bodyMedium, modifier = Modifier.weight(1f))
                if (searchQuery.isNotEmpty()) { IconButton(onClick = { searchQuery = "" }, modifier = Modifier.size(28.dp)) { Icon(Icons.Filled.Close, contentDescription = "清除", modifier = Modifier.size(16.dp), tint = HintInk) } }
            }
        }
        if (filteredTrees.isEmpty()) {
            EmptyStateForest(modifier = Modifier.weight(1f).fillMaxWidth(), text = "暂无记录\\n先到\"项目\"创建调查项，再回来采集树木")
        } else {
            LazyColumn(contentPadding = PaddingValues(PagePadding), verticalArrangement = Arrangement.spacedBy(ItemGap), modifier = Modifier.weight(1f)) {
                item { Spacer(Modifier.height(4.dp)); Text("共 ${filteredTrees.size} 棵树木", color = BodyInk, style = MaterialTheme.typography.bodyMedium) }
                items(filteredTrees, key = { it.id }) { tree -> TreeCard(tree = tree, onViewMedia = {}) }
            }
        }
        Spacer(Modifier.height(80.dp))
    }
'''

content = content[:sig_end] + new_body + content[records_func_end:]

with open(path, "w", encoding="utf-8") as f:
    f.write(content)

print("RecordsPage rewritten as tree-first")
