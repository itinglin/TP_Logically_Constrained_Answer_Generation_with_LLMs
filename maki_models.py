import os
from openai import OpenAI

client = OpenAI(
    base_url="https://maki.uni-mannheim.de/v1",
    api_key=os.environ["MAKI_API_KEY"],
)

for model in client.models.list().data:
    print(model.id)