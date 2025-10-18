from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')

client = OpenAI(api_key=api_key)

while True:
  user_input = input("사용자: ")
  
  if user_input == "exit":
    break
  
  response = client.chat.completions.create(
    model="gpt-4o",
    temperature=0.9,
    messages=[
      {"role": "system", "content": "너는 사용자를 도와주는 상담사야."},
      {"role": "user", "content": user_input},
    ],
  )
  print("AI: " + response.choices[0].message.content)
  #choices는 OpenAI API 응답에서 모델이 생성한 답변 후보들을 담는 리스트