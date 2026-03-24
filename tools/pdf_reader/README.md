---
name: pdf-reader
description: '전공책 PDF 읽기 도구. 텍스트, 표, 이미지, 수식 추출.'
---

# PDF Reader for Academic Books

## 설치

```bash
cd tools/pdf_reader
pip install -r requirements.txt
```

## 사용법

### Python API

```python
from pdf_reader import AcademicPDFReader, MathPDFReader

# 일반 전공책
with AcademicPDFReader("book.pdf") as reader:
    # 전체 텍스트
    text = reader.extract_text_clean()
    
    # 특정 페이지
    text = reader.extract_text(pages=[0, 1, 2])
    
    # 표 추출
    tables = reader.extract_tables(page_num=5)
    
    # 이미지 추출
    images = reader.extract_images("./output_images")
    
    # 키워드 검색
    results = reader.search_text("Theorem")

# 수학 전공책 (정리/정의 자동 추출)
with MathPDFReader("math_book.pdf") as reader:
    theorems = reader.extract_theorems()
    definitions = reader.extract_definitions()
```

### CLI

```bash
# 텍스트 추출
python pdf_reader.py book.pdf -o output.txt

# 페이지 범위 지정
python pdf_reader.py book.pdf -p 1-50 -o output.txt

# 키워드 검색
python pdf_reader.py book.pdf -s "Theorem"

# 수학 모드 (정리/정의 추출)
python pdf_reader.py math_book.pdf --math -o output.txt

# 이미지 추출
python pdf_reader.py book.pdf -i ./images/ -p 10-20
```

## 기능

- **텍스트 추출**: 레이아웃 유지, 정제된 텍스트
- **표 추출**: DataFrame으로 변환
- **이미지 추출**: 고해상도 이미지 저장
- **키워드 검색**: 페이지 번호와 문맥 제공
- **수학 모드**: 정리/정의/보조정리 자동 탐지

## 주의사항

- 스캔된 PDF는 OCR 필요 (별도 설치)
- 수식은 텍스트로 추출됨 (LaTeX 변환은 지원하지 않음)