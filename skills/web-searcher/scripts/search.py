#!/usr/bin/env python3
"""
Web Search CLI - OpenClaw 웹 검색 실행 스크립트

사용법:
    python search.py "검색어"
    python search.py "검색어1" "검색어2" --limit 5
    python search.py --compare "Python vs JavaScript"
"""

import sys
import os
import json
import argparse


# 상위 디렉토리의 searcher.py를 import
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from searcher import WebSearcher, search_web, search_parallel
except ImportError:
    print("오류: searcher.py를 불러올 수 없습니다.")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw 웹 검색 도구",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
예시:
    python search.py "AI 최신 트렌드"
    python search.py "Python" "FastAPI" "Docker" --limit 3
    python search.py --compare "Gemini vs GPT"
        """
    )
    
    parser.add_argument(
        "queries",
        nargs="*",
        help="검색어 (여러 개 입력 가능)"
    )
    
    parser.add_argument(
        "-l", "--limit",
        type=int,
        default=5,
        help="최대 결과 개수 (기본: 5)"
    )
    
    parser.add_argument(
        "-p", "--provider",
        choices=["gemini", "tavily", "auto"],
        default="gemini",
        help="검색 제공자 (기본: gemini)"
    )
    
    parser.add_argument(
        "-c", "--compare",
        action="store_true",
        help="Tavily vs Gemini 검색 비교 모드"
    )
    
    parser.add_argument(
        "-j", "--json",
        action="store_true",
        help="JSON 형식으로 출력"
    )
    
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="결과를 파일로 저장"
    )
    
    args = parser.parse_args()
    
    # 검색어 확인
    if not args.queries and not args.compare:
        parser.print_help()
        sys.exit(1)
    
    searcher = WebSearcher(provider=args.provider)
    
    # 비교 모드
    if args.compare:
        if len(args.queries) != 1:
            print("비교 모드에서는 검색어를 하나만 입력하세요.")
            sys.exit(1)
        
        print(f"🔍 비교 검색: {args.queries[0]}")
        print("-" * 60)
        
        comparison = searcher.compare_providers(args.queries[0])
        
        if args.json:
            print(json.dumps(comparison, indent=2, ensure_ascii=False))
        else:
            print("\n📊 비교 결과:")
            print(f"\nGemini 결과: {comparison.get('gemini', {}).get('count', 0)}개")
            if 'results' in comparison.get('gemini', {}):
                for r in comparison['gemini']['results'][:2]:
                    print(f"  - {r}")
            
            print(f"\nTavily 결과: {comparison.get('tavily', {}).get('count', 0)}개")
            if 'results' in comparison.get('tavily', {}):
                for r in comparison['tavily']['results'][:2]:
                    print(f"  - {r}")
            elif 'error' in comparison.get('tavily', {}):
                print(f"  ⚠️ {comparison['tavily']['error']}")
            
            print(f"\n💡 추천: {comparison['comparison']['recommendation']}")
        
        sys.exit(0)
    
    # 단일/다중 검색
    queries = args.queries
    
    if len(queries) == 1:
        # 단일 검색
        query = queries[0]
        print(f"🔍 검색: {query}")
        print("-" * 60)
        
        try:
            result = searcher.search_and_summarize(query, limit=args.limit)
            
            if args.json:
                # JSON 출력
                results = searcher.search(query, limit=args.limit)
                output = {
                    "query": query,
                    "count": len(results),
                    "results": [
                        {"title": r.title, "url": r.url, "content": r.content}
                        for r in results
                    ]
                }
                print(json.dumps(output, indent=2, ensure_ascii=False))
            else:
                print(result)
            
            # 파일 저장
            if args.output:
                with open(args.output, "w", encoding="utf-8") as f:
                    f.write(result)
                print(f"\n💾 결과 저장됨: {args.output}")
                
        except Exception as e:
            print(f"❌ 검색 실패: {e}")
            sys.exit(1)
    
    else:
        # 병렬 검색
        print(f"🔍 병렬 검색: {len(queries)}개 쿼리")
        print("-" * 60)
        
        try:
            results = search_parallel(queries, limit=args.limit)
            
            if args.json:
                output = {
                    "queries": queries,
                    "results": {
                        q: lines.split("\n") 
                        for q, lines in results.items()
                    }
                }
                print(json.dumps(output, indent=2, ensure_ascii=False))
            else:
                for query, result in results.items():
                    print(f"\n【{query}】")
                    print(result)
                    print()
            
            # 파일 저장
            if args.output:
                with open(args.output, "w", encoding="utf-8") as f:
                    for query, result in results.items():
                        f.write(f"\n## {query}\n\n{result}\n\n")
                print(f"\n💾 결과 저장됨: {args.output}")
                
        except Exception as e:
            print(f"❌ 검색 실패: {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
