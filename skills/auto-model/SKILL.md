# Auto Model Selection Skill

This skill analyzes task descriptions and recommends the most suitable AI model based on keywords and complexity.

## Usage

```
/auto-model [task description]
```

Example:
```
/auto-model Write a Python function to calculate fibonacci sequence
```

## Features

- **Coding tasks** → Qwen3 Coder 480B (`qwen`)
- **Complex analysis** → Claude Opus 4.6 (`opus`) 
- **Math problems** → GPT 5.1 Codex (`GPT`)
- **Simple queries** → Claude Haiku 4.5 (`haiku`)
- **General tasks** → Claude Sonnet 4.6 (`sonnet`)

## Model Selection Logic

The skill uses pattern matching with priority levels:
1. Coding-related keywords take highest priority
2. Complex/research tasks get Opus
3. Math-related tasks get GPT
4. Simple/basic tasks get Haiku
5. All others default to Sonnet

## Requirements

- Python 3.x
- Task description in natural language

## How It Works

1. Parse task description
2. Match keywords against predefined rules
3. Select model with highest priority match
4. Return model alias and switch command