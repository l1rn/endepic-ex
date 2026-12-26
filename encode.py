from PIL import Image, ImageDraw, ImageText

img = Image.new("RGB", (60, 50), "green")

st = "hi"

res = []
for x in st:
    binary = format(ord(x), '08b')
    res.append(binary)

x = 10
y = 10
for row, binary in enumerate(res):
    print(binary)
    for idx, el in enumerate(binary):
        if el == '0':
            img.putpixel((x + idx, y + row), (200, 0, 0)) 
        elif el == '1':
            img.putpixel((x + idx, y + row), (230, 0, 0)) 

img.save("encode.png", save_all=True)
