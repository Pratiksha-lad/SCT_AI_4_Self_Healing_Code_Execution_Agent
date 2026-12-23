# Self-Healing Code Execution Agent

## Project Overview
The Self-Healing Code Execution Agent is an AI-powered Python application that automatically generates Python code, executes it, detects errors, and attempts to repair faulty code using an AI model.

The project demonstrates how Artificial Intelligence can improve the coding process through automated error detection and correction.

## Features
- AI-powered Python code generation
- Automatic error detection
- AI-based code correction
- Automatic code re-execution
- Execution logs and status tracking
- Interactive Streamlit web interface
- Restricted Python code interpreter

## Technologies Used
- Python 3.12
- Groq API
- Streamlit
- Python-dotenv

## Project Structure
```text
SCT_AI_4_Self_Healing_Code_Execution_Agent/
│
├── ai_agent.py
├── app.py
├── code_executor.py
├── config.py
├── workflow.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works
1. The user enters a Python coding prompt.
2. The AI generates Python code.
3. The restricted interpreter executes the generated code.
4. If an error occurs, the system detects it.
5. The AI attempts to correct the code.
6. The corrected code is executed again.
7. The application displays the output and execution logs.

## Installation and Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and configure your Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

5. Run the application:

```bash
python -m streamlit run app.py
```

## Note
This project uses a restricted Python interpreter that supports a limited subset of Python syntax. It is an educational prototype, not a secure sandbox for arbitrary code.

## Developed As
SkillCraft Technology – AI/ML Internship  
**Task 04: Self-Healing Code Execution Agent**