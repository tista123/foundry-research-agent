import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse


ALLOWED_HOSTS = {
    "arxiv.org",
    "en.wikipedia.org",
    "news.ycombinator.com"
}


def fetch_content(url: str) -> str:

    parsed = urlparse(url)

    if (
        parsed.scheme != "https"
        or parsed.hostname not in ALLOWED_HOSTS
        or parsed.username
        or parsed.password
        or parsed.port not in (None, 443)
    ):
        return ""

    try:
        response = requests.get(
            url,
            timeout=15,
            allow_redirects=False,
            headers={
                "User-Agent": "PersonalResearchAgent/1.0"
            }
        )

        if response.status_code != 200:
            return ""

        if "text/html" not in response.headers.get(
            "Content-Type", ""
        ):
            return ""

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for element in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header"
        ]):
            element.decompose()

        main_content = (
            soup.find("article")
            or soup.find("main")
            or soup.body
            or soup
        )

        text = main_content.get_text(
            separator="\n",
            strip=True
        )

        return text[:30000]

    except (requests.RequestException, ValueError) as error:
        print(f"Unable to read source: {error}")
        return ""