from PIL import Image, ImageDraw, ImageFont
img = Image.open('D:/seal.jpg').convert("RGBA")
draw = ImageDraw.Draw(img)
font = ImageFont.truetype("arial.ttf", 60)
draw.text((50,100), "Watermark XD", fill=(255,255,255,150), font= font)
img.save("D:/seal_water.png")