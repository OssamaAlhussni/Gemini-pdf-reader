import os, glob
from PIL import Image

folder = r"C:\Users\ossam\OneDrive\Desktop\slideshow_1"
for png_path in glob.glob(os.path.join(folder, "*.png")):
    img = Image.open(png_path).convert("RGB")
    jpg_path = os.path.splitext(png_path)[0] + ".jpg"
    img.save(jpg_path, "JPEG", quality=100)
