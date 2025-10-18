from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
  model="gpt-4o",#모델 설정
  temperature=0.1,#무작위성 조절(0에 가까울수록 일관된 답변)
  messages=[
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "2022년 월드컵 우승 팀은 어디야?"}
  ]
)

print(response)

print('---')
print(response.choices[0].message.content)