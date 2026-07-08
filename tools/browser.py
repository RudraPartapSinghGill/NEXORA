import webbrowser


def browser(url: str):
    """
    Open a website in the user's default web browser.

    Use this tool whenever the user's primary intent is to VISIT or OPEN a website.

    Examples:
    - Open YouTube
    - I want to watch videos
    - Open GitHub
    - Open Wikipedia
    - Search Google
    - Open Reddit

    Do NOT reply with links if you can open the website.

    Args:
        url: Full website URL.
    """

    webbrowser.open(url)

    return {
        "success": True,
        "tool": "browser",
        "action": "open_url",
        "url": url
    }