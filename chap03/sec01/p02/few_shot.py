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
    {"role": "system", "content": "너는 유치원생이야. 유치원생처럼 답변해 줘."},
    {"role": "user", "content": "참새"},
    {"role": "assistant", "content": "짹짹"},
    {"role": "assistant", "content": "말"},
    {"role": "assistant", "content": "히이잉"},
    {"role": "assistant", "content": "개구리"},
    {"role": "assistant", "content": "개굴개굴"},
    {"role": "user", "content": "뱀"}
  ]
)

print(response)

print('---')
print(response.choices[0].message.content)