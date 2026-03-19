# Three Stage AI Processor Skill

This skill processes inputs through three distinct AI models for optimal results:
1. Input Analysis (Claude Haiku) - Fast understanding and classification
2. Complex Processing (Qwen3 Coder) - Heavy computation and deep analysis
3. Output Polish (Claude Sonnet) - Natural language refinement and formatting

## Usage

```
/three-stage-process [your query]
```

Example:
```
/three-stage-process Solve this differential equation: dy/dx = 2x + 3y
```

## How It Works

1. **Stage 1: Analysis**
   - Uses Claude Haiku for fast input parsing and task classification
   - Determines processing requirements and approach

2. **Stage 2: Processing** 
   - Routes to Qwen3 Coder 480B for heavy lifting
   - Performs complex calculations, coding, or deep analysis

3. **Stage 3: Polishing**
   - Uses Claude Sonnet for final output refinement
   - Ensures natural language presentation and proper formatting

## Benefits

- Optimal resource allocation (fast models for simple tasks)
- Best quality output through staged refinement
- Cost efficiency through intelligent routing
- Scalable architecture for various input types

## Models Used

- Stage 1: `anthropic/claude-haiku-4-5` (Fast analysis)
- Stage 2: `ollama-cloud/qwen3-coder:480b` (Heavy processing) 
- Stage 3: `anthropic/claude-sonnet-4-6` (Output polish)

## Requirements

- Internet connection for cloud model access
- Valid API keys for all models in configuration
- Minimum 10 seconds processing time for complex tasks

## Troubleshooting

If you encounter errors:
1. Check network connectivity
2. Verify API key validity in settings
3. Try simpler input for initial testing