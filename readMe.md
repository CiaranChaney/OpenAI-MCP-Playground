# Python Open AI playground + MCP

# MCP
To run the mcp you will need to start up ngrok to allow OpenAI access.

Run python3 mcp_server.py in 1 terminal. - Starts the mcp server on port 8000

Update access_token in mcp_client.py to token output.

Then 
Run ngrok http 8000 in another terminal.

Updated mcp_client.py url to "Forwarding" output from this command.

