#!/usr/bin/env python3
"""
모델 자동 전환 스크립트
작업 내용에 따라 적절한 AI 모델을 자동 선택함
"""

import re
import sys

def select_model_for_task(task_description):
    """
    작업 설명에 따라 적절한 모델 선택
    
    Args:
        task_description (str): 작업 설명 텍스트
        
    Returns:
        str: 선택된 모델 별칭
    """
    
    # 작업 유형별 키워드 매핑
    rules = [
        # 코딩 관련 작업 - Qwen3 Coder (최우선)
        {
            "keywords": ["coding", "program", "python", "javascript", "code", 
                        "function", "algorithm", "debug", "implementation",
                        "script", "开发", "コード", "コーディング"],
            "model": "qwen",
            "priority": 10
        },
        
        # 복잡한 분석/연구 작업 - Claude Opus
        {
            "keywords": ["complex", "difficult", "analyze", "research", "deep",
                        "advanced", "investigate", "comprehensive", "thorough",
                        "detailed", "extensive", "intricate", "sophisticated"],
            "model": "opus",
            "priority": 9
        },
        
        # 수학 관련 작업 - GPT Codex
        {
            "keywords": ["math", "equation", "formula", "theorem", "proof",
                        "calculus", "algebra", "geometry", "數学", "수학"],
            "model": "GPT",
            "priority": 8
        },
        
        # 간단한 응답 - Claude Haiku
        {
            "keywords": ["simple", "quick", "fast", "short", "basic", "간단",
                        "빠르", "짧", "기본"],
            "model": "haiku",
            "priority": 7
        },
        
        # 기본 - Claude Sonnet
        {
            "keywords": [""],
            "model": "sonnet",
            "priority": 1
        }
    ]
    
    task_lower = task_description.lower()
    
    # 가장 높은 우선순위의 매칭된 규칙 찾기
    selected_model = "sonnet"  # 기본값
    highest_priority = 0
    
    for rule in rules:
        for keyword in rule["keywords"]:
            if keyword in task_lower:
                if rule["priority"] > highest_priority:
                    highest_priority = rule["priority"]
                    selected_model = rule["model"]
                    break
    
    return selected_model

def main():
    """메인 함수"""
    if len(sys.argv) < 2:
        print("사용법: python3 model_auto_switch.py <작업_설명>")
        return
    
    task_description = " ".join(sys.argv[1:])
    model = select_model_for_task(task_description)
    
    print(f"선택된 모델: {model}")
    print(f"모델 전환 명령어: /model {model}")

if __name__ == "__main__":
    main()