with open(r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt", "r", encoding="utf-8") as f:
    content = f.read()

# Fix 1: Replace literal \n with actual newlines in state vars
content = content.replace(
    'val allTrees by viewModel.allTrees.collectAsState()\\n    val tasks by viewModel.tasks.collectAsState()',
    'val allTrees by viewModel.allTrees.collectAsState()\n    val tasks by viewModel.tasks.collectAsState()'
)
content = content.replace(
    'val treesByTask by viewModel.treesByTask.collectAsState()\\n    val trees by viewModel.trees.collectAsState()',
    'val treesByTask by viewModel.treesByTask.collectAsState()\n    val trees by viewModel.trees.collectAsState()'
)

# Fix 2: Check line 739 bracket issue - look for unmatched braces
lines = content.split('\n')
# The issue at line 739 may be from an extra/missing brace in RecordsPage body
# Let me count braces around line 730-750
for i in range(728, min(750, len(lines))):
    print(f"  {i+1}: {lines[i][:80]}")

with open(r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt", "w", encoding="utf-8") as f:
    f.write(content)

print("\nFixes applied")
