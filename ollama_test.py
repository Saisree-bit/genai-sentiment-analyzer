
import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "Explain Generative AI in 2 simple sentences."
        }
    ]
)

print(response["message"]["content"])
