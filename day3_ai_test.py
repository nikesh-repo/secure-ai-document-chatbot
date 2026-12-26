
import ollama

print("===== AI MODEL TEST =====")

question = input("Ask your AI: ")

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

print("\nAI Response:")
print(response.message.content)
