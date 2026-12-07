# Build an Upgrade-Brief Agent with WebRouter

This project shows how to build an agent that researches a library upgrade (**Tiptap v2 → v3**) and writes a cited checklist a coding agent can work from. It uses [WebRouter](https://github.com/Nimbleway/webrouter), an open-source web context layer for AI agents built by Nimble, to search, read pages and research GitHub issues through one interface, and writes the brief with **GLM-5.3 Flash**, an open-weight model, through OpenRouter. The full workflow, from finding the docs to scoring the brief and testing fallback and budgets, is in a single Jupyter notebook, saved with the outputs of a real run.

WebRouter is an open-source project built by Nimble. Nimble is one of several providers it supports, and Nimble also offers a separate managed version. This project uses only the open-source package.

---

## Setup and installations

**Get API Keys**:

- [Nimble](https://www.nimbleway.com/): needed for search, extract and research. Store it as `NIMBLE_API_KEY` in a `.env` file.
- [OpenRouter](https://openrouter.ai/keys): needed to write the brief with `z-ai/glm-5.3-flash`. Store it as `OPENROUTER_API_KEY` in a `.env` file.

Refer to the `.env.example` file for the structure of the file. The fallback test uses Jina Reader, which needs no key.

**Install Dependencies**:

Ensure you have Python 3.12 or later installed.

```bash
uv sync
```

Select the above Python virtual environment as the kernel in the notebook.

**Run the notebook**:

Open and run `upgrade-brief-agent.ipynb` end-to-end. The notebook covers:

1. Searching for the migration guide, changelog and release notes
2. Reading the pages as Markdown and saving each with its source, vendor and cost
3. Researching GitHub issues for breaking changes the guide misses, under a budget
4. Writing the cited upgrade brief with GLM-5.3 Flash
5. A run report with each call's vendor, cost and cost source
6. Scoring the brief against breaking changes we already knew
7. A simulated vendor outage, where WebRouter falls back to Jina Reader
8. A research run with a budget that is too tight

Each run writes its pages, brief, run report and spend log to `runs/notebook/`.

---

## Next steps

1. **Run it** with your own keys, or point it at your own upgrade by changing `SEARCHES`, `RESEARCH_QUERY` and `KNOWN_CHANGES` in the notebook.
2. **Star [WebRouter](https://github.com/Nimbleway/webrouter)** on GitHub if it's useful.
3. **Share what you built**, or where you got stuck, in the [WebRouter Discord]().

---

## 📬 Stay Updated with Our Newsletter!

**Get a FREE Data Science eBook** 📖 with 150+ essential lessons in Data Science when you subscribe to our newsletter! Stay in the loop with the latest tutorials, insights, and exclusive resources. [Subscribe now!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Contribution

Contributions are welcome! Please fork the repository and submit a pull request with your improvements.
