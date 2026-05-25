package com.example.forestrysurvey.ui

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Typography
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// ── 色彩系统 ──
val ForestGreen = Color(0xFF4A7C59)
val MintLight = Color(0xFFE8F5E9)
val WarmOrange = Color(0xFFFFB74D)
val MistBlue = Color(0xFF90A4AE)
val OatBackground = Color(0xFFFAFAFA)
val TitleInk = Color(0xFF263238)
val BodyInk = Color(0xFF546E7A)
val HintInk = Color(0xFF90A4AE)

// 玻璃质感
val GlassWhite = Color(0xE6FFFFFF)
val GlassDark = Color(0xCC1A231C)

// 深色模式变体
private val DarkForest = Color(0xFF8BC79B)
private val DarkSurface = Color(0xFF172019)
private val DarkBg = Color(0xFF101611)
private val DarkSurfaceVariant = Color(0xFF243028)
private val DarkOnSurface = Color(0xFFEAF1EC)
private val DarkOnSurfaceVariant = Color(0xFFB9C9BF)
private val DarkOutline = Color(0xFF43544A)

// ── 间距与圆角 ──
val OxygenRadius = 16.dp
val PagePadding = 20.dp
val ItemGap = 16.dp
val CardElevation = 2.dp

private val AppTypography = Typography(
    headlineLarge = TextStyle(fontWeight = FontWeight.Bold, fontSize = 28.sp, lineHeight = 36.sp, letterSpacing = (-0.5).sp),
    headlineMedium = TextStyle(fontWeight = FontWeight.Bold, fontSize = 22.sp, lineHeight = 28.sp),
    titleLarge = TextStyle(fontWeight = FontWeight.SemiBold, fontSize = 18.sp, lineHeight = 24.sp),
    titleMedium = TextStyle(fontWeight = FontWeight.SemiBold, fontSize = 16.sp, lineHeight = 22.sp),
    bodyLarge = TextStyle(fontWeight = FontWeight.Normal, fontSize = 16.sp, lineHeight = 24.sp),
    bodyMedium = TextStyle(fontWeight = FontWeight.Normal, fontSize = 14.sp, lineHeight = 20.sp),
    bodySmall = TextStyle(fontWeight = FontWeight.Normal, fontSize = 12.sp, lineHeight = 16.sp),
    labelLarge = TextStyle(fontWeight = FontWeight.Medium, fontSize = 14.sp, lineHeight = 20.sp, letterSpacing = 0.1.sp),
    labelMedium = TextStyle(fontWeight = FontWeight.Medium, fontSize = 12.sp, lineHeight = 16.sp, letterSpacing = 0.5.sp),
    labelSmall = TextStyle(fontWeight = FontWeight.Medium, fontSize = 10.sp, lineHeight = 14.sp, letterSpacing = 0.5.sp)
)

private val LightScheme = lightColorScheme(
    primary = ForestGreen,
    onPrimary = Color.White,
    primaryContainer = MintLight,
    onPrimaryContainer = TitleInk,
    secondary = MistBlue,
    onSecondary = Color.White,
    tertiary = WarmOrange,
    onTertiary = TitleInk,
    background = OatBackground,
    onBackground = TitleInk,
    surface = Color.White,
    onSurface = TitleInk,
    surfaceVariant = Color(0xFFF1F5F2),
    onSurfaceVariant = BodyInk,
    outline = Color(0xFFD8E2DC),
    outlineVariant = Color(0xFFE8EDE9)
)

private val DarkScheme = darkColorScheme(
    primary = DarkForest,
    onPrimary = Color(0xFF0E2F1A),
    primaryContainer = Color(0xFF234E32),
    onPrimaryContainer = Color(0xFFE7F6EA),
    secondary = Color(0xFFB6C8D0),
    onSecondary = Color(0xFF1B2E36),
    tertiary = WarmOrange,
    onTertiary = Color(0xFF331E00),
    background = DarkBg,
    onBackground = DarkOnSurface,
    surface = DarkSurface,
    onSurface = DarkOnSurface,
    surfaceVariant = DarkSurfaceVariant,
    onSurfaceVariant = DarkOnSurfaceVariant,
    outline = DarkOutline,
    outlineVariant = Color(0xFF2E3D34)
)

@Composable
fun ForestrySurveyTheme(content: @Composable () -> Unit) {
    val dark = isSystemInDarkTheme()
    MaterialTheme(
        colorScheme = if (dark) DarkScheme else LightScheme,
        typography = AppTypography,
        content = content
    )
}
