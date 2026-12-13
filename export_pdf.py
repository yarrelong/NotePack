"""C: 보정한 사진을 A4 비율의 한 페이지로 만듭니다."""
from PIL import Image, ImageOps


def build_page(image):
    """사진 비율을 유지하면서 흰색 페이지 중앙에 배치합니다."""
    page = Image.new("RGB", (1240, 1754), "white")
    fitted = ImageOps.contain(image, (1140, 1654))
    left = (page.width - fitted.width) // 2
    top = (page.height - fitted.height) // 2
    page.paste(fitted, (left, top))
    return page


def save_pdf(pages, output):
    """완성된 페이지를 받은 순서대로 묶습니다."""
    pages[0].save(output, "PDF", resolution=150, save_all=True,
                  append_images=pages[1:])
