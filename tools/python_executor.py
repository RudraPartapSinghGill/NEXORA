from pathlib import Path
import subprocess


def python_executor(code: str):
    """
    Execute Python code and return its output.

    Use this tool whenever the user's request REQUIRES Python
    execution to complete correctly.

    Examples:
    - calculations
    - loops
    - algorithms
    - data processing
    - simulations

    Do NOT use this tool when the user only asks to:
    - write Python code
    - explain Python code
    - review Python code

    Args:
        code: Python code to execute.
    """

    # Execute generated Python code inside the sandbox directory.

    sandbox = Path("sandbox")
    sandbox.mkdir(exist_ok=True)

    temp_file = sandbox / "temp.py"

    temp_file.write_text(code, encoding="utf-8")

    try:
        result = subprocess.run(
            ["python", str(temp_file)],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            return {
                "success": True,
                "stdout": result.stdout
            }

        return {
            "success": False,
            "error": result.stderr
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }