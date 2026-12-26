from PIL import Image
img = Image.open("encode.png")
background = (0, 128, 0) 

w, h = img. size
res = ""

one = (230, 0, 0)
zero = (200, 0, 0)
binary_raw = []
seen_rows = set()
for x in range(w):
    col_rows = []
    for y in range(h):
        pixel = img.getpixel((x, y))
        if pixel == background:
            continue
        if pixel == one:
            col_rows.append(1)
        elif pixel == zero:
            col_rows.append(0)
    if not col_rows:
        continue
    binary_raw.append(col_rows)
binary = []

for i in range(len(binary_raw[0])):
    binary.append([])

for x in binary_raw:
    for idx, el in enumerate(x):
        binary[idx].append(el)
        
for i, _ in enumerate(binary):
    print(chr(int(''.join(str(x) for x in binary[i]), 2)))
