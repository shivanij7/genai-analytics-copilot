# GenAI Analytics Copilot

An LLM-powered analytics assistant that converts natural language business questions into SQL,
then validates and executes against a data warehouse (Snowflake-ready).

## Features
- Natural language → SQL generation using an LLM
- SQL validation guardrails (blocks risky operations)
- Snowflake connector module (pluggable)
- Sample dataset included for local testing

## Run Locally
```bash
pip install -r requirements.txt
python app.py