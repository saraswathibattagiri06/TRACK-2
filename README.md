@'
# Track 2: MCP-Enabled AI Agent (APAC Financial Data)

## 🎯 Problem Statement
Static AI models suffer from a "knowledge cutoff," making them unreliable for tasks requiring real-time, structured data. This project implements a **Grounded AI Agent** using the **Model Context Protocol (MCP)** to bridge the gap between LLM reasoning and live data silos, ensuring 100% factual accuracy in financial queries.

## ✨ Key Features
- **Autonomous Tool-Calling:** Gemini 1.5 Flash automatically detects when a user asks for currency data and triggers the MCP tool.
- **Grounded Responses:** Eliminates hallucinations by forcing the agent to fetch verified facts before generating a reply.
- **Security-First:** Utilizes `.env` management and `.gitignore` to protect sensitive API credentials.
- **Scalable Architecture:** Lightweight FastAPI backend ready for integration with any APAC-specific business API.

## 🛠️ Tech Stack
- **Model:** Gemini 1.5 Flash
- **Protocol:** Model Context Protocol (MCP) / Function Calling
- **Framework:** FastAPI & Uvicorn
- **SDK:** Google GenAI (ADK Compliant)
- **Language:** Python 3.10+
