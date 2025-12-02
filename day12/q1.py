from groq import Groq

client = Groq(api_key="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")

system_prompt="""according to the role selected by the user generate the response appropriatley"""
role=input("enter the role:")
while role in ['Teacher','Student','Strict mentor','Programmer']:

    ques=input("what u want to ask:")
    if ques.lower() == "exit":
        print("system: Goodbye! Have a great day 👋")
        break
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role":"system","content":system_prompt},
            {"role": "user", "content":ques}
        ]
    )

    print("\nExplanation:")
    print(response.choices[0].message.content)
