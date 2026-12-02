# Verify a quotation before indexing a source

A retrieved passage can have a plausible citation even when the quoted words are missing. This exercise checks a direct quotation against its cited public page before you add the passage to a RAG corpus. It runs on Python 3.11+ and uses WebRouter's keyless extraction backends. It requires no model.

From this directory, install the example in a virtual environment:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Try a sentence from the [Python pathlib reference](https://docs.python.org/3/library/pathlib.html):

```sh
python verify_quote.py https://docs.python.org/3/library/pathlib.html \
  "This module offers classes representing filesystem paths with semantics appropriate for different operating systems."
```

The output includes the source URL and a status. Change “appropriate for different” to “identical for all” and run the command again. With the cited text present, the original returns `verified` and the edit returns `quote_not_found`.

The check sends the URL to an extraction service, so use public sources you can share. It looks for a case-sensitive substring in the extracted Markdown after folding whitespace. A reported HTTP error, a different returned URL, an empty page, or a failed extraction yields `source_unavailable`. A blank quote yields `empty_quote`.

Use `verified` to record a text match. Assess the surrounding passage separately to decide whether it supports the claim. Page revisions, Markdown formatting, and redirects can leave a genuine quote unverified.

Run the offline regression tests with `python -m unittest -v`.
