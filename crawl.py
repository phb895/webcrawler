from urllib.parse import urlsplit


def normalize_url(input_url: str) -> str:
    try:
        if not isinstance(input_url, str):
            raise TypeError("Not a valid URL")

        parsed_url = urlsplit(input_url)
        return f"{parsed_url.netloc}{parsed_url.path}"


    except Exception as e:
        return e
