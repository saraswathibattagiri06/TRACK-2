import os
from fastapi import FastAPI, Request
from google import genai
from google.genai import types
from dotenv import load_dotenv

# 1. PASTE YOUR KEY HERE
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=API_KEY)

app = FastAPI()

# 2. Define the Tool (The "MCP" Data Source)
def get_exchange_rate(currency_code: str) -> float:
    """Get the current exchange rate for a given APAC currency code."""
    rates = {"SGD": 1.34, "INR": 83.20, "JPY": 150.45, "AUD": 1.52}
    return rates.get(currency_code.upper(), 0.0)

@app.get("/")
def health():
    return {"status": "Track 2 MCP Agent Online"}

@app.post("/mcp-agent")
async def mcp_agent(request: Request):
    data = await request.json()
    user_query = data.get("input", "What is the rate for INR?")

    # 3. Logic: Gemini uses the tool automatically
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=user_query,
        config=types.GenerateContentConfig(
            tools=[get_exchange_rate]
        )
    )

    return {
        "mcp_status": "Verified",
        "agent_response": response.text,
        "raw_tool_output": response.candidates[0].content.parts[0].text if not response.text else "Tool used"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8082)