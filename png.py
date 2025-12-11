from pdf2image import convert_from_path
import os

pdf_path = "input.pdf"              # nama file PDF
output_folder = "output_images"     # folder hasil
dpi = 400                            # kualitas HD (300–600)

os.makedirs(output_folder, exist_ok=True)

pages = convert_from_path(pdf_path, dpi=dpi)

for i, page in enumerate(pages):
    filename = f"page_{i+1}.png"
    filepath = os.path.join(output_folder, filename)
    page.save(filepath, "PNG")
    print("Saved:", filepath)

print("Selesai! Total halaman:", len(pages))
