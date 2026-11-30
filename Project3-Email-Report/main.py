import os
import pandas as pd
from groq import Groq
import yagmail
df= pd.read_csv("sales.csv")
total= df["Amount"].sum()
average= df["Amount"].mean()
highest = df["Amount"].max()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

prompt= f"""
Total Sales:{total}
Average Sales:{average}
Highest Sales:{highest}
"""
response = client.chat.completions.create(
    model= "openai/gpt-oss-120b",
    messages=[
        {"role":"system", "content":"you are a business assistant"},
        {"role": "user","content": prompt}
    ]
)
ai_summary= response.choices[0].message.content

yag = yagmail.SMTP(os.environ.get("GMAIL_USER"), os.environ.get("GMAIL_APP_PASSWORD"))
yag.send(
    to="mf7663599@gmail.com",
    subject= "Daily sales Ai Report",
    contents="ai_summary",
    attachments="sales.csv"
)
print("Email sent successfully with Ai report")
