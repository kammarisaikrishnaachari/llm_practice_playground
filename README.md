# LLM Prompt Engineering Playground

A local Streamlit application for learning and experimenting with LLM prompting techniques using Ollama.

## Features

- Predefined examples for zero-shot, one-shot, few-shot, role-based, contextual, instruction-based, constraint-based, JSON, RAG-style, dynamic templates, prompt security, evaluation, task decomposition, reasoning workflows, and prompt chaining.
- Custom Practice: enter your own request, select a prompting technique, and transform the request into that style.
- Prompt inspection: view system prompts, user prompts, model responses, model name, temperature, and execution latency.
- Multi-call tracing for prompt chaining, task decomposition, and prompt evaluation.
- Shared Ollama client in `llm_client.py`.

## Requirements

- Python 3.10 or newer
- Ollama installed and running locally
- The `qwen3.5:4b` model pulled in Ollama

## Setup on macOS

Open Terminal and go to the folder containing this README:

```bash
cd LLM_Prompting
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
ollama pull qwen3.5:4b
```

Make sure the Ollama service is running. If it is not already running, start it in another terminal:

```bash
ollama serve
```

Then launch the app:

```bash
streamlit run main.py
```

Streamlit will print a local URL, usually `http://localhost:8501`.

## Project structure

```text
LLM_Prompting/
├── main.py
├── llm_client.py
├── custom_practice.py
├── zero_shot.py
├── one_shot.py
├── few_shot.py
├── role_based.py
├── contextual.py
├── instruction_constraint.py
├── json_prompting.py
├── rag_prompting.py
├── dynamic_prompt_templates.py
├── prompt_security.py
├── prompt_evaluation.py
├── task_decomposition.py
├── reasoning_workflows.py
├── prompt_chaining.py
├── requirements.txt
└── README.md
```
## Screenshots 
<img width="2932" height="1604" alt="image" src="https://github.com/user-attachments/assets/9f94edb3-dc4d-4abc-b1af-f4a20f7fcced" />

## Notes and limitations

- The RAG-Based predefined demo uses a small keyword-matched in-memory policy collection. The Custom Practice RAG-style option uses context pasted by the user. Neither is a production vector-database RAG pipeline.
- The custom prompt transformer is an LLM-assisted teaching feature. Always inspect the transformed prompt before using it in a real application.
- Prompt-security phrase checks are a basic educational demonstration, not a complete security boundary.
- Model outputs and evaluation scores depend on the local model. The project does not ship an Ollama model.
- The app records prompt and response traces in memory for the current execution only. It does not persist them to disk.
