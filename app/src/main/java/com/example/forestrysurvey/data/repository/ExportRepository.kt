package com.example.forestrysurvey.data.repository

import android.content.Context
import android.os.Environment
import com.example.forestrysurvey.data.local.SurveyDao
import com.example.forestrysurvey.util.DateFormats
import java.io.File
import java.io.OutputStreamWriter
import java.util.zip.ZipEntry
import java.util.zip.ZipOutputStream

class ExportRepository(private val dao: SurveyDao) {
    suspend fun exportCsv(context: Context): File {
        val file = outputFile(context, "forestry-survey-" + System.currentTimeMillis() + ".csv")
        val tasks = dao.getTasksSnapshot()
        val plots = dao.getPlotsSnapshot()
        val trees = dao.getTreesSnapshot()
        OutputStreamWriter(file.outputStream(), Charsets.UTF_8).use { writer ->
            writer.write("﻿")
            writer.write("类型,任务/样地,区域/树种,负责人/胸径,调查时间/树高,状态/健康,备注\n")
            tasks.forEach {
                writer.write(
                    listOf("任务", it.name, it.area, it.manager, DateFormats.dayText(it.surveyDateMillis), it.status.label, it.syncState.label).toCsvLine()
                )
            }
            plots.forEach {
                writer.write(
                    listOf("样地", it.code, it.latitude.toString() + "," + it.longitude.toString(), it.aspect, it.slope?.toString().orEmpty(), it.soilType, it.vegetationType).toCsvLine()
                )
            }
            trees.forEach {
                writer.write(
                    listOf("林木", it.projectId ?: "未归类", it.species, it.dbhCm.toString() + "cm", it.heightM.toString() + "m", it.healthStatus.label, it.notes).toCsvLine()
                )
            }
        }
        return file
    }

    suspend fun exportXlsx(context: Context): File {
        val file = outputFile(context, "forestry-survey-" + System.currentTimeMillis() + ".xlsx")
        val taskRows = mutableListOf(listOf("任务名称", "调查区域", "负责人", "调查日期", "状态", "同步状态"))
        dao.getTasksSnapshot().forEach {
            taskRows += listOf(it.name, it.area, it.manager, DateFormats.dayText(it.surveyDateMillis), it.status.label, it.syncState.label)
        }
        val plotRows = mutableListOf(listOf("样地编号", "任务ID", "纬度", "经度", "海拔", "坡度", "坡向", "土壤类型", "植被类型", "备注"))
        dao.getPlotsSnapshot().forEach {
            plotRows += listOf(it.code, it.taskId, it.latitude.toString(), it.longitude.toString(), it.altitude?.toString().orEmpty(), it.slope?.toString().orEmpty(), it.aspect, it.soilType, it.vegetationType, it.notes)
        }
        val treeRows = mutableListOf(listOf("项目ID", "树种", "胸径cm", "树高m", "冠幅m", "健康状况", "生长情况", "备注", "纬度", "经度"))
        dao.getTreesSnapshot().forEach {
            treeRows += listOf(it.projectId ?: "未归类", it.species, it.dbhCm.toString(), it.heightM.toString(), it.crownWidthM.toString(), it.healthStatus.label, it.growthStatus.label, it.notes, it.latitude?.toString().orEmpty(), it.longitude?.toString().orEmpty())
        }

        ZipOutputStream(file.outputStream()).use { zip ->
            zip.textEntry("[Content_Types].xml", contentTypesXml())
            zip.textEntry("_rels/.rels", rootRelsXml())
            zip.textEntry("xl/workbook.xml", workbookXml())
            zip.textEntry("xl/_rels/workbook.xml.rels", workbookRelsXml())
            zip.textEntry("xl/worksheets/sheet1.xml", sheetXml(taskRows))
            zip.textEntry("xl/worksheets/sheet2.xml", sheetXml(plotRows))
            zip.textEntry("xl/worksheets/sheet3.xml", sheetXml(treeRows))
        }
        return file
    }

    fun backupDatabase(context: Context): File {
        val dbFile = context.getDatabasePath("forestry_survey.db")
        val backup = outputFile(context, "forestry-survey-db-" + System.currentTimeMillis() + ".backup")
        dbFile.copyTo(backup, overwrite = true)
        return backup
    }

    private fun outputFile(context: Context, name: String): File {
        val dir = context.getExternalFilesDir(Environment.DIRECTORY_DOCUMENTS)
            ?: File(context.filesDir, "exports")
        if (!dir.exists()) dir.mkdirs()
        return File(dir, name)
    }

    private fun List<String>.toCsvLine(): String =
        joinToString(",") { "\"" + it.replace("\"", "\"\"") + "\"" } + "\n"

    private fun ZipOutputStream.textEntry(name: String, text: String) {
        putNextEntry(ZipEntry(name))
        write(text.toByteArray(Charsets.UTF_8))
        closeEntry()
    }

    private fun contentTypesXml() = """
        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
          <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
          <Default Extension="xml" ContentType="application/xml"/>
          <Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>
          <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
          <Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
          <Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
        </Types>
    """.trimIndent()

    private fun rootRelsXml() = """
        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
          <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>
        </Relationships>
    """.trimIndent()

    private fun workbookXml() = """
        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
          <sheets>
            <sheet name="任务" sheetId="1" r:id="rId1"/>
            <sheet name="样地" sheetId="2" r:id="rId2"/>
            <sheet name="林木" sheetId="3" r:id="rId3"/>
          </sheets>
        </workbook>
    """.trimIndent()

    private fun workbookRelsXml() = """
        <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
        <Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
          <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
          <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
          <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/>
        </Relationships>
    """.trimIndent()

    private fun sheetXml(rows: List<List<String>>): String {
        val body = rows.mapIndexed { rowIndex, cells ->
            val rowNumber = rowIndex + 1
            val cellXml = cells.mapIndexed { columnIndex, value ->
                val ref = columnName(columnIndex) + "$rowNumber"
                """<c r="$ref" t="inlineStr"><is><t>""" + xml(value) + """</t></is></c>"""
            }.joinToString("")
            """<row r="$rowNumber">$cellXml</row>"""
        }.joinToString("")
        return """
            <?xml version="1.0" encoding="UTF-8" standalone="yes"?>
            <worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
              <sheetData>\$body</sheetData>
            </worksheet>
        """.trimIndent()
    }

    private fun columnName(index: Int): String {
        var value = index
        val builder = StringBuilder()
        do {
            val rem = value % 26
            builder.insert(0, ('A'.code + rem).toChar())
            value = value / 26 - 1
        } while (value >= 0)
        return builder.toString()
    }

    private fun xml(value: String): String = value
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\"", "&quot;")
        .replace("'", "&apos;")
}