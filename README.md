# AI Automation From Scratch

A hands-on learning journey through AI automation, built level by level.

## Curriculum

| Level | Topic | Status |
|-------|-------|--------|
| 1 | LLM Fundamentals | ✅ Complete |
| 2 | Prompt Engineering | ✅ Complete |
| 3 | APIs & Integrations | ⬜ Up next |
| 4 | RAG & Vector Databases | ⬜ |
| 5 | AI Agents & Tool Use | ⬜ |
| 6 | Multi-Agent Systems | ⬜ |
| 7 | LLMOps & Production | ⬜ |

## Project Structure

```
├── 01_hello_ai.py          # First API call
├── 02_parameters.py        # temperature, max_tokens, system prompt
├── 03_conversation.py      # Conversation history
├── 04_chat_loop.py         # Interactive chat loop
├── 05_streaming.py         # Streaming responses
├── 06_zero_few_shot.py     # Zero-shot vs Few-shot prompting
├── 07_chain_of_thought.py  # Step-by-step reasoning
├── 08_output_format.py     # Forcing JSON output
├── 09_prompt_template.py   # Reusable prompt templates
```

## Setup

1. Clone the repo
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install groq python-dotenv
   ```
4. Create a `.env` file:
   ```
   GROQ_API_KEY=your_key_here
   ```
5. Run any file:
   ```bash
   python3 01_hello_ai.py
   ```

## Stack

- **Python** 3.9.6
- **Groq API** — free tier
- **Model** — llama-3.3-70b-versatile
