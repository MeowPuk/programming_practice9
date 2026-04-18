from PIL import Image
for i in range(1, 6):
    file = f'D:/{i}.jpg'
    img = Image.open(file)
    img_gray = img.convert("L")
    img_gray.save(f'D:/gray{i}.jpg')
print("Готово!")