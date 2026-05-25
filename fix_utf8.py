import re

path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

print(f"Original quote count: {content.count(chr(34))}")

fixes = [
    # Single-char trailing fix pattern: "中文X? -> "中文X"
    # The corruption: last char + " becomes EFBFBD + 3F (no closing quote)
    ("\u672a\u5f52\u7c7b\ufffd?", '\u672a\u5f52\u7c7b"'),
    ("\u5feb\u901f\u8bb0\u5f55\ufffd?", '\u5feb\u901f\u8bb0\u5f55"'),
    ("\u672a\u5f52\u7c7b\u6811\u6728\ufffd?", '\u672a\u5f52\u7c7b\u6811\u6728"'),
    ("\u6700\u8fd1\u6811\u6728\ufffd?", '\u6700\u8fd1\u6811\u6728"'),
    ("\u65e0\u5b9a\u4f4d\u6743\u9650\ufffd?", '\u65e0\u5b9a\u4f4d\u6743\u9650"'),
    ("\u5df2\u62cd\u7167\ufffd?", '\u5df2\u62cd\u7167"'),
    ("\u5df2\u767b\u5f55\ufffd?", '\u5df2\u767b\u5f55"'),
    ("\u7ba1\u7406\u79bb\u7ebf\u5730\u56fe\u5305\ufffd?", '\u7ba1\u7406\u79bb\u7ebf\u5730\u56fe\u5305"'),
    ("\u5907\u4efd\u6570\u636e\u5e93\u6587\u4ef6\ufffd?", '\u5907\u4efd\u6570\u636e\u5e93\u6587\u4ef6"'),
    ("\u9000\u51fa\u5f53\u524d\u8d26\u53f7\ufffd?", '\u9000\u51fa\u5f53\u524d\u8d26\u53f7"'),
    ("\u624b\u673a\u53f7\ufffd?", '\u624b\u673a\u53f7"'),
    ("\u9a8c\u8bc1\u7801\ufffd?", '\u9a8c\u8bc1\u7801"'),
    ("\u8d1f\u8d23\u4eba\ufffd?", '\u8d1f\u8d23\u4eba"'),
    ("\u786e\u5b9a\u8981\u5220\u9664\u5417\uff1f\ufffd?", '\u786e\u5b9a\u8981\u5220\u9664\u5417\uff1f"'),
    ("\u6811\u6728: ${projectTrees.size}\u68f5\ufffd?", '\u6811\u6728: ${projectTrees.size}\u68f5"'),
]

for old, new in fixes:
    if old in content:
        count = content.count(old)
        content = content.replace(old, new)
        print(f"Fixed ({count}x): ...{old[-10:]} -> ...{new[-10:]}")

# Generic fix: find ALL instances of "中文? where ? is EF BF BD 3F without closing quote
# Pattern: " + Chinese chars + EFBFBD + 3F + (not ")  
import re
# Find all string literals that start with " and end with EFBFBD? without closing "
# The EFBFBD is U+FFFD REPLACEMENT CHARACTER, followed by ASCII ?
pattern = re.compile(r'\u0022[^\u0022]*\ufffd\u003f(?!\u0022)')
matches = pattern.findall(content)
print(f"\nRemaining broken strings: {len(matches)}")
for m in matches:
    print(f"  {m[:40]}...")

# Now do a generic fix: find "text" that ends with �? and fix by adding closing "
# Strategy: find all occurrences of \ufffd? that are inside what should be a string
# and ensure the string is properly closed

# Simpler: just look for lines where " count is odd and the last " is followed by �?
lines = content.split("\n")
odd_lines = []
for i, line in enumerate(lines):
    qc = line.count('"')
    if qc % 2 != 0 and '\ufffd' in line:
        odd_lines.append((i+1, line.strip()[:80]))

print(f"\nLines with odd quotes + replacement char: {len(odd_lines)}")
for ln, txt in odd_lines:
    print(f"  Line {ln}: {txt}")

with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(content)

final_qc = content.count('"')
print(f"\nFinal quote count: {final_qc} (even: {final_qc % 2 == 0})")
