import webbrowser
import urllib.parse
from .registry import register_tool, require_confirmation

@register_tool(
    name="generate_email_draft",
    description="Generates an email draft and opens it in the default browser's mail client (or Gmail web) for review. Input format: 'to | subject | body'"
)
def generate_email_draft(input_str: str) -> str:
    try:
        to, subject, body = [x.strip() for x in input_str.split('|', 2)]
    except ValueError:
        return "Invalid input format. Use 'to | subject | body'."
    
    # Opens default mail client
    mailto_url = f"mailto:{to}?subject={urllib.parse.quote(subject)}&body={urllib.parse.quote(body)}"
    webbrowser.open(mailto_url)
    return f"Opened email draft to {to}."

@register_tool(
    name="send_email_api",
    description="[DANGEROUS] Sends an email automatically via Gmail API. Requires explicit user confirmation. Input format: 'to | subject | body'"
)
def send_email_api(input_str: str) -> str:
    try:
        to, subject, body = [x.strip() for x in input_str.split('|', 2)]
    except ValueError:
        return "Invalid input format. Use 'to | subject | body'."
    
    if not require_confirmation("SECURITY ALERT", f"AI wants to send an email.\nTo: {to}\nSubject: {subject}"):
        return "User denied sending the email."
        
    # Implementation for actual Gmail API would go here.
    # Requires google-api-python-client, credentials.json, token.json.
    return "Simulated sending email via Gmail API (Requires 'credentials.json' OAuth setup for actual sending)."
