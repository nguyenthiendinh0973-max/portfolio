import os
import subprocess
import pypdf
import pypdfium2 as pdfium

workspace = r"d:\1\slides"
chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
html_file = os.path.join(workspace, "CV_NguyenThienDinh_1Page.html")
output_pdf = os.path.join(workspace, "CV_NguyenThienDinh_PHP_Laravel_Final.pdf")
output_pdf_std = os.path.join(workspace, "CV_NguyenThienDinh_PHP_Laravel.pdf")

cmd = [
    chrome_bin,
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--run-all-compositor-stages-before-draw",
    f"--print-to-pdf={output_pdf}",
    "--no-pdf-header-footer",
    html_file
]

print("Running Chrome print-to-pdf...")
res = subprocess.run(cmd, check=True)

# Copy/print to output_pdf_std as well
import shutil
shutil.copyfile(output_pdf, output_pdf_std)

# Check page count
reader = pypdf.PdfReader(output_pdf)
print(f"Total pages in {output_pdf}: {len(reader.pages)}")

# Render to png to inspect
doc = pdfium.PdfDocument(output_pdf)
for i, page in enumerate(doc):
    img = page.render(scale=2).to_pil()
    img_name = os.path.join(workspace, f"cv_laravel_final_p{i+1}.png")
    img.save(img_name)
    print(f"Saved: {img_name}")
