import subprocess
from .registry import register_tool, require_confirmation

@register_tool(
    name="run_cmd",
    description="[DANGEROUS] Runs a command in the Windows Command Prompt. Requires confirmation. Input: command string."
)
def run_cmd(command: str) -> str:
    if not require_confirmation("SECURITY ALERT", f"AI wants to RUN COMMAND: {command}"):
        return "User denied command execution."
        
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return f"Output:\n{result.stdout}\nErrors:\n{result.stderr}"
    except Exception as e:
        return f"Failed to run command: {e}"
