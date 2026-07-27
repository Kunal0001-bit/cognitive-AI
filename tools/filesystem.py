import os
import shutil
from pathlib import Path
from .registry import register_tool, require_confirmation

@register_tool(
    name="create_folder",
    description="Creates a new directory. Input: absolute or relative path."
)
def create_folder(path: str) -> str:
    try:
        Path(path).mkdir(parents=True, exist_ok=True)
        return f"Folder created at {path}"
    except Exception as e:
        return f"Failed to create folder: {e}"

@register_tool(
    name="delete_file",
    description="[DANGEROUS] Deletes a file or folder. Requires user confirmation. Input: path to file."
)
def delete_file(path: str) -> str:
    if not os.path.exists(path):
        return "File or folder does not exist."
    
    if not require_confirmation("SECURITY ALERT", f"AI wants to DELETE: {path}"):
        return "User denied file deletion."
        
    try:
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
        return f"Deleted {path}"
    except Exception as e:
        return f"Failed to delete {path}: {e}"

@register_tool(
    name="read_file",
    description="Reads the contents of a text file. Input: file path."
)
def read_file(path: str) -> str:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Failed to read file: {e}"

@register_tool(
    name="write_file",
    description="Writes text to a file (overwrites). Input format: 'path | content'."
)
def write_file(input_str: str) -> str:
    try:
        path, content = input_str.split('|', 1)
        path = path.strip()
    except ValueError:
        return "Invalid input format. Use 'path | content'."
    
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {path}"
    except Exception as e:
        return f"Failed to write file: {e}"

@register_tool(
    name="list_directory",
    description="Lists files in a directory. Input: directory path."
)
def list_directory(path: str) -> str:
    try:
        items = os.listdir(path)
        return f"Contents of {path}:\n" + "\n".join(items)
    except Exception as e:
        return f"Failed to list directory: {e}"
