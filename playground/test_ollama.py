from ollama import chat

response = chat(
    model="llama3.2",
    messages=[
        {
            "role":"user",
            "content":"Explain leave policy of my company"
        }
    ]
)
print (response["message"]["content"])