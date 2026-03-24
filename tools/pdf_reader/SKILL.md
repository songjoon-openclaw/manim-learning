---
name: pdf-reader
description: 'Read academic/math PDF books with text, table, and image extraction'
---

# PDF Reader

## When to Use

- 전공책 PDF 텍스트 추출
- 논문/교재에서 표(table) 추출
- 이미지/도표 추출
- 키워드 검색
- 수학책에서 정리/정의 찾기

## Dependencies

```bash
pip install pdfplumber pymupdf pandas openpyxl
```

## Usage

```python
from tools.pdf_reader.pdf_reader import AcademicPDFReader, MathPDFReader

# Open PDF
reader = AcademicPDFReader("path/to/book.pdf")

# Extract text
content = reader.extract_text_clean(start_page=0, end_page=50)

# Extract tables (returns list of DataFrames)
tables = reader.extract_tables(page_num=5)

# Search text
results = reader.search_text("Theorem")

# Close
reader.close()
```

## Features

- Text extraction with layout preservation
- Table extraction to pandas DataFrames
- Image extraction to files
- Keyword search with context
- Math mode (theorem/definition detection)