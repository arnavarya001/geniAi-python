from PIL import Image
from pytesseract import pytesseract
from pathlib import Path
from pypdf import PdfReader

path = Path("/Users/abhijain/Desktop/python/Sample pdf/scanned.pdf")

output_folder = Path("output/images")
output_folder.mkdir(parents=True, exist_ok=True)

reader = PdfReader(path)

print(f"Number of pages in the PDF: {len(reader.pages)}")