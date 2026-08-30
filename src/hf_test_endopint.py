import os
import requests
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("HF_TOKEN")
url = os.getenv("BASE_URL")


#####
# Models capable of text generation: https://huggingface.co/docs/inference-providers/tasks/text-generation
#####

# client = InferenceClient(base_url=url, token=api_key)
# prompt = "<s>[INST] Summarize the importance of edge AI in three bullet points. [/INST]"
# response = client.text_generation(prompt, max_new_tokens=150)
# print(response)


# def query(payload):
# 	headers = {
# 		"Accept" : "application/json",
# 		"Authorization": "Bearer " + os.environ["HF_TOKEN"],
# 		"Content-Type": "application/json"
# 	}
# 	response = requests.post(
# 		url,
# 		headers=headers,
# 		json=payload
# 	)
# 	return response.json()

# output = query({
# 	"inputs": "Summarize the importance of edge AI in three bullet points.",
# 	"parameters": {
# 		"max_new_tokens": 100
# 	}
# }) 
# print(output)


###
# Models capable of chat completion
# see https://huggingface.co/docs/inference-providers/tasks/chat-completion
###
client = OpenAI(base_url=url, api_key=api_key)

resp = client.chat.completions.create(
	model="tgi",  # HF endpoints accept "tgi" as the model name
    messages=[
        {"role": "user", "content": "Summarize the importance of edge AI in three bullet points."}
    ],
    max_tokens=500,
)

print(resp.choices[0].message.content)
