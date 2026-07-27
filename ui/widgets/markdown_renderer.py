import markdown

class MarkdownRenderer:
    @staticmethod
    def render(text: str) -> str:
        # Convert markdown to HTML with code highlighting extensions
        # Requires 'markdown' and 'pygments' packages
        try:
            html = markdown.markdown(text, extensions=['fenced_code', 'codehilite', 'tables'])
            
            # Basic CSS for code highlighting inject
            css = """
            <style>
            .codehilite { background: #000000; padding: 10px; border-radius: 5px; font-family: monospace; }
            code { background: #000000; padding: 2px 4px; border-radius: 3px; font-family: monospace; }
            </style>
            """
            return css + html
        except Exception as e:
            # Fallback if markdown parsing fails
            return f"<p>{text.replace(chr(10), '<br>')}</p>"
