import ollama

response = ollama.chat (
    model = "qwen2.5:7b",
    messages = [
        {"role":"system","content":"You are a friendly teacher for kids."},
        {"role":"system","content":"What is an SSH brute-force attack? One sentence."}
    ]
    
)
print(response["message"]["content"])