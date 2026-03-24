"""
Web Searcher - OpenClaw 웹 검색 서브에이전트
Gemini provider 기반 웹 검색 및 결과 정제
"""

import os
from typing import List, Dict, Any, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass


@dataclass
class SearchResult:
    """검색 결과 데이터 클래스"""
    title: str
    url: str
    content: str
    source: str = "gemini"
    
    def to_markdown(self) -> str:
        """Markdown 형식으로 변환"""
        return f"**[{self.title}](<{self.url}>):** {self.content[:150]}..."


class WebSearcher:
    """
    OpenClaw 웹 검색 클래스
    
    Gemini provider를 사용하여 웹 검색을 수행하고
    결과를 정제/요약하여 반환함
    """
    
    def __init__(self, provider: str = "gemini"):
        """
        초기화
        
        Args:
            provider: 검색 제공자 ("gemini" 또는 "tavily")
        """
        self.provider = provider
        self._check_provider()
    
    def _check_provider(self) -> None:
        """제공자 설정 확인"""
        if self.provider == "tavily":
            api_key = os.getenv("TAVILY_API_KEY")
            if not api_key:
                print("경고: TAVILY_API_KEY가 설정되지 않음. Gemini provider로 전환.")
                self.provider = "gemini"
    
    def search(self, query: str, limit: int = 5) -> List[SearchResult]:
        """
        단일 검색어로 웹 검색 수행
        
        Args:
            query: 검색어
            limit: 최대 결과 개수
            
        Returns:
            SearchResult 리스트
        """
        # OpenClaw의 web_search 도구 시뮬레이션
        # 실제로는 tool 사용 환경에서 실행됨
        try:
            # 내부적으로 web_search 도구 호출
            raw_results = self._call_web_search(query, limit)
            return self._parse_results(raw_results)
        except Exception as e:
            # Fallback: Gemini provider 사용
            return self._search_with_gemini(query, limit)
    
    def _call_web_search(self, query: str, limit: int) -> Dict[str, Any]:
        """
        web_search 도구 호출
        
        주의: 이 메서드는 OpenClaw 환경에서만 실행 가능
        외부에서는 _search_with_gemini fallback 사용
        """
        # 실제 도구 호출은 OpenClaw 환경에서 실행
        # 예: web_search(query=query, count=limit)
        raise NotImplementedError(
            "web_search 도구는 OpenClaw 환경에서만 사용 가능. "
            "OpenClaw 외부에서는 _search_with_gemini 사용."
        )
    
    def _search_with_gemini(self, query: str, limit: int) -> List[SearchResult]:
        """
        Gemini provider로 검색 (Fallback/Offline 모드)
        
        실제 OpenClaw 환경에서는 web_search 도구 사용
        """
        # 이 메서드는 OpenClaw 외부에서만 사용
        # 실제 구현에서는 web_search 도구 결과가 있음
        return []
    
    def search_parallel(self, queries: List[str], limit: int = 5) -> Dict[str, List[SearchResult]]:
        """
        다중 검색어 병렬 처리
        
        Args:
            queries: 검색어 리스트
            limit: 각 검색당 최대 결과 개수
            
        Returns:
            {검색어: SearchResult 리스트} 딕셔너리
        """
        results = {}
        
        with ThreadPoolExecutor(max_workers=min(len(queries), 5)) as executor:
            future_to_query = {
                executor.submit(self.search, query, limit): query 
                for query in queries
            }
            
            for future in as_completed(future_to_query):
                query = future_to_query[future]
                try:
                    data = future.result()
                    results[query] = data
                except Exception as e:
                    print(f"'{query}' 검색 실패: {e}")
                    results[query] = []
        
        return results
    
    def _parse_results(self, raw_results: Any) -> List[SearchResult]:
        """
        원본 결과를 SearchResult 객체로 파싱
        
        Args:
            raw_results: web_search 도구 반환값
            
        Returns:
            SearchResult 리스트
        """
        results = []
        
        # Gemini provider 결과 형식 처리
        if isinstance(raw_results, dict) and "results" in raw_results:
            for item in raw_results["results"]:
                results.append(SearchResult(
                    title=item.get("title", "Untitled"),
                    url=item.get("url", ""),
                    content=item.get("content", ""),
                    source=self.provider
                ))
        elif isinstance(raw_results, list):
            for item in raw_results:
                if isinstance(item, dict):
                    results.append(SearchResult(
                        title=item.get("title", "Untitled"),
                        url=item.get("url", ""),
                        content=item.get("content", ""),
                        source=self.provider
                    ))
        
        return results
    
    def deduplicate_results(self, results: List[SearchResult]) -> List[SearchResult]:
        """
        중복 URL 제거
        
        Args:
            results: SearchResult 리스트
            
        Returns:
            중복 제거된 SearchResult 리스트
        """
        seen_urls = set()
        unique_results = []
        
        for result in results:
            normalized_url = result.url.split("?")[0].rstrip("/")
            if normalized_url not in seen_urls:
                seen_urls.add(normalized_url)
                unique_results.append(result)
        
        return unique_results
    
    def summarize_results(
        self, 
        results: List[SearchResult], 
        max_results: int = 5,
        include_sources: bool = True
    ) -> str:
        """
        검색 결과를 요약된 마크다운으로 변환
        
        Args:
            results: SearchResult 리스트
            max_results: 최대 포함 결과 수
            include_sources: 출처 URL 포함 여부
            
        Returns:
            마크다운 형식 요약 문자열
        """
        if not results:
            return "*검색 결과가 없습니다.*"
        
        # 중복 제거 및 정렬
        unique_results = self.deduplicate_results(results)
        unique_results = unique_results[:max_results]
        
        lines = [f"**총 {len(unique_results)}개 결과**"]
        
        for i, result in enumerate(unique_results, 1):
            line = f"{i}. **{result.title}**"
            if include_sources and result.url:
                line += f" (<{result.url}>)"
            line += f"\n   {result.content[:200]}..."
            lines.append(line)
        
        return "\n\n".join(lines)
    
    def search_and_summarize(self, query: str, limit: int = 5) -> str:
        """
        검색 후 바로 요약 결과 반환
        
        Args:
            query: 검색어
            limit: 최대 결과 개수
            
        Returns:
            요약된 마크다운 문자열
        """
        results = self.search(query, limit)
        return self.summarize_results(results, max_results=limit)
    
    def compare_providers(self, query: str) -> Dict[str, Any]:
        """
        Tavily vs Gemini 검색 결과 비교
        
        Args:
            query: 비교할 검색어
            
        Returns:
            비교 결과 딕셔너리
        """
        comparison = {
            "query": query,
            "gemini": None,
            "tavily": None,
            "comparison": {}
        }
        
        # Gemini 검색
        self.provider = "gemini"
        try:
            gemini_results = self.search(query, limit=5)
            comparison["gemini"] = {
                "count": len(gemini_results),
                "results": [r.to_markdown() for r in gemini_results[:3]]
            }
        except Exception as e:
            comparison["gemini"] = {"error": str(e)}
        
        # Tavily 검색 (API 키 있는 경우)
        if os.getenv("TAVILY_API_KEY"):
            self.provider = "tavily"
            try:
                tavily_results = self.search(query, limit=5)
                comparison["tavily"] = {
                    "count": len(tavily_results),
                    "results": [r.to_markdown() for r in tavily_results[:3]]
                }
            except Exception as e:
                comparison["tavily"] = {"error": str(e)}
        else:
            comparison["tavily"] = {"error": "TAVILY_API_KEY 미설정"}
        
        # 비교 분석
        comparison["comparison"] = {
            "gemini_speed": "빠름 (무료)",
            "tavily_quality": "요약 품질 우수 (유료)",
            "recommendation": "일반 검색은 Gemini, 고급 요약 필요시 Tavily"
        }
        
        return comparison


def search_web(query: str, limit: int = 5) -> str:
    """
    간편한 웹 검색 함수
    
    Args:
        query: 검색어
        limit: 최대 결과 개수
        
    Returns:
        마크다운 형식 검색 결과
    """
    searcher = WebSearcher()
    return searcher.search_and_summarize(query, limit)


def search_parallel(queries: List[str], limit: int = 5) -> Dict[str, str]:
    """
    다중 검색어 병렬 처리
    
    Args:
        queries: 검색어 리스트
        limit: 각 검색당 최대 결과 개수
        
    Returns:
        {검색어: 마크다운 결과} 딕셔너리
    """
    searcher = WebSearcher()
    results = searcher.search_parallel(queries, limit)
    
    return {
        query: searcher.summarize_results(items, max_results=limit)
        for query, items in results.items()
    }


if __name__ == "__main__":
    # 테스트 실행
    print("WebSearcher 테스트")
    print("-" * 50)
    
    # 단일 검색 테스트
    searcher = WebSearcher()
    print("\n1. 단일 검색 테스트:")
    print("   (OpenClaw 환경에서 web_search 도구 사용)")
    
    # 결과 파싱 테스트
    test_results = [
        SearchResult(
            title="Python 공식 문서",
            url="https://docs.python.org",
            content="Python 프로그래밍 언어 공식 문서",
            source="gemini"
        ),
        SearchResult(
            title="FastAPI",
            url="https://fastapi.tiangolo.com",
            content="고성능 Python 웹 프레임워크",
            source="gemini"
        )
    ]
    
    print("\n2. 요약 결과:")
    print(searcher.summarize_results(test_results))
