import unittest
from unittest.mock import patch

from web_router import WebRouterError
from web_router.types import ExtractedDocument, ExtractResponse

from verify_quote import check_quote


class CheckQuoteTests(unittest.TestCase):
    url = "https://example.org/reference"

    def setUp(self):
        patcher = patch("verify_quote.WebRouter", autospec=True)
        self.router_type = self.enterContext(patcher)
        self.extract = self.router_type.return_value.__enter__.return_value.extract

    def set_document(self, content, **fields):
        document = ExtractedDocument(url=self.url, content=content, **fields)
        self.extract.return_value = ExtractResponse(provider="fixture", documents=[document])

    def test_verbatim_passage_across_a_line_break(self):
        self.set_document("The first line\ncontinues here.")
        self.assertEqual(check_quote(self.url, "first line continues"), "verified")
        self.router_type.assert_called_once_with(use_environment=False)
        self.extract.assert_called_once_with(self.url, format="markdown")

    def test_altered_quote(self):
        self.set_document("The value is five.")
        self.assertEqual(check_quote(self.url, "The value is six."), "quote_not_found")

    def test_missing_quote_skips_extraction(self):
        self.assertEqual(check_quote(self.url, " \n"), "empty_quote")
        self.router_type.assert_not_called()

    def test_missing_page_or_empty_body(self):
        self.set_document("Page missing", status_code=404)
        self.assertEqual(check_quote(self.url, "Page missing"), "source_unavailable")
        self.set_document(" \n")
        self.assertEqual(check_quote(self.url, "example"), "source_unavailable")
        self.extract.side_effect = WebRouterError("fixture unavailable")
        self.assertEqual(check_quote(self.url, "example"), "source_unavailable")

    def test_other_source_cannot_verify_quote(self):
        self.extract.return_value = ExtractResponse(
            provider="fixture",
            documents=[ExtractedDocument(url="https://example.org/other", content="claim")],
        )
        self.assertEqual(check_quote(self.url, "claim"), "source_unavailable")


if __name__ == "__main__":
    unittest.main()
