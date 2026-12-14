import base64, re, pathlib
base = pathlib.Path(r"C:\Users\user\AppData\Local\Claude-3p\scratch-workspaces\f243ea6c-4b20-4ae4-9f39-296fd1804637\00000000-0000-4000-8000-000000000001\scratch-2026-12-14-d41f69")
img_path = pathlib.Path(r"C:\Users\user\AppData\Local\Temp\claude\761dcfdf49dea700\aac2079e-1da1-4dd0-b44f-c469fac5c58f\images\3.png")
html_path = base / "index.html"
data = base64.b64encode(img_path.read_bytes()).decode()
html = html_path.read_text(encoding="utf-8")

img_small = f'<img src="data:image/png;base64,{data}" alt="HTU Music Club Logo" class="w-12 h-12 rounded-full object-cover bg-white border-2 border-white shadow-lg shadow-red-900/50">'
img_large = f'<img src="data:image/png;base64,{data}" alt="HTU Music Club Logo" class="w-20 h-20 rounded-full object-cover bg-white border-2 border-white shadow-lg mx-auto mb-4">'

html2, n1 = re.subn(r'<div class="w-12 h-12[^>]*>\s*🎵\s*</div>', img_small, html)
html2, n2 = re.subn(r'<div class="w-16 h-16[^>]*>\s*🎵\s*</div>', img_large, html2)
print(f"replacements small={n1} large={n2}")
html_path.write_text(html2, encoding="utf-8")
