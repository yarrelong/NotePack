"""사진 없이 실습할 수 있도록 가로/세로 테스트 입력을 각 한 장씩 만듭니다."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder = Path(__file__).resolve().parent / "photos"
folder.mkdir(exist_ok=True)

for name, size, label in [("01.jpg", (720, 940), "01  /  Lists"),
                          ("02.png", (940, 680), "02  /  Loops")]:
    path = folder / name
    if path.exists():
        print("기존 파일 유지:", path.name)
        continue
    sheet = Image.new("RGB", size, "#e5e2cb")
    draw = ImageDraw.Draw(sheet)
    draw.text((54, 50), "STUDY NOTES     /     PYTHON", font=ImageFont.load_default(22),
              fill="#517684")
    draw.text((50, 108), label, font=ImageFont.load_default(66), fill="#374f62")
    lines = (["names = ['A', 'B']", "names.append('C')", "print(len(names))", "# 3"]
             if name.startswith("01") else
             ["for name in names:", "    print(name)", "# A, B, C (one per line)"])
    for y in range(245, size[1] - 25, 80):
        draw.line((54, y + 36, size[0] - 54, y + 36), fill="#a7b2ad", width=2)
    for i, line in enumerate(lines):
        draw.text((58, 230 + i * 80), line, font=ImageFont.load_default(34), fill="#475569")
    sheet.save(path)
    print("생성:", name)
