# from PIL import Image
# import pytesseract

# img = Image.open("struk.jpeg")

# text = pytesseract.image_to_string(img)

# print(text)

from PIL import Image
import pytesseract
import os

# lokasi tesseract binary
pytesseract.pytesseract.tesseract_cmd = r'/opt/homebrew/bin/tesseract'

# lokasi folder tessdata
os.environ['TESSDATA_PREFIX'] = '/opt/homebrew/share/tessdata'

# buka gambar
img = Image.open("struk.jpeg")

# grayscale
img = img.convert("L")

# OCR
text = pytesseract.image_to_string(img, lang='ind')

print(text)