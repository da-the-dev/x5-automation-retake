# import asyncio

# import openai


# llm = openai.AsyncOpenAI(
#     base_url='http://localhost:11434/v1',
#     api_key='ollama',
# )

# async def main():
#     # Call the API with guided_json in extra_body
#     response = await llm.chat.completions.create(
#         model="qwen3:8b",
#         messages=[
#             {"role": "system", "content": "Reply with JSON only. No prose."},
#             {"role": "user", "content": "Produce an array of 0/1 numbers, length 5."},
#         ],
#         temperature=0,
#         response_format={"type": "json_object"},
#     )
    
#     # Extract response and parse scores
#     response_text = response.choices[0].message.content
#         # scores = list(map(int, json.loads(response_text)))
        
#     print(response_text)

# asyncio.run(main())

import asyncio, json
from openai import AsyncOpenAI

llm = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

async def main():
    r = await llm.chat.completions.create(
        model="qwen3:8b",  # replace with a model you've pulled
        messages=[
            {"role":"system","content":"Reply with only a JSON object {\"labels\": [0,1]}"},
            {"role":"user","content":"Return exactly {\"labels\":[1,0,1]} for testing."}
        ],
        temperature=0,
        response_format={"type":"json_object"},
    )
    print(r.choices[0].message.content)

asyncio.run(main())
