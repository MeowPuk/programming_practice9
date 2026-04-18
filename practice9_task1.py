from PIL import Image
img = Image.open('D:/seal.jpg')
print('Размер изображения:', img.size)
print('Формат:', img.format)
print("Цветовая модель:", img.mode)
img.show()