import webbrowser


def browser(url: str):
    """
    Open a website in the user's default browser.

    Args:
        url: Website URL.
    """

    webbrowser.open(url)

    return "Browser opened successfully."