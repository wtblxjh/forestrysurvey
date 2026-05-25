import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"

with open(path, "r", encoding="latin-1") as f:
    content = f.read()

orig_quotes = content.count('"')

# Fix: replace corrupted Chinese where last byte became ? and closing " is missing
# Pattern: Chinese char ending with ? instead of proper byte + missing closing "
fixes = [
    ("\xe6\x88\x91?", '\xe6\x88\x91"'),   # 我
    ("\xe7\xb1\xbb?", '\xe7\xb1\xbb"'),   # 类
    ("\xe5\xbd\x95?", '\xe5\xbd\x95"'),   # 录
    ("\xe6\x9c\xa8?", '\xe6\x9c\xa8"'),   # 木
    ("\xe4\xba\xba?", '\xe4\xba\xba"'),   # 人
    ("\xe6\xa3\xb5?", '\xe6\xa3\xb5"'),   # 棵
    ("\xef\xbc\x9f?", '\xef\xbc\x9f"'),   # ？
    ("\xe9\x99\x90?", '\xe9\x99\x90"'),   # 限
    ("\xe7\x85\xa7?", '\xe7\x85\xa7"'),   # 照
    ("\xe5\x8c\x85?", '\xe5\x8c\x85"'),   # 包
    ("\xe5\xba\x93?", '\xe5\xba\x93"'),   # 库
    ("\xe4\xbb\xb6?", '\xe4\xbb\xb6"'),   # 件
    ("\xe5\x8f\xb7?", '\xe5\x8f\xb7"'),   # 号
    ("\xe7\xa0\x81?", '\xe7\xa0\x81"'),   # 码
    ("\xe7\x99\xbb?", '\xe7\x99\xbb"'),   # 登
    ("\xe5\x9c\xb0?", '\xe5\x9c\xb0"'),   # 地
    ("\xe5\x87\xba?", '\xe5\x87\xba"'),   # 出
    ("\xe5\xbb\xba?", '\xe5\xbb\xba"'),   # 建
    ("\xe5\x88\xa0?", '\xe5\x88\xa0"'),   # 删
    ("\xe4\xbf\x9d?", '\xe4\xbf\x9d"'),   # 存
    ("\xe5\x8f\x96?", '\xe5\x8f\x96"'),   # 取
    ("\xe5\x88\x9b?", '\xe5\x88\x9b"'),   # 创
    ("\xe6\x96\xb0?", '\xe6\x96\xb0"'),   # 新 (新建)
    ("\xe8\xae\xb0?", '\xe8\xae\xb0"'),   # 记
    ("\xe6\xa0\x91?", '\xe6\xa0\x91"'),   # 树
    ("\xe9\xa1\xb9?", '\xe9\xa1\xb9"'),   # 项
    ("\xe7\x9b\xae?", '\xe7\x9b\xae"'),   # 目
    ("\xe6\xb6\x88?", '\xe6\xb6\x88"'),   # 消
    ("\xe6\x81\xaf?", '\xe6\x81\xaf"'),   # 息
]

count = 0
for old, new in fixes:
    if old in content:
        n = content.count(old)
        content = content.replace(old, new)
        count += n

with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(content)

# Verify UTF-8
try:
    with open(path, "r", encoding="utf-8") as f:
        fixed = f.read()
    quotes = fixed.count('"')
    print(f"OK: {count} fixes applied. Quotes: {orig_quotes} -> {quotes} (even: {quotes % 2 == 0})")
except Exception as e:
    print(f"FAIL: {e}")
