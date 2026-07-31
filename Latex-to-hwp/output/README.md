# 2025-09 고2 수학 PDF 변환 산출물

## 입력

- `test file/2025년-9월-고2-모의고사-수학-문제.pdf`
- `test file/2025년-9월-고2-모의고사-수학-해설.pdf`

## 산출물

- `raw-text/math_questions_raw.txt`: 문제 PDF 원문 텍스트 추출본
- `raw-text/math_solutions_raw.txt`: 해설 PDF 원문 텍스트 추출본
- `latex-md/2025-09-go2-math-questions-latex.md`: 문제 LaTeX Markdown 초안
- `latex-md/2025-09-go2-math-solutions-latex.md`: 해설 LaTeX Markdown 초안
- `hwp-md/2025-09-go2-math-questions-hwp.md`: 문제 HWP Markdown 초안
- `hwp-md/2025-09-go2-math-solutions-hwp.md`: 해설 HWP Markdown 초안
- `images/qpage-01.png`-`images/qpage-12.png`: 문제 PDF 페이지 이미지
- `images/solutions_pages/page-1.png`-`images/solutions_pages/page-4.png`: 해설 PDF 페이지 이미지

## 검수 메모

- PDF의 한글 텍스트와 문항 구조는 추출되지만, 수식은 PDF 내부 전용 글리프로 인코딩되어 있습니다.
- 초안 파일은 전용 글리프를 규칙 기반으로 숫자, 변수, 주요 기호로 치환했습니다.
- 분수, 지수, 루트처럼 PDF에서 상하 배치로 표현된 수식은 자동 변환만으로 완전한 LaTeX/HWP 수식이 되지 않을 수 있으므로 페이지 이미지와 대조 검수가 필요합니다.
