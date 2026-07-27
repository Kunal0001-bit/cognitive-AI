import json
from pathlib import Path
from .registry import register_tool
from config import DATA_DIR

@register_tool(
    name="save_n8n_workflow",
    description="Saves an n8n workflow JSON string to a file in the data directory. Input format: 'filename.json | {json_content}'"
)
def save_n8n_workflow(input_str: str) -> str:
    try:
        parts = input_str.split('|', 1)
        if len(parts) != 2:
            raise ValueError
        filename, content = [x.strip() for x in parts]
    except ValueError:
        return "Invalid input format. Use 'filename.json | {json_content}'."
    
    filepath = Path(DATA_DIR) / filename
    try:
        # validate json
        parsed = json.loads(content)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(parsed, f, indent=2)
        return f"Successfully saved n8n workflow to {filepath}"
    except json.JSONDecodeError as e:
        return f"Failed to save: Invalid JSON provided. Error: {e}"
    except Exception as e:
        return f"Failed to save workflow: {e}"
