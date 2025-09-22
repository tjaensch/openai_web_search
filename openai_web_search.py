from openai import OpenAI
client = OpenAI()

response = client.responses.create(
    model="gpt-5-nano",
    tools=[{"type": "web_search"}],
    input="What did English language local newspaper across Asia publish about climate and environment in the last week? Please respond with bullet points, title of the article, date and source link."
)

print(response.output_text)