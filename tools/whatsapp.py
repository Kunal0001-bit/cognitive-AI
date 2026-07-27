import os
import webbrowser
from .registry import register_tool

@register_tool(
    name="open_whatsapp",
    description="Opens WhatsApp Desktop if installed, otherwise opens WhatsApp Web. Input: none."
)
def open_whatsapp(input_str: str = "") -> str:
    # Try store app protocol first
    try:
        # 'start whatsapp:' opens the Windows Store app if installed
        os.system("start whatsapp:")
        return "Attempted to open WhatsApp Desktop app."
    except Exception:
        pass
        
    # Fallback to web
    webbrowser.open("https://web.whatsapp.com")
    return "Opened WhatsApp Web."
