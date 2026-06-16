import os
import asyncio
import httpx
from dotenv import load_dotenv

# Зареждаме .env файла, ако съществува
load_dotenv()

async def test_qwen_connection():
    # 1. Вземаме настройките от средата
    api_key = os.getenv("QWEN_API_KEY")
    # Използваме модела от твоята безплатна квота
    model_name = os.getenv("QWEN_MODEL_NAME", "qwen2.5-72b-instruct") 
    base_url = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

    if not api_key:
        print("❌ Грешка: QWEN_API_KEY липсва в средата или в .env файла!")
        print("Моля, добави: QWEN_API_KEY=sk-xxxxxxxxxxxxxxx")
        return

    print(f"📡 Свързване с Qwen Cloud API...")
    print(f"🤖 Тестов модел: {model_name}")
    print(f"🔗 URL: {base_url}\n" + "-"*40)

    # 2. Подготвяме стандартния OpenAI-съвместим JSON payload
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": model_name,
        "messages": [
            {
                "role": "system", 
                "content": "You are a precise technical helper. Respond in Bulgarian."
            },
            {
                "role": "user", 
                "content": "Здравей! Провеждам бърз тест на API връзката. Потвърди, че ме чуваш."
            }
        ],
        "temperature": 0.7
    }

    # 3. Изпълняваме асинхронната заявка
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(base_url, json=payload, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                answer = data["choices"][0]["message"]["content"]
                tokens_used = data.get("usage", {})
                
                print("✅ УСПЕШНА ВРЪЗКА!")
                print(f"💬 Отговор от Qwen:\n{answer}\n")
                print("-"*40)
                print(f"📊 Изразходвани токени от Free Tier:")
                print(f"   - Входящи (Prompt): {tokens_used.get('prompt_tokens', 0)}")
                print(f"   - Изходящи (Completion): {tokens_used.get('completion_tokens', 0)}")
                print(f"   - Общо: {tokens_used.get('total_tokens', 0)}")
            else:
                print(f"❌ Грешка при заявката (Статус код: {response.status_code})")
                print(f"📝 Детайли: {response.text}")
                
    except Exception as e:
        print(f"💥 Критична грешка при комуникация: {e}")

if __name__ == "__main__":
    # Стартиране на асинхронния цикъл
    asyncio.run(test_qwen_connection())