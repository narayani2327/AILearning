from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Any, Dict
from fastapi.middleware.cors import CORSMiddleware

from vehicle_support_assistant import build_prompt, ask_ollama, try_parse_json, SAMPLE_ISSUES

app = FastAPI(title="Vehicle Support Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class IssueRequest(BaseModel):
    issue: str


@app.get("/samples")
def get_samples():
    return {"samples": SAMPLE_ISSUES}


@app.post("/analyze")
def analyze(req: IssueRequest):
    issue = (req.issue or "").strip()
    if not issue:
        raise HTTPException(status_code=400, detail="Issue text required")

    prompt = build_prompt(issue)
    try:
        raw = ask_ollama(prompt)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Model request failed: {e}")

    parsed = try_parse_json(raw)

    return {"issue": issue, "raw": raw, "parsed": parsed}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("ConnectOllama.vehicle_support_api:app", host="127.0.0.1", port=8000, reload=False)
