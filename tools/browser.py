import webbrowser
import urllib.parse
from .registry import register_tool

@register_tool(
    name="open_url",
    description="Opens a given URL in the default browser. Input: the full URL string."
)
def open_url(url: str) -> str:
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url
    webbrowser.open(url)
    return f"Opened URL: {url}"

@register_tool(
    name="web_search",
    description="Searches a specific platform. Input format: 'platform | query'. Supported platforms: google, youtube, github, stackoverflow, chatgpt, reddit, linkedin."
)
def web_search(input_str: str) -> str:
    try:
        platform, query = [x.strip() for x in input_str.split('|', 1)]
    except ValueError:
        return "Invalid input format. Use 'platform | query'."

    platform = platform.lower()
    encoded_query = urllib.parse.quote(query)

    urls = {
        "google": f"https://www.google.com/search?q={encoded_query}",
        "youtube": f"https://www.youtube.com/results?search_query={encoded_query}",
        "github": f"https://github.com/search?q={encoded_query}",
        "stackoverflow": f"https://stackoverflow.com/search?q={encoded_query}",
        "chatgpt": f"https://chatgpt.com/?q={encoded_query}",
        "reddit": f"https://www.reddit.com/search/?q={encoded_query}",
        "linkedin": f"https://www.linkedin.com/search/results/all/?keywords={encoded_query}"
    }

    if platform in urls:
        webbrowser.open(urls[platform])
        return f"Searched {platform} for '{query}'."
    else:
        # Fallback to Google
        webbrowser.open(urls["google"])
        return f"Platform '{platform}' not explicitly supported, performed a Google search instead."
