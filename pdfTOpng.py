from pdf2image import convert_from_path
from PIL import Image

pdf_path = "C:\\Users\\ASUS\\Downloads\\7issyll.pdf"

# Convert PDF
pages = convert_from_path(pdf_path)

# Save and open each page
for i, page in enumerate(pages):
    filename = f"page_{i+1}.png"
    page.save(filename, "PNG")

    img = Image.open(filename)
    img.show()

print("All pages converted and opened.")
