from groq import Groq
client = Groq(api_key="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")
sys_prompt="""generate a anti hallunication prompt for the things there is no sure answers
for example:
“If unsure, say: I don’t know.”
“Respond only using verifiable facts.” 
"""
user=input("Enter prompt:")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role":"system","content":sys_prompt},
        {"role": "user", "content": user}
    ]
)

print("\n sys o/p:")
print(response.choices[0].message.content)
