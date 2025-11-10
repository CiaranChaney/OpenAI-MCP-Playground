# Python OpenAI Playground + MCP

This repository contains a small playground demonstrating how to run a local MCP server and interact with it from a client. It also includes a simple example of uploading and searching documents in a vector store.

## Prerequisites

- Python 3.8+ (recommended 3.10 or 3.11)
- pip (or your preferred package manager)
- ngrok (for exposing the local MCP server to the internet)
- An OpenAI API key configured in your environment if using the OpenAI SDK

## Quick start — run the MCP server and expose it with ngrok

1. Start the MCP server in a terminal (this example assumes the server listens on port 8000):

```bash
python3 mcp_server.py
```

2. In a second terminal, start ngrok to forward HTTP traffic to the MCP server:

```bash
ngrok http 8000
```

3. After ngrok starts, it prints one or more "Forwarding" URLs (for example `https://abcd1234.ngrok.io`). Copy the HTTPS forwarding URL.

4. Update `mcp_client.py` to point at the ngrok forwarding URL and to include the access token returned by the MCP server (if required by your setup). Typical places to update:

- `mcp_client.py` → set `BASE_URL` (or equivalent) to the ngrok forwarding URL
- `mcp_client.py` → set `access_token` or equivalent to the token printed by the MCP server

For example (pseudo):

```python
# mcp_client.py
BASE_URL = "https://abcd1234.ngrok.io"
ACCESS_TOKEN = "<paste-token-here>"
```

5. Run the client to exercise the MCP endpoints:

```bash
python3 mcp_client.py
```

## Vector store example (uploading and searching documents)

This repo also contains a simple example (`vector_store.py`) that demonstrates how to upload a file (for example `policies.txt`) to a vector store and run a text search.

To upload a file and run a query from the CLI:

```bash
# upload a file and run the default query
python3 vector_store.py --file policies.txt

# upload a different file and run a custom query
python3 vector_store.py -f ./docs/handbook.txt -q "What is the vacation policy?"
```

If you don't specify `--file`, the script will prompt you for a path interactively and will validate the file exists before attempting upload.

## Tips & notes

- Use a virtual environment for the project (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

- If you plan to upload many files, prefer a single vector store and add metadata (file name, checksum, chunk id, tags) for each chunk rather than creating one vector store per file. See `vector_store.py` and `search.py` for an example of how searches and uploads are handled.

- If the MCP server requires authentication, make sure `mcp_client.py` is updated with the correct token and URL before running.

## Troubleshooting

- If the client cannot reach the MCP server:
  - Confirm `mcp_server.py` is running and listening on port 8000.
  - Confirm ngrok is running and that you copied the HTTPS forwarding URL into `mcp_client.py`.
  - Check for firewall/antivirus or proxy settings that might block ngrok.

- If uploads fail:
  - Verify the file path and permissions.
  - Check SDK/API errors printed by the script for hints about authentication or rate limits.
