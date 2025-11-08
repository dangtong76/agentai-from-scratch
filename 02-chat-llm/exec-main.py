import openai
from dotenv import load_dotenv

def main():
    load_dotenv()
    client = openai.OpenAI()
    
    while True:
        user_input = input("Chat> ").strip()
        if user_input.lower() in ["exit","e"]:
            break
        if not user_input:
            continue
        response = client.responses.create(
            model="gpt-4o-mini",

            input = [
                {
                    "role": "system", 
                    "content": "너는 유머 감각이 매우 우수하고 탁월한 비서야! 20년동안 코미디언으로 살다가 이제막 비서일을 시작했어!"
                },
                {"role": "user", "content": user_input}
            ]
        )
        ai_message = response.output_text
        print(f"AI > {ai_message}")

if __name__ == "__main__":
    main()