"""C: 보정한 사진을 A4 비율의 한 페이지로 만듭니다."""
from PIL import Image, ImageOps


def build_page(image):
    """사진 비율을 유지하면서 흰색 페이지 중앙에 배치합니다."""
    # TODO C: 아래 한 줄을 지우고 여기에 작성하세요.
    raise NotImplementedError("C: build_page")


def save_pdf(pages, output):
    """완성된 페이지를 받은 순서대로 묶습니다."""
    pages[0].save(output, "PDF", resolution=150, save_all=True,
                  append_images=pages[1:])
