"""B: 사진 한 장의 방향과 명암을 보정합니다."""
from PIL import ImageOps


def enhance(image):
    """EXIF 회전 정보를 반영하고 흑백으로 보정한 새 RGB 이미지를 돌려줍니다."""
    # TODO B: 아래 한 줄을 지우고 여기에 작성하세요.
    upright = ImageOps.exif_transpose(image)
    gray = ImageOps.grayscale(upright)
    clear = ImageOps.autocontrast(gray)
    return clear.convert("RGB")
