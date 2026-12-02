"""Check whether a quotation occurs in the text extracted from its cited page."""

import argparse
import json

from web_router import WebRouter, WebRouterError


def check_quote(url: str, quote: str) -> str:
    needle = " ".join(quote.split())
    if not needle:
        return "empty_quote"

    try:
        with WebRouter(use_environment=False) as router:
            response = router.extract(url, format="markdown")
    except WebRouterError:
        return "source_unavailable"

    for document in response.documents:
        if document.url != url or not document.content.strip():
            continue
        if document.status_code is not None and not 200 <= document.status_code < 300:
            continue
        if needle in " ".join(document.content.split()):
            return "verified"
        return "quote_not_found"
    return "source_unavailable"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="Public source URL to send to the extraction service")
    parser.add_argument("quote", help="Exact passage to look for")
    args = parser.parse_args()
    verdict = check_quote(args.url, args.quote)
    print(json.dumps({"url": args.url, "status": verdict}))
