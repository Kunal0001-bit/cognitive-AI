import logging
from typing import Callable, Dict, Any

logger = logging.getLogger(__name__)

# The global tool registry
TOOLS: Dict[str, Dict[str, Any]] = {}

# Callback for UI confirmation
_confirm_callback = None

def set_confirm_callback(cb: Callable[[str, str], bool]):
    """Set a UI callback for dangerous actions. Should return True (allow) or False (deny)."""
    global _confirm_callback
    _confirm_callback = cb

def require_confirmation(title: str, message: str) -> bool:
    """Prompt the user for confirmation. Uses UI callback if set, otherwise falls back to terminal input."""
    if _confirm_callback:
        return _confirm_callback(title, message)
    
    print("\n" + "="*50)
    print(f"[{title}] {message}")
    print("="*50)
    return input("Allow? (y/n): ").strip().lower() == 'y'

def register_tool(name: str, description: str):
    """
    Decorator to automatically register a tool in the global TOOLS registry.
    """
    def decorator(func: Callable):
        if name in TOOLS:
            logger.warning(f"Tool '{name}' is being overwritten in the registry.")
        
        TOOLS[name] = {
            "fn": func,
            "description": description
        }
        return func
    return decorator

def get_all_tools() -> Dict[str, Dict[str, Any]]:
    return TOOLS

def load_all_tools():
    """
    Dynamically imports all Python modules in the tools directory to trigger
    their @register_tool decorators.
    """
    import os
    import importlib
    
    tools_dir = os.path.dirname(__file__)
    for filename in os.listdir(tools_dir):
        if filename.endswith('.py') and not filename.startswith('__'):
            module_name = f"tools.{filename[:-3]}"
            try:
                importlib.import_module(module_name)
                logger.debug(f"Loaded tool module: {module_name}")
            except Exception as e:
                logger.error(f"Failed to load tool module {module_name}: {e}")
