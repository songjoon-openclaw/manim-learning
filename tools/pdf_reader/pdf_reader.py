#!/usr/bin/env python3
"""
PDF Reader for Academic/Math Books
전공책 PDF 읽기 도구

Supports:
- Text extraction with LaTeX math preservation
- Table extraction to DataFrame
- Figure/image extraction
- Chapter/section segmentation
- Batch processing
"""

import pdfplumber
import fitz  # PyMuPDF
import pandas as pd
import re
import os
import json
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import warnings
warnings.filterwarnings('ignore')


class AcademicPDFReader:
    """전공책 PDF 리더"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)
        self.text_cache = {}
        self.metadata = {}
        
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF 파일을 찾을 수 없습니다: {pdf_path}")
        
        # Open with both libraries
        self.plumber_pdf = pdfplumber.open(pdf_path)
        self.fitz_doc = fitz.open(pdf_path)
        
        # Extract metadata
        self._extract_metadata()
    
    def _extract_metadata(self):
        """PDF 메타데이터 추출"""
        self.metadata = {
            'title': self.fitz_doc.metadata.get('title', 'Unknown'),
            'author': self.fitz_doc.metadata.get('author', 'Unknown'),
            'pages': len(self.fitz_doc),
            'path': str(self.pdf_path)
        }
    
    def get_info(self) -> Dict:
        """PDF 정보 반환"""
        return self.metadata
    
    def extract_text(self, pages: Optional[List[int]] = None, 
                     preserve_layout: bool = True) -> str:
        """
        텍스트 추출 (수식 포함)
        
        Args:
            pages: 특정 페이지만 추출 (None = 전체)
            preserve_layout: 레이아웃 유지 여부
        """
        text_parts = []
        page_list = pages if pages else range(len(self.plumber_pdf.pages))
        
        for page_num in page_list:
            page = self.plumber_pdf.pages[page_num]
            
            if preserve_layout:
                # 레이아웃 유지하며 추출
                text = page.extract_text(layout=True)
            else:
                text = page.extract_text()
            
            if text:
                # 페이지 구분자 추가
                text_parts.append(f"\n--- Page {page_num + 1} ---\n")
                text_parts.append(text)
        
        return '\n'.join(text_parts)
    
    def extract_text_clean(self, start_page: int = 0, 
                          end_page: Optional[int] = None) -> str:
        """
        정제된 텍스트 추출 (논문/책용)
        
        - 연속된 공백 제거
        - 수식 기호 보존
        - 헤더/푸터 필터링 시도
        """
        end = end_page or len(self.plumber_pdf.pages)
        pages = range(start_page, end)
        
        text = self.extract_text(pages, preserve_layout=True)
        
        # 기본 정제
        text = self._clean_text(text)
        
        return text
    
    def _clean_text(self, text: str) -> str:
        """텍스트 정제"""
        # 연속된 공백 제거
        text = re.sub(r' +', ' ', text)
        # 연속된 줄바꿈 정리
        text = re.sub(r'\n{3,}', '\n\n', text)
        # 페이지 구분선 정리
        text = re.sub(r'-{3,}[^-]+-{3,}', '\n---\n', text)
        
        return text.strip()
    
    def extract_tables(self, page_num: int) -> List[pd.DataFrame]:
        """
        표 추출하여 DataFrame으로 반환
        
        Args:
            page_num: 페이지 번호 (0-based)
        """
        page = self.plumber_pdf.pages[page_num]
        tables = page.extract_tables()
        
        dataframes = []
        for table in tables:
            if table:
                df = pd.DataFrame(table[1:], columns=table[0])
                dataframes.append(df)
        
        return dataframes
    
    def extract_images(self, output_dir: str, 
                       pages: Optional[List[int]] = None) -> List[str]:
        """
        이미지 추출
        
        Args:
            output_dir: 이미지 저장 디렉토리
            pages: 특정 페이지 (None = 전체)
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        image_paths = []
        page_list = pages if pages else range(len(self.fitz_doc))
        
        for page_num in page_list:
            page = self.fitz_doc[page_num]
            images = page.get_images()
            
            for img_idx, img in enumerate(images):
                xref = img[0]
                base_image = self.fitz_doc.extract_image(xref)
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # 저장
                img_filename = f"page_{page_num + 1}_img_{img_idx + 1}.{image_ext}"
                img_path = output_path / img_filename
                
                with open(img_path, "wb") as f:
                    f.write(image_bytes)
                
                image_paths.append(str(img_path))
        
        return image_paths
    
    def search_text(self, keyword: str, case_sensitive: bool = False) -> List[Dict]:
        """
        키워드 검색
        
        Returns:
            [{'page': 1, 'text': '...', 'position': (x, y)}, ...]
        """
        results = []
        flags = 0 if case_sensitive else re.IGNORECASE
        
        for page_num, page in enumerate(self.plumber_pdf.pages):
            text = page.extract_text() or ""
            
            if re.search(keyword, text, flags):
                # 문맥 포함 추출
                matches = list(re.finditer(keyword, text, flags))
                for match in matches:
                    start = max(0, match.start() - 50)
                    end = min(len(text), match.end() + 50)
                    context = text[start:end]
                    
                    results.append({
                        'page': page_num + 1,
                        'keyword': keyword,
                        'context': context.strip(),
                        'position': match.span()
                    })
        
        return results
    
    def extract_chapters(self, toc: Optional[List] = None) -> Dict:
        """
        목차 기반 추출
        
        Args:
            toc: 목차 정보 (None = PDF에서 자동 추출 시도)
        """
        if toc is None:
            # PyMuPDF로 목차 추출 시도
            toc = self.fitz_doc.get_toc()
        
        chapters = {}
        
        for item in toc:
            level, title, page = item
            chapters[title] = {
                'level': level,
                'page': page,
                'title': title
            }
        
        return chapters
    
    def save_text(self, output_path: str, start_page: int = 0,
                  end_page: Optional[int] = None):
        """텍스트를 파일로 저장"""
        text = self.extract_text_clean(start_page, end_page)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        
        return output_path
    
    def close(self):
        """리소스 해제"""
        self.plumber_pdf.close()
        self.fitz_doc.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


class MathPDFReader(AcademicPDFReader):
    """수학 전공책 특화 리더"""
    
    def __init__(self, pdf_path: str):
        super().__init__(pdf_path)
        
        # 수학 키워드 패턴
        self.math_patterns = {
            'theorem': r'Theorem|정리|定理',
            'definition': r'Definition|정의|定義',
            'lemma': r'Lemma|보조정리|補助定理',
            'corollary': r'Corollary|따름정리|系理',
            'proposition': r'Proposition|명제|命題',
            'proof': r'Proof|증명|證明',
        }
    
    def extract_definitions(self) -> List[Dict]:
        """정의 추출"""
        return self._extract_by_pattern('definition')
    
    def extract_theorems(self) -> List[Dict]:
        """정리 추출"""
        return self._extract_by_pattern('theorem')
    
    def _extract_by_pattern(self, pattern_key: str) -> List[Dict]:
        """패턴 기반 추출"""
        pattern = self.math_patterns.get(pattern_key, '')
        if not pattern:
            return []
        
        return self.search_text(pattern, case_sensitive=False)
    
    def extract_equations(self, page_num: int) -> List[str]:
        """
        수식 추출 (괄호로 둘러싸인 것들)
        """
        page = self.plumber_pdf.pages[page_num]
        text = page.extract_text() or ""
        
        # LaTeX 스타일 수식 패턴 (간단한 버전)
        equations = []
        
        # $(...)$ 또는 $$(...)$ 패턴
        inline_eqs = re.findall(r'\$([^$]+)\$', text)
        display_eqs = re.findall(r'\$\$([^$]+)\$\$', text)
        
        equations.extend(inline_eqs)
        equations.extend(display_eqs)
        
        # 번호 있는 수식 (1), (2) 등
        numbered_eqs = re.findall(r'\n\s*\((\d+)\)\s*([^\n]+)', text)
        
        return equations


# CLI 인터페이스
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='PDF Reader for Academic Books')
    parser.add_argument('pdf_file', help='PDF 파일 경로')
    parser.add_argument('-o', '--output', help='출력 파일 경로')
    parser.add_argument('-p', '--pages', help='페이지 범위 (예: 1-10)')
    parser.add_argument('-t', '--tables', action='store_true', help='표 추출')
    parser.add_argument('-i', '--images', help='이미지 저장 디렉토리')
    parser.add_argument('-s', '--search', help='검색 키워드')
    parser.add_argument('--math', action='store_true', help='수학 모드 활성화')
    
    args = parser.parse_args()
    
    # Reader 선택
    ReaderClass = MathPDFReader if args.math else AcademicPDFReader
    
    with ReaderClass(args.pdf_file) as reader:
        print(f"PDF 정보: {reader.get_info()}")
        
        # 페이지 범위 파싱
        if args.pages:
            start, end = map(int, args.pages.split('-'))
            start -= 1  # 0-based
        else:
            start, end = 0, None
        
        # 텍스트 추출
        if args.output:
            reader.save_text(args.output, start, end)
            print(f"텍스트 저장 완료: {args.output}")
        
        # 검색
        if args.search:
            results = reader.search_text(args.search)
            print(f"\n'{args.search}' 검색 결과: {len(results)}개")
            for r in results[:5]:  # 상위 5개만
                print(f"  페이지 {r['page']}: ...{r['context']}...")
        
        # 표 추출
        if args.tables:
            for page_num in range(start, end or len(reader.plumber_pdf.pages)):
                tables = reader.extract_tables(page_num)
                if tables:
                    print(f"\n페이지 {page_num + 1}의 표:")
                    for i, df in enumerate(tables):
                        print(f"  표 {i+1}: {df.shape}")
                        print(df.head())
        
        # 이미지 추출
        if args.images:
            paths = reader.extract_images(args.images, list(range(start, end)))
            print(f"\n{len(paths)}개 이미지 추출 완료: {args.images}")
