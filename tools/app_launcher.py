import os
import subprocess
from .registry import register_tool

# Common default paths for typical Windows apps
COMMON_APPS = {
    "chrome": [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ],
    "vscode": [
        os.path.expandvars(r"%LocalAppData%\Programs\Microsoft VS Code\Code.exe"),
        r"C:\Program Files\Microsoft VS Code\Code.exe"
    ],
    "discord": [
        os.path.expandvars(r"%LocalAppData%\Discord\Update.exe --processStart Discord.exe"),
    ],
    "steam": [
        r"C:\Program Files (x86)\Steam\steam.exe"
    ],
    "spotify": [
        os.path.expandvars(r"%AppData%\Spotify\Spotify.exe")
    ],
    "calculator": ["calc.exe"],
    "paint": ["mspaint.exe"],
    "notepad": ["notepad.exe"],
    "file explorer": ["explorer.exe"],
    "command prompt": ["cmd.exe"],
    "powershell": ["powershell.exe"],
    "task manager": ["taskmgr.exe"],
    "settings": ["start ms-settings:"],
    "telegram": [
        os.path.expandvars(r"%AppData%\Telegram Desktop\Telegram.exe")
    ]
}

@register_tool(
    name="open_application",
    description="Opens a local desktop application (e.g., 'chrome', 'vscode', 'notepad'). Input: name of the app."
)
def open_application(app_name: str) -> str:
    app_name = app_name.lower().strip()
    
    if app_name not in COMMON_APPS:
        # Fallback to just trying to run it by name
        try:
            subprocess.Popen(app_name, shell=True)
            return f"Attempted to launch '{app_name}' via shell."
        except Exception as e:
            return f"App '{app_name}' is not in the recognized list, and shell launch failed: {e}"

    paths = COMMON_APPS[app_name]
    for path in paths:
        if path.startswith("start "): # URI scheme
            try:
                os.system(path)
                return f"Successfully opened {app_name}."
            except Exception as e:
                pass
        elif " " in path and "--" in path: # special args like Discord
            try:
                subprocess.Popen(path, shell=True)
                return f"Successfully opened {app_name}."
            except:
                pass
        else:
            if os.path.exists(path) or app_name in ["calculator", "paint", "notepad", "file explorer", "command prompt", "powershell", "task manager"]:
                try:
                    subprocess.Popen(path, shell=False)
                    return f"Successfully opened {app_name}."
                except Exception as e:
                    return f"Found {app_name} at {path} but failed to open: {e}"
    
    return f"Could not find the executable for {app_name}. It might not be installed in the default location."
