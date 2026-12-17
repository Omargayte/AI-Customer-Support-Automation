# AI Customer Support Automation

An automated customer support webhook system built with **FastAPI**, **OpenRouter (LLM)**, and **n8n**. It receives customer support inquiries, classifies them by category and priority, generates suggested replies, and logs all tickets to a CSV file.

## Features
- **FastAPI Backend (`main.py`):** Exposes a `/webhook/support` endpoint to process incoming customer tickets.
- **AI Classification & Replies:** Uses OpenRouter API to categorize tickets, assign priority levels, and draft helpful responses.
- **n8n Workflow (`n8n_workflow.json`):** Ready-to-import workflow connecting a Webhook trigger to the FastAPI backend via HTTP Request.
- **CSV Logging (`tickets_log.csv`):** Automatically saves incoming tickets and timestamps for tracking.

## Project Structure
- `main.py` — FastAPI server and OpenRouter AI integration.
- `n8n_workflow.json` — Exported n8n workflow configuration.
- `test_webhook.py` — Python script to test the webhook locally.
- `requirements.txt` — Python dependencies.
- `tickets_log.csv` — Sample log of processed support tickets.

## Setup & Usage

### 1. Clone the Repository
```bash
git clone [https://github.com/Omargayte/AI-Customer-Support-Automation.git](https://github.com/Omargayte/AI-Customer-Support-Automation.git)
cd AI-Customer-Support-Automation
