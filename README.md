# NotePack

필기 사진을 파일명 순서대로 보정하고 한 권의 A4 PDF로 묶는 Python 프로그램입니다.

## 실행 예시

`python sample.py`로 만든 예제 사진 두 장을 `python main.py`로 묶은 결과입니다. 1쪽은 세로 사진(Lists), 2쪽은 가로 사진(Loops)입니다.

![NotePack PDF preview](demo.png)

## 설치 및 실행

- 실제 테스트 환경: Linux, Python 3.13.18, Pillow 13.0.0
- 패키지 설치: `python -m pip install -r requirements.txt`
- 예제용 사진 두 장 만들기: `python sample.py` (선택)
- 실행: `python main.py`
- 결과: 실행 폴더의 `notes.pdf`. 다시 실행하면 같은 이름으로 저장됩니다.

직접 찍은 노트는 `photos`에 01.jpg, 02.png처럼 번호를 붙여 넣습니다.
예제 사진을 먼저 빼면 내 사진만 묶을 수 있습니다. JPG, JPEG, PNG만 지원합니다.

## 역할과 확인 방법

- A 김승혁 (yarrelong): 입력과 정렬, 통합 및 문서
- B 김강민 (kangmin07kim): 방향과 명암 보정
- C 이예준 (joon12345678): A4 페이지 배치와 PDF 출력
- 세 기능 검사: `python check.py all`

## 참고 자료

- Pillow 공식 문서 ImageOps: https://pillow.readthedocs.io/en/stable/reference/ImageOps.html
- Pillow 공식 문서 Image.save (PDF): https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#pdf
- Python 공식 문서 pathlib: https://docs.python.org/3/library/pathlib.html
- 수업에서 제공된 NotePack 실습 가이드의 예시 코드(A.txt, B.txt, C.txt)를 바탕으로 세 함수를 작성했습니다.
- AI 도구(Claude)를 사용해 코드 검사 실행, README 작성, GitHub 업로드를 진행했습니다.
