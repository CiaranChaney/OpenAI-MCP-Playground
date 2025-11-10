from openai import OpenAI

client = OpenAI()

response = client.responses.create (
    model = "gpt-5",
    tools=[{"type": "web_search"}],
    input = "What was a positive news story today?",
)

print(response.output_text)
