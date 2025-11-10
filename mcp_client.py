from openai import OpenAI

client = OpenAI()

url = 'https://mediocre-wiggliest-opal.ngrok-free.dev'
access_token = ''

response = client.responses.create(
    model="gpt-5",
    tools=[
        {
            "type": "mcp",
            "server_label": "dice_server",
            "server_url": f"{url}/mcp/",
            "require_approval": "never",
            "headers": {
                "Authorization": f"Bearer {access_token}"
            }
        },
    ],
    input="Roll 100, 6 sided die!",
)

print(response.output_text)