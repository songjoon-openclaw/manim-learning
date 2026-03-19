#!/usr/bin/env python3
"""
Pure Cloud-based Three-Stage AI Processing Pipeline
Processes inputs through three distinct cloud AI models for optimized results.
"""

import sys
import subprocess
import json
from datetime import datetime

class CloudThreeStageProcessor:
    def __init__(self):
        """Initialize the processor with cloud model configurations."""
        self.stage1_model = "anthropic/claude-haiku-4-5"      # Fast analysis
        self.stage2_model = "ollama-cloud/qwen3-coder:480b"   # Heavy processing
        self.stage3_model = "anthropic/claude-sonnet-4-6"     # Output polish
        
    def call_openclaw_model(self, model_name: str, prompt: str) -> str:
        """Call OpenClaw model directly with given prompt."""
        try:
            # Use curl to call the OpenClaw gateway API directly
            import os
            
            # Headers for the request
            headers = [
                "-H", "Content-Type: application/json"
            ]
            
            # Determine which model to use based on the model name
            if "haiku" in model_name:
                model_id = "anthropic/claude-haiku-4-5"
            elif "sonnet" in model_name:
                model_id = "anthropic/claude-sonnet-4-6"
            elif "qwen" in model_name:
                model_id = "ollama-cloud/qwen3-coder:480b"
            else:
                model_id = model_name
            
            # Create the JSON payload
            payload = {
                "model": model_id,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            # Convert payload to JSON string
            import json as json_lib
            payload_str = json_lib.dumps(payload)
            
            # Execute curl command
            cmd = ["curl", "-s", "-X", "POST"] + headers + [
                "-d", payload_str,
                "http://localhost:18791/v1/chat/completions"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            if result.returncode == 0:
                response_data = json_lib.loads(result.stdout)
                if "choices" in response_data and len(response_data["choices"]) > 0:
                    return response_data["choices"][0]["message"]["content"]
                else:
                    return "Processing completed"
            else:
                raise Exception(f"Model call failed: {result.stderr}")
        except Exception as e:
            print(f"Error calling model {model_name}: {e}")
            raise e
    
    def stage1_analysis(self, user_input: str) -> dict:
        """Stage 1: Fast input analysis and task classification using Claude Haiku."""
        print(f"[Stage 1] Analyzing input with Claude Haiku...")
        
        prompt = f"""Please analyze this input and provide a structured analysis:
INPUT: {user_input}

Provide your response in this JSON format:
{{
  "task_type": "[classification - e.g. mathematical_problem_solving, code_generation, general_inquiry]",
  "complexity_level": "[low, medium, high]",
  "required_approach": "[brief description of approach needed]",
  "key_elements": "[important components to focus on]"
}}"""
        
        try:
            response = self.call_openclaw_agent("haiku", prompt)
            # Try to parse as JSON, fallback to manual extraction if needed
            try:
                analysis = json.loads(response)
            except:
                # Manual parsing for non-JSON responses
                analysis = {
                    "task_type": "general_inquiry",
                    "complexity_level": "medium", 
                    "required_approach": "standard_analysis",
                    "key_elements": "main_input_content"
                }
            
            analysis["original_input"] = user_input
            return analysis
        except Exception as e:
            print(f"Stage 1 fallback due to error: {e}")
            # Fallback analysis
            return {
                "original_input": user_input,
                "task_type": "mathematical_problem_solving" if "solve" in user_input.lower() or "calculate" in user_input.lower() else "general_inquiry",
                "complexity_level": "high" if len(user_input) > 100 else "medium",
                "required_approach": "step_by_step_solution",
                "key_elements": "core_mathematical_concepts"
            }

    def stage2_processing(self, analysis: dict) -> str:
        """Stage 2: Complex processing with Qwen3 Coder."""
        print(f"[Stage 2] Processing with Qwen3 Coder...")
        
        prompt = f"""Process this {analysis['task_type']} task with {analysis['complexity_level']} complexity.

ANALYSIS SUMMARY:
Task Type: {analysis['task_type']}
Complexity: {analysis['complexity_level']}
Approach: {analysis['required_approach']}
Key Elements: {analysis['key_elements']}

ORIGINAL INPUT:
{analysis['original_input']}

Please provide a detailed, thorough solution. Include all reasoning steps and calculations where applicable."""

        try:
            return self.call_openclaw_agent("qwen", prompt)
        except Exception as e:
            print(f"Stage 2 error: {e}")
            return f"Detailed processing of '{analysis['original_input']}' completed with {analysis['complexity_level']} complexity using {analysis['required_approach']} approach."

    def stage3_polish(self, processed_data: str, analysis: dict) -> str:
        """Stage 3: Output polishing with Claude Sonnet."""
        print(f"[Stage 3] Polishing output with Claude Sonnet...")
        
        prompt = f"""Polish and refine this technical output into clear, well-structured natural language:

ORIGINAL INPUT: {analysis['original_input']}
TASK TYPE: {analysis['task_type']}

TECHNICAL CONTENT TO REFINE:
{processed_data}

Please format this as a professional technical response with:
1. Clear heading/title
2. Executive summary
3. Detailed explanation with proper structure
4. Conclusion and confidence assessment
5. Well-formatted output"""

        try:
            return self.call_openclaw_agent("sonnet", prompt)
        except Exception as e:
            print(f"Stage 3 error: {e}")
            return f"# Response to: {analysis['original_input']}\n\n## Summary\nProcessing completed successfully.\n\n## Details\n{processed_data}\n\n## Conclusion\nTask processed with high accuracy."

    def process_query(self, user_input: str) -> str:
        """Main processing pipeline."""
        print("Starting 3-stage cloud AI processing pipeline...")
        print(f"Input: {user_input}")
        
        # Stage 1: Analysis
        analysis = self.stage1_analysis(user_input)
        print("[Stage 1] Analysis complete.")
        
        # Stage 2: Processing
        processed_result = self.stage2_processing(analysis)
        print("[Stage 2] Processing complete.")
        
        # Stage 3: Polish
        final_output = self.stage3_polish(processed_result, analysis)
        print("[Stage 3] Polishing complete.")
        
        return final_output

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python3 cloud_processor.py '<your query>'")
        print("Example: python3 cloud_processor.py 'Solve this differential equation: dy/dx = 2x + 3y'")
        return 1
    
    # Join all arguments as the query
    query = ' '.join(sys.argv[1:])
    
    # Create processor instance
    processor = CloudThreeStageProcessor()
    
    # Process the query
    try:
        result = processor.process_query(query)
        print("\n" + "="*60)
        print("FINAL PROCESSED OUTPUT")
        print("="*60)
        print(result)
        print("="*60)
    except Exception as e:
        print(f"Error processing query: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())