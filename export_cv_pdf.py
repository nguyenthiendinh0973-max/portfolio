import os
import subprocess
import pypdf
import pypdfium2 as pdfium

workspace = r"d:\1\slides"
chrome_bin = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
html_file = os.path.join(workspace, "CV_NguyenThienDinh_1Page.html")
pdf_ommani = os.path.join(workspace, "CV_NguyenThienDinh_PHP_Laravel_Ommani.pdf")
pdf_std = os.path.join(workspace, "CV_NguyenThienDinh_PHP_Laravel.pdf")
pdf_1page = os.path.join(workspace, "CV_NguyenThienDinh_PHP_Laravel_1Page.pdf")

file_url = f"file:///{html_file.replace(os.sep, '/')}"

targets = [pdf_ommani, pdf_std, pdf_1page]

for target in targets:
    try:
        if os.path.exists(target):
            os.remove(target)
    except Exception as e:
        print(f"Cannot remove {target}: {e}")

for target in targets:
    cmd = [
        chrome_bin,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={target}",
        "--no-pdf-header-footer",
        file_url
    ]
    try:
        subprocess.run(cmd, check=True)
        reader = pypdf.PdfReader(target)
        print(f"{os.path.basename(target)}: {len(reader.pages)} pages, size: {os.path.getsize(target)} bytes")
    except Exception as e:
        print(f"Error printing {target}: {e}")

# Render to png
doc = pdfium.PdfDocument(pdf_ommani)
img = doc[0].render(scale=2).to_pil()
img.save("cv_ommani_p1.png")
print("Rendered cv_ommani_p1.png")
