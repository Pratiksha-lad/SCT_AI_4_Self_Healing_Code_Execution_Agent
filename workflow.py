from ai_agent import generate_code, fix_code
from code_executor import execute_code
from config import MAX_RETRIES


def run_workflow(prompt):

    logs = []

    logs.append("Generating Python code...")

    code = generate_code(prompt)

    for attempt in range(1, MAX_RETRIES + 1):

        logs.append(f"Execution attempt {attempt}")

        result = execute_code(code)

        if result["success"]:
            logs.append("Code executed successfully!")

            return {
                "success": True,
                "code": code,
                "output": result["output"],
                "logs": logs
            }

        logs.append("Error detected!")
        logs.append(result["error"])

        if attempt < MAX_RETRIES:
            logs.append("AI is fixing the code...")

            code = fix_code(code, result["error"])

    return {
        "success": False,
        "code": code,
        "output": "",
        "logs": logs
    }