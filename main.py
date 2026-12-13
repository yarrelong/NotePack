"""A: 사진 목록을 가져오는 collect_photos 함수를 완성하세요."""
from pathlib import Path

from PIL import Image

from enhance import enhance
from export_pdf import build_page, save_pdf

ROOT = Path(__file__).resolve().parent


def collect_photos(folder):
    """이 폴더 바로 아래의 JPG, JPEG, PNG 파일을 이름순으로 반환합니다."""
    # TODO A: 아래 한 줄을 지우고 여기에 작성하세요.
    extensions = {".jpg", ".jpeg", ".png"}
    photos = []
    for path in folder.iterdir():
        if path.is_file() and path.suffix.lower() in extensions:
            photos.append(path)
    return sorted(photos, key=lambda p: p.name.casefold())


def main():
    folder = ROOT / "photos"
    folder.mkdir(exist_ok=True)
    photos = collect_photos(folder)
    if not photos:
        print("photos 폴더에 JPG, JPEG 또는 PNG 사진을 넣어 주세요.")
        return

    pages = []
    for path in photos:
        try:
            with Image.open(path) as image:
                pages.append(build_page(enhance(image)))
                print("추가:", path.name)
        except OSError:
            print("건너뜀: 열 수 없는 파일", path.name)

    if pages:
        output = ROOT / "notes.pdf"
        save_pdf(pages, output)
        print(f"{output.name} 저장 완료: {len(pages)}쪽")
    else:
        print("읽을 수 있는 사진이 없습니다.")


if __name__ == "__main__":
    main()
