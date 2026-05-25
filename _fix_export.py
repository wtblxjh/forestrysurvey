import os

base = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\data\repository"

lines = []
lines.append("package com.example.forestrysurvey.data.repository")
lines.append("")
lines.append("import android.content.Context")
lines.append("import android.os.Environment")
lines.append("import com.example.forestrysurvey.data.local.SurveyDao")
lines.append("import com.example.forestrysurvey.util.DateFormats")
lines.append("import java.io.File")
lines.append("import java.io.OutputStreamWriter")
lines.append("import java.util.zip.ZipEntry")
lines.append("import java.util.zip.ZipOutputStream")
lines.append("")

lines.append("class ExportRepository(private val dao: SurveyDao) {")

# exportCsv
lines.append("    suspend fun exportCsv(context: Context): File {")
lines.append('        val file = outputFile(context, "forestry-survey-" + System.currentTimeMillis() + ".csv")')
lines.append("        val tasks = dao.getTasksSnapshot()")
lines.append("        val plots = dao.getPlotsSnapshot()")
lines.append("        val trees = dao.getTreesSnapshot()")
lines.append("        OutputStreamWriter(file.outputStream(), Charsets.UTF_8).use { writer ->")
lines.append('            writer.write("\uFEFF")')
CN_TYPE = "\u7c7b\u578b"
CN_TASK = "\u4efb\u52a1"
CN_PLOT = "\u6837\u5730"
CN_TREE = "\u6797\u6728"
CN_UNASSIGNED = "\u672a\u5f52\u7c7b"
lines.append(f'            writer.write("{CN_TYPE},{CN_TASK}/{CN_PLOT},\u533a\u57df/\u6811\u79cd,\u8d1f\u8d23\u4eba/\u80f8\u5f84,\u8c03\u67e5\u65f6\u95f4/\u6811\u9ad8,\u72b6\u6001/\u5065\u5eb7,\u5907\u6ce8\\n")')
lines.append("            tasks.forEach {")
lines.append("                writer.write(")
lines.append(f"                    listOf(\"{CN_TASK}\", it.name, it.area, it.manager, DateFormats.dayText(it.surveyDateMillis), it.status.label, it.syncState.label).toCsvLine()")
lines.append("                )")
lines.append("            }")
lines.append("            plots.forEach {")
lines.append("                writer.write(")
lines.append(f'                    listOf("{CN_PLOT}", it.code, it.latitude.toString() + "," + it.longitude.toString(), it.aspect, it.slope?.toString().orEmpty(), it.soilType, it.vegetationType).toCsvLine()')
lines.append("                )")
lines.append("            }")
lines.append("            trees.forEach {")
lines.append("                writer.write(")
lines.append(f'                    listOf("{CN_TREE}", it.projectId ?: "{CN_UNASSIGNED}", it.species, it.dbhCm.toString() + "cm", it.heightM.toString() + "m", it.healthStatus.label, it.notes).toCsvLine()')
lines.append("                )")
lines.append("            }")
lines.append("        }")
lines.append("        return file")
lines.append("    }")
lines.append("")

# exportXlsx  
lines.append("    suspend fun exportXlsx(context: Context): File {")
lines.append('        val file = outputFile(context, "forestry-survey-" + System.currentTimeMillis() + ".xlsx")')

CN_TASK_NAME = "\u4efb\u52a1\u540d\u79f0"
CN_AREA = "\u8c03\u67e5\u533a\u57df"
CN_MANAGER = "\u8d1f\u8d23\u4eba"
CN_DATE = "\u8c03\u67e5\u65e5\u671f"
CN_STATUS = "\u72b6\u6001"
CN_SYNC = "\u540c\u6b65\u72b6\u6001"
lines.append(f'        val taskRows = mutableListOf(listOf("{CN_TASK_NAME}", "{CN_AREA}", "{CN_MANAGER}", "{CN_DATE}", "{CN_STATUS}", "{CN_SYNC}"))')
lines.append("        dao.getTasksSnapshot().forEach {")
lines.append("            taskRows += listOf(it.name, it.area, it.manager, DateFormats.dayText(it.surveyDateMillis), it.status.label, it.syncState.label)")
lines.append("        }")

CN_PLOT_CODE = "\u6837\u5730\u7f16\u53f7"
CN_LAT = "\u7eac\u5ea6"
CN_LNG = "\u7ecf\u5ea6"
CN_ALT = "\u6d77\u62d4"
CN_SLOPE = "\u5761\u5ea6"
CN_ASPECT = "\u5761\u5411"
CN_SOIL = "\u571f\u58e4\u7c7b\u578b"
CN_VEG = "\u690d\u88ab\u7c7b\u578b"
CN_NOTE = "\u5907\u6ce8"
lines.append(f'        val plotRows = mutableListOf(listOf("{CN_PLOT_CODE}", "\u4efb\u52a1ID", "{CN_LAT}", "{CN_LNG}", "{CN_ALT}", "{CN_SLOPE}", "{CN_ASPECT}", "{CN_SOIL}", "{CN_VEG}", "{CN_NOTE}"))')
lines.append("        dao.getPlotsSnapshot().forEach {")
lines.append("            plotRows += listOf(it.code, it.taskId, it.latitude.toString(), it.longitude.toString(), it.altitude?.toString().orEmpty(), it.slope?.toString().orEmpty(), it.aspect, it.soilType, it.vegetationType, it.notes)")
lines.append("        }")

CN_PROJ_ID = "\u9879\u76eeID"
CN_SPECIES = "\u6811\u79cd"
CN_DBH = "\u80f8\u5f84cm"
CN_HEIGHT = "\u6811\u9ad8m"
CN_CROWN = "\u51a0\u5e45m"
CN_HEALTH = "\u5065\u5eb7\u72b6\u51b5"
CN_GROWTH = "\u751f\u957f\u60c5\u51b5"
lines.append(f'        val treeRows = mutableListOf(listOf("{CN_PROJ_ID}", "{CN_SPECIES}", "{CN_DBH}", "{CN_HEIGHT}", "{CN_CROWN}", "{CN_HEALTH}", "{CN_GROWTH}", "{CN_NOTE}", "{CN_LAT}", "{CN_LNG}"))')
lines.append("        dao.getTreesSnapshot().forEach {")
lines.append(f'            treeRows += listOf(it.projectId ?: "{CN_UNASSIGNED}", it.species, it.dbhCm.toString(), it.heightM.toString(), it.crownWidthM.toString(), it.healthStatus.label, it.growthStatus.label, it.notes, it.latitude?.toString().orEmpty(), it.longitude?.toString().orEmpty())')
lines.append("        }")
lines.append("")

lines.append("        ZipOutputStream(file.outputStream()).use { zip ->")
lines.append('            zip.textEntry("[Content_Types].xml", contentTypesXml())')
lines.append('            zip.textEntry("_rels/.rels", rootRelsXml())')
lines.append('            zip.textEntry("xl/workbook.xml", workbookXml())')
lines.append('            zip.textEntry("xl/_rels/workbook.xml.rels", workbookRelsXml())')
lines.append('            zip.textEntry("xl/worksheets/sheet1.xml", sheetXml(taskRows))')
lines.append('            zip.textEntry("xl/worksheets/sheet2.xml", sheetXml(plotRows))')
lines.append('            zip.textEntry("xl/worksheets/sheet3.xml", sheetXml(treeRows))')
lines.append("        }")
lines.append("        return file")
lines.append("    }")
lines.append("")

# backup
lines.append("    fun backupDatabase(context: Context): File {")
lines.append('        val dbFile = context.getDatabasePath("forestry_survey.db")')
lines.append('        val backup = outputFile(context, "forestry-survey-db-" + System.currentTimeMillis() + ".backup")')
lines.append("        dbFile.copyTo(backup, overwrite = true)")
lines.append("        return backup")
lines.append("    }")
lines.append("")

# helpers
lines.append("    private fun outputFile(context: Context, name: String): File {")
lines.append("        val dir = context.getExternalFilesDir(Environment.DIRECTORY_DOCUMENTS)")
lines.append('            ?: File(context.filesDir, "exports")')
lines.append("        if (!dir.exists()) dir.mkdirs()")
lines.append("        return File(dir, name)")
lines.append("    }")
lines.append("")

lines.append("    private fun List<String>.toCsvLine(): String =")
lines.append('        joinToString(",") { "\\"" + it.replace("\\"", "\\"\\"") + "\\"" } + "\\n"')
lines.append("")

lines.append("    private fun ZipOutputStream.textEntry(name: String, text: String) {")
lines.append("        putNextEntry(ZipEntry(name))")
lines.append("        write(text.toByteArray(Charsets.UTF_8))")
lines.append("        closeEntry()")
lines.append("    }")
lines.append("")

# XML methods
lines.append("    private fun contentTypesXml() = \"\"\"")
lines.append('        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
lines.append('        <Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">')
lines.append('          <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>')
lines.append('          <Default Extension="xml" ContentType="application/xml"/>')
lines.append('          <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>')
lines.append('          <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
lines.append('          <Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
lines.append('          <Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
lines.append("        </Types>")
lines.append('    """.trimIndent()')
lines.append("")
lines.append("    private fun rootRelsXml() = \"\"\"")
lines.append('        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
lines.append('        <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">')
lines.append('          <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>')
lines.append("        </Relationships>")
lines.append('    """.trimIndent()')
lines.append("")

CN_SHEET_TASK = "\u4efb\u52a1"
CN_SHEET_PLOT = "\u6837\u5730"
CN_SHEET_TREE = "\u6797\u6728"
lines.append("    private fun workbookXml() = \"\"\"")
lines.append('        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
lines.append('        <workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">')
lines.append("          <sheets>")
lines.append(f'            <sheet name="{CN_SHEET_TASK}" sheetId="1" r:id="rId1"/>')
lines.append(f'            <sheet name="{CN_SHEET_PLOT}" sheetId="2" r:id="rId2"/>')
lines.append(f'            <sheet name="{CN_SHEET_TREE}" sheetId="3" r:id="rId3"/>')
lines.append("          </sheets>")
lines.append("        </workbook>")
lines.append('    """.trimIndent()')
lines.append("")

lines.append("    private fun workbookRelsXml() = \"\"\"")
lines.append('        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
lines.append('        <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">')
lines.append('          <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>')
lines.append('          <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>')
lines.append('          <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/>')
lines.append("        </Relationships>")
lines.append('    """.trimIndent()')
lines.append("")

lines.append("    private fun sheetXml(rows: List<List<String>>): String {")
lines.append("        val body = rows.mapIndexed { rowIndex, cells ->")
lines.append("            val rowNumber = rowIndex + 1")
lines.append("            val cellXml = cells.mapIndexed { columnIndex, value ->")
lines.append('                val ref = columnName(columnIndex) + "$rowNumber"')
lines.append('                """<c r="$ref" t="inlineStr"><is><t>""" + xml(value) + """</t></is></c>"""')
lines.append('            }.joinToString("")')
lines.append('            """<row r="$rowNumber">$cellXml</row>"""')
lines.append('        }.joinToString("")')
lines.append("        return \"\"\"")
lines.append('            <?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
lines.append('            <worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">')
lines.append("              <sheetData>\$body</sheetData>")
lines.append("            </worksheet>")
lines.append('        """.trimIndent()')
lines.append("    }")
lines.append("")

lines.append("    private fun columnName(index: Int): String {")
lines.append("        var value = index")
lines.append("        val builder = StringBuilder()")
lines.append("        do {")
lines.append("            val rem = value % 26")
lines.append("            builder.insert(0, ('A'.code + rem).toChar())")
lines.append("            value = value / 26 - 1")
lines.append("        } while (value >= 0)")
lines.append("        return builder.toString()")
lines.append("    }")
lines.append("")

lines.append("    private fun xml(value: String): String = value")
lines.append('        .replace("&", "&amp;")')
lines.append('        .replace("<", "&lt;")')
lines.append('        .replace(">", "&gt;")')
lines.append('        .replace("\\"", "&quot;")')
lines.append('        .replace("\'", "&apos;")')
lines.append("}")

content = "\n".join(lines)
path = os.path.join(base, "ExportRepository.kt")
with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print(f"ExportRepository.kt: {len(content)} chars")
