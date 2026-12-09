# Agent with Floo MCP - Deploy and Manage a Web App in Production

This project shows how an agent connects to a remote MCP server and uses it to ship real software, instead of only calling local tools.

- [Floo](https://getfloo.com) is used as the remote MCP server: it runs agents' web apps in production, with hosting, Postgres, sign-in for people and agents, scheduled jobs, file storage, secrets, and logs.
- The Python `mcp` package is the MCP client, connecting over Streamable HTTP.
- No local MCP server to run: Floo is hosted, so the client just needs a URL and an API key.

Floo - build and run production web apps with your agent: hosting, Postgres, auth, scheduled jobs and storage, managed through MCP.

Docs: https://getfloo.com/docs/guides/mcp

---

## Setup and installations

**Get a Floo API Key**:

- Sign up at [getfloo.com](https://getfloo.com) and create an API key.
- Store it in the `.env` file:

```
FLOO_KEY="..."
```

**Install Dependencies**:
   Ensure you have Python 3.11 or later installed.
   ```bash
   pip install mcp python-dotenv
   ```

---

## Run the project

Run the agent script:

```bash
python main.py
```

The script in `main.py`:

1. Connects to the Floo remote MCP server at `https://api.getfloo.com/mcp` over Streamable HTTP, sending `Authorization: Bearer $FLOO_KEY` (OAuth is also supported by the server).
2. Lists the tools the server exposes (40 tools, including `list_orgs`, `list_apps`, `create_app`, `plan_deploy`, `list_deploys`, `get_logs`, and `set_env_var`).
3. Calls `list_orgs` and `list_apps` to inspect the account.
4. With `--create-app <name>` it also calls `create_app` and `plan_deploy`, so the same flow can deploy and manage a small web app:

```bash
python main.py --create-app my-first-app
```

You can also point any other MCP client at the same server, for example in a client's `mcpServers` config:

```json
{
  "mcpServers": {
      "floo": {
          "url": "https://api.getfloo.com/mcp",
          "headers": {
              "Authorization": "Bearer ${FLOO_KEY}"
          }
      }
  }
}
```

Done! Your agent can now create, deploy, and inspect production web apps through Floo, and check on them afterwards with `list_deploys` and `get_logs`.

---

## 📬 Stay Updated with Our Newsletter!
**Get a FREE Data Science eBook** 📖 with 150+ essential lessons in Data Science when you subscribe to our newsletter! Stay in the loop with the latest tutorials, insights, and exclusive resources. [Subscribe now!](https://join.dailydoseofds.com)

[![Daily Dose of Data Science Newsletter](https://github.com/patchy631/ai-engineering/blob/main/resources/join_ddods.png)](https://join.dailydoseofds.com)

---

## Contribution

Contributions are welcome! Please fork the repository and submit a pull request with your improvements.
