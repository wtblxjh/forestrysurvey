path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

# Read as Latin-1 (preserves all bytes)
with open(path, "r", encoding="latin-1") as f:
    content = f.read()

fixes = [
    ("æˆ‘?", 'æˆ‘"'),   # 我
    ("ç±»?", 'ç±»"'),   # 类
    ("å½•?", 'å½•"'),   # 录
    ("æœ¨?", 'æœ¨"'),   # 木
    ("äºº?", 'äºº"'),   # 人
    ("æ£µ?", 'æ£µ"'),   # 棵
    ("ï¼Ÿ?", 'ï¼Ÿ"'),   # ？
    ("é™?", 'é™"'),   # 限
    ("ç…§?", 'ç…§"'),   # 照
    ("åŒ…?", 'åŒ…"'),   # 包
    ("åº“?", 'åº“"'),   # 库
    ("ä»¶?", 'ä»¶"'),   # 件
    ("å·?", 'å·"'),   # 号
    ("ç ?", 'ç "'),   # 码
    ("ç™»?", 'ç™»"'),   # 登 (登录)
    ("åœ°?", 'åœ°"'),   # 地 (离线地图)
    ("å‡º?", 'å‡º"'),   # 出 (导出)
    ("å»º?", 'å»º"'),   # 建 (创建)
    ("åˆ ?", 'åˆ "'),   # 删 (删除)
    ("å­˜?", 'å­˜"'),   # 存 (保存)
    ("æ¶ˆ?", 'æ¶ˆ"'),   # 消 (取消)
]

for old, new in fixes:
    if old in content:
        n = content.count(old)
        content = content.replace(old, new)
        print(f"Fixed ({n}x): latin1 '{old}' -> '{new}'")
    else:
        print(f"NOT FOUND: '{old}'")

# Write back as UTF-8
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(content)

# Verify
with open(path, "r", encoding="utf-8") as f:
    fixed = f.read()
print(f"\nQuote count: {fixed.count(chr(34))} (even: {fixed.count(chr(34)) % 2 == 0})")
