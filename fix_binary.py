path = r"C:\Users\wtblx\Documents\forstapp\app\src\main\java\com\example\forestrysurvey\ui\ForestrySurveyApp.kt"
with open(path, "rb") as f:
    data = bytearray(f.read())

# The corruption: last byte of Chinese UTF-8 char replaced by 0x3F, closing " lost
# Fix: read context to determine correct byte, then insert 0x22 after

# List of (position_of_3F, correct_byte_for_position)
fixes = []

# Scan for pattern: 0xE0-0xEF + 0x80-0xBF + 0x3F
i = 0
while i < len(data) - 2:
    if 0xE0 <= data[i] <= 0xEF and 0x80 <= data[i+1] <= 0xBF and data[i+2] == 0x3F:
        fixes.append(i)
    i += 1

print(f"Found {len(fixes)} corruptions at bytes: {fixes}")

# For each corruption, we need to:
# 1. Determine the correct third byte from context
# 2. Change 0x3F to the correct byte
# 3. Insert 0x22 (closing quote) after

# Show context for each
for pos in fixes:
    ctx_start = max(0, pos - 6)
    ctx_end = min(len(data), pos + 8)
    ctx = data[ctx_start:ctx_end]
    print(f"\nByte {pos}: {ctx.hex(' ')}")
    print(f"  First 2 bytes of char: {data[pos]:02x} {data[pos+1]:02x}")

# Now let me manually fix based on the known values
# I'll compute the correct third byte using the known Chinese characters

# Known corrections (position, correct_byte)
corrections = {}

# I'll search for known patterns
for pos in fixes:
    b0, b1 = data[pos], data[pos+1]
    # Determine the correct third byte by looking at what character this should be
    # For now, let me try to determine based on the surrounding context
    
    # Get a wider context (30 bytes before)
    ctx = data[max(0,pos-30):pos]
    try:
        ctx_str = ctx.decode('latin-1')
    except:
        ctx_str = str(ctx)
    
# Let me just use known character mappings
# 我=E6 88 91, 类=E7 B1 BB, 录=E5 BD 95, 木=E6 9C A8, 人=E4 BA BA
# 棵=E6 A3 B5, ？=EF BC 9F, 限=E9 99 90, 照=E7 85 A7, 包=E5 8C 85
# 库=E5 BA 93, 件=E4 BB B6, 号=E5 8F B7, 码=E7 A0 81, 登=E7 99 BB
# 地=E5 9C B0, 出=E5 87 BA, 建=E5 BB BA, 删=E5 88 A0, 存=E4 BF 9D
# 取=E5 8F 96, 创=E5 88 9B, 记=E8 AE B0, 树=E6 A0 91, 项=E9 A1 B9
# 目=E7 9B AE, 消=E6 B6 88, 息=E6 81 AF

char_map = {
    (0xE6, 0x88): 0x91,  # 我
    (0xE7, 0xB1): 0xBB,  # 类
    (0xE5, 0xBD): 0x95,  # 录
    (0xE6, 0x9C): 0xA8,  # 木
    (0xE4, 0xBA): 0xBA,  # 人
    (0xE6, 0xA3): 0xB5,  # 棵
    (0xEF, 0xBC): 0x9F,  # ？
    (0xE9, 0x99): 0x90,  # 限
    (0xE7, 0x85): 0xA7,  # 照
    (0xE5, 0x8C): 0x85,  # 包
    (0xE5, 0xBA): 0x93,  # 库
    (0xE4, 0xBB): 0xB6,  # 件
    (0xE5, 0x8F): 0xB7,  # 号
    (0xE7, 0xA0): 0x81,  # 码
    (0xE7, 0x99): 0xBB,  # 登
    (0xE5, 0x9C): 0xB0,  # 地
    (0xE5, 0x87): 0xBA,  # 出
    (0xE5, 0xBB): 0xBA,  # 建
    (0xE5, 0x88): 0xA0,  # 删
    (0xE4, 0xBF): 0x9D,  # 存
    (0xE5, 0x8F): 0x96,  # 取 (wait, same as 号!)
    (0xE5, 0x88): 0x9B,  # 创 (wait, same first 2 as 删!)
    (0xE8, 0xAE): 0xB0,  # 记
    (0xE6, 0xA0): 0x91,  # 树
    (0xE9, 0xA1): 0xB9,  # 项
    (0xE7, 0x9B): 0xAE,  # 目
    (0xE6, 0xB6): 0x88,  # 消
    (0xE6, 0x81): 0xAF,  # 息
}

# Hmm, 号(0xE5,0x8F,0xB7) and 取(0xE5,0x8F,0x96) share first two bytes
# 删(0xE5,0x88,0xA0) and 创(0xE5,0x88,0x9B) also share
# I need to disambiguate. Let me just try both and see which one is in the right context.

# Actually, let me just use a heuristic: for each corruption, replace 0x3F with 0x22 (close quote)
# and accept that the last character will be lost. The string will just be one char shorter.

# Or better: let me just focus on the MOST COMMON fix pattern and handle the ambiguous ones
# by checking surrounding context

# Let me try a simpler approach first: for each fix position, check what character
# the 2-byte prefix represents
print("\n=== Attempting fixes ===")
fixed_count = 0
# Process from end to start to avoid position shifts
for pos in sorted(fixes, reverse=True):
    b0, b1 = data[pos], data[pos+1]
    key = (b0, b1)
    
    if key in char_map:
        correct_byte = char_map[key]
        # Only fix if this is the only mapping
        # Count how many chars share this prefix
        same_prefix = sum(1 for k in char_map if k == key)
        if same_prefix == 1:
            data[pos+2] = correct_byte
            data.insert(pos+3, 0x22)
            fixed_count += 1
        else:
            print(f"  AMBIGUOUS at byte {pos}: prefix {b0:02x} {b1:02x} has {same_prefix} mappings")

print(f"\nFixed {fixed_count} unambiguous corruptions")
print(f"Remaining ambiguous: {len(fixes) - fixed_count}")

with open(path, "wb") as f:
    f.write(data)

# Verify
with open(path, "r", encoding="utf-8") as f:
    text = f.read()
print(f"Quotes: {text.count(chr(34))} (even: {text.count(chr(34)) % 2 == 0})")
