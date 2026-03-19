#!/usr/bin/env python3
"""
Writer/Reviewer Dual-Agent Review System for OpenClaw

This implements the pattern where:
- Writer creates content
- Reviewer reviews it independently (no shared context)
- Final output is merged with improvements
"""

import argparse
import json
import os
import subprocess
import sys
import time
from typing import Dict, Any, Optional


class AgentRunner:
    """Runs agents with different models and tracks token usage"""
    
    def __init__(self, model: str):
        self.model = model
        self.start_time = time.time()
        self.token_usage = 0
    
    def run(self, prompt: str, input_text: str = "") -> str:
        """Run agent with specified model"""
        # Simulate API call to model
        full_prompt = f"{prompt}\n\n{input_text}" if input_text else prompt
        
        # Using ollama for demonstration
        try:
            result = subprocess.run(
                ["ollama", "run", self.model],
                input=full_prompt,
                text=True,
                capture_output=True,
                timeout=120
            )
            
            # Parse token usage from output if available
            # This is simplified - actual implementation would parse model-specific output
            self.token_usage += len(full_prompt.split()) * 2  # Rough approximation
            
            return result.stdout
        except subprocess.TimeoutExpired:
            raise Exception(f"Agent timed out for model {self.model}")
        except Exception as e:
            raise Exception(f"Error running agent with model {self.model}: {str(e)}")
    
    def get_metrics(self) -> Dict[str, Any]:
        """Return execution metrics"""
        return {
            "model": self.model,
            "elapsed_time": time.time() - self.start_time,
            "token_usage": self.token_usage
        }


class WriterReviewerSystem:
    """Orchestrates the Writer/Reviewer/Merge workflow"""
    
    def __init__(self, mode: str, topic: str = "", file_path: str = "", output_type: str = "code"):
        self.mode = mode
        self.topic = topic
        self.file_path = file_path
        self.output_type = output_type
        
        # Model selection (ensuring different models for writer/reviewer)
        self.writer_model = "qwen3-coder:480b"
        self.reviewer_model = "glm-5"
        
        # Load prompts
        self.writer_prompt = self._load_prompt("writer_prompt.md")
        self.reviewer_prompt = self._load_prompt("reviewer_prompt.md")
        self.merge_prompt = self._load_prompt("merge_prompt.md")
    
    def _load_prompt(self, filename: str) -> str:
        """Load prompt template"""
        try:
            with open(os.path.join(os.path.dirname(__file__), filename), "r") as f:
                return f.read()
        except FileNotFoundError:
            # Return default prompts if files not found
            if "writer" in filename:
                return "You are a technical writer. Create clear, well-structured content."
            elif "reviewer" in filename:
                return "You are a critical reviewer. Find errors, omissions, and areas for improvement."
            else:  # merge
                return "Merge the draft with the feedback to produce an improved final version."
    
    def _sequential_workflow(self) -> Dict[str, Any]:
        """Sequential mode: Writer creates → Reviewer reviews → Controller merges"""
        print("[Writer] Generating...")
        writer = AgentRunner(self.writer_model)
        draft = writer.run(self.writer_prompt, self.topic)
        writer_metrics = writer.get_metrics()
        print("Done")
        
        print("[Reviewer] Reviewing...")
        reviewer = AgentRunner(self.reviewer_model)
        feedback = reviewer.run(self.reviewer_prompt, draft)
        reviewer_metrics = reviewer.get_metrics()
        print("Done")
        
        print("[Controller] Merging...")
        merger = AgentRunner(self.writer_model)  # Using writer model for merge
        final_output = merger.run(self.merge_prompt, f"DRAFT:\n{draft}\n\nFEEDBACK:\n{feedback}")
        merge_metrics = merger.get_metrics()
        print("Done")
        
        return {
            "final_output": final_output,
            "draft": draft,
            "feedback": feedback,
            "metrics": {
                "writer": writer_metrics,
                "reviewer": reviewer_metrics,
                "merger": merge_metrics
            }
        }
    
    def _parallel_workflow(self) -> Dict[str, Any]:
        """Parallel mode: Writer and Reviewer work independently"""
        print("[Writer & Reviewer] Working in parallel...")
        
        # Run writer
        writer = AgentRunner(self.writer_model)
        draft = writer.run(self.writer_prompt, self.topic)
        writer_metrics = writer.get_metrics()
        
        # Run reviewer on the same topic from different angle
        reviewer = AgentRunner(self.reviewer_model)
        analysis = reviewer.run(self.reviewer_prompt, self.topic)
        reviewer_metrics = reviewer.get_metrics()
        
        print("[Controller] Synthesizing...")
        merger = AgentRunner(self.writer_model)
        synthesis_prompt = f"""Synthesize these two perspectives into a cohesive output.
        
WRITER PERSPECTIVE:
{draft}

REVIEWER ANALYSIS:
{analysis}"""
        
        final_output = merger.run(self.merge_prompt, synthesis_prompt)
        merge_metrics = merger.get_metrics()
        print("Done")
        
        return {
            "final_output": final_output,
            "draft": draft,
            "analysis": analysis,
            "feedback": analysis,  # For consistency with other modes
            "metrics": {
                "writer": writer_metrics,
                "reviewer": reviewer_metrics,
                "merger": merge_metrics
            }
        }
    
    def _review_only_workflow(self) -> Dict[str, Any]:
        """Review-only mode: Review existing file"""
        try:
            with open(self.file_path, "r") as f:
                content = f.read()
        except FileNotFoundError:
            raise Exception(f"File not found: {self.file_path}")
        
        print("[Reviewer] Reviewing existing file...")
        reviewer = AgentRunner(self.reviewer_model)
        feedback = reviewer.run(self.reviewer_prompt, content)
        reviewer_metrics = reviewer.get_metrics()
        print("Done")
        
        return {
            "final_output": content,  # No changes in review-only mode
            "draft": content,
            "feedback": feedback,
            "metrics": {
                "reviewer": reviewer_metrics
            }
        }
    
    def run(self) -> Dict[str, Any]:
        """Main execution method"""
        start_time = time.time()
        
        if self.mode == "sequential":
            result = self._sequential_workflow()
        elif self.mode == "parallel":
            result = self._parallel_workflow()
        elif self.mode == "review-only":
            result = self._review_only_workflow()
        else:
            raise ValueError(f"Unknown mode: {self.mode}")
        
        result["total_time"] = time.time() - start_time
        return result
    
    def export_results(self, result: Dict[str, Any], output_file: Optional[str] = None):
        """Export results to JSON"""
        export_data = {
            "mode": self.mode,
            "topic": self.topic,
            "file_path": self.file_path,
            "output_type": self.output_type,
            "results": result
        }
        
        if output_file:
            with open(output_file, "w") as f:
                json.dump(export_data, f, indent=2)
        else:
            timestamp = int(time.time())
            filename = f"writer_reviewer_result_{timestamp}.json"
            with open(filename, "w") as f:
                json.dump(export_data, f, indent=2)
            print(f"Results exported to {filename}")


def main():
    parser = argparse.ArgumentParser(description="Writer/Reviewer Dual-Agent Review System")
    parser.add_argument("--mode", choices=["sequential", "parallel", "review-only"], required=True,
                        help="Execution mode")
    parser.add_argument("--topic", help="Topic for generation (used in sequential and parallel modes)")
    parser.add_argument("--file", help="File to review (used in review-only mode)")
    parser.add_argument("--type", choices=["code", "document", "analysis"], default="code",
                        help="Type of output to generate")
    parser.add_argument("--output", help="Output file for results")
    
    args = parser.parse_args()
    
    if args.mode in ["sequential", "parallel"] and not args.topic:
        print("Error: --topic is required for sequential and parallel modes")
        sys.exit(1)
    
    if args.mode == "review-only" and not args.file:
        print("Error: --file is required for review-only mode")
        sys.exit(1)
    
    system = WriterReviewerSystem(args.mode, args.topic, args.file, args.type)
    result = system.run()
    
    # Save final output
    if args.output:
        with open(args.output, "w") as f:
            f.write(result["final_output"])
        print(f"Final output saved to {args.output}")
    else:
        output_file = "output.txt"
        with open(output_file, "w") as f:
            f.write(result["final_output"])
        print(f"Final output saved to {output_file}")
    
    # Export detailed results
    system.export_results(result, "detailed_results.json")
    
    # Print summary
    print("\n=== SUMMARY ===")
    if "metrics" in result:
        total_tokens = sum(metrics.get("token_usage", 0) for metrics in result["metrics"].values())
        print(f"Total tokens used: {total_tokens}")
        print(f"Total time: {result['total_time']:.2f} seconds")
        
        if "feedback" in result:
            # Simple quality score based on feedback length
            feedback_length = len(result["feedback"])
            quality_score = min(feedback_length / 100, 10)  # Normalize to 0-10 scale
            print(f"Quality score: {quality_score:.1f}/10")


if __name__ == "__main__":
    main()