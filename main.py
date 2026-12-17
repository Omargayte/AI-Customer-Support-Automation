import os
import csv
import json
from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Customer Support Automation Webhook")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

class CustomerTicket(BaseModel):
    customer_name: str
    email: str
    message: str

def log_ticket_to_csv(data: dict):
    file_exists = os.path.isfile("tickets_log.csv")
    with open("tickets_log.csv", mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=data.keys())
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)

@app.post("/webhook/support")
async def handle_support_ticket(ticket: CustomerTicket):
    prompt = f"""
    You are an expert AI customer support agent. Analyze the following customer inquiry and return a valid JSON object only, with no extra text:
    Customer Name: {ticket.customer_name}
    Message: {ticket.message}

    Required JSON keys:
    - "category": Classify into one of ("Sales", "Technical Support", "Billing", "Complaint", "General Inquiry")
    - "priority": Classify urgency into ("High", "Medium", "Low")
    - "suggested_reply": A polite, empathetic, and professional customer support response in English ready to send.
    """
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        ai_result = json.loads(response.choices[0].message.content)

        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "customer_name": ticket.customer_name,
            "email": ticket.email,
            "message": ticket.message,
            "category": ai_result.get("category", "Uncategorized"),
            "priority": ai_result.get("priority", "Low"),
            "suggested_reply": ai_result.get("suggested_reply", "")
        }
        log_ticket_to_csv(record)

        return {"status": "success", "ticket_analysis": record}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
