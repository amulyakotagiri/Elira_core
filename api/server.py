from __future__ import annotations
from kernel.research_assist import enrich_with_research

import sys
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

sys.path.insert(0, r"C:\Users\amuly\Downloads\Elira_core")

from api.middleware import TrafficControlMiddleware
from kernel.kernel import Kernel
from kernel.security import SecurityError
from kernel.tenant import PLAN_LIMITS, TenantManager

REGISTERED_AGENTS = [
    "technical_engineer",
    "creative_director",
    "personal_agent",
    "personal_finance_agent",
    "corporate_finance_agent",
    "strategy_agent",
    "marketing_agent",
    "sales_agent",
    "planning_agent",
    "research_agent",
]

kernel: Optional[Kernel] = None
tenant_manager = TenantManager()


@asynccontextmanager
async def lifespan(app: FastAPI):
    global kernel
    kernel = Kernel()
    kernel.start()
    yield
    if kernel is not None:
        kernel.stop()



_CASUAL_PHRASES = {
    "hi", "hey", "hello", "yo", "sup", "hola", "namaste",
    "hey can we talk", "can we talk", "let's talk", "lets talk",
    "are you there", "good morning", "good evening", "good afternoon",
    "how are you", "what's up", "whats up",
}

def _is_casual_chat(prompt: str) -> bool:
    cleaned = prompt.strip().lower().rstrip("?!.,")
    if cleaned in _CASUAL_PHRASES:
        return True
    words = cleaned.split()
    return len(words) <= 4 and any(w in {"hi", "hey", "hello", "talk"} for w in words)

app = FastAPI(
    title="ELIRA SaaS API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrafficControlMiddleware,
    max_requests=30,
    window_seconds=60,
)


class RunRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=4000)
    agent_sequence: Optional[list[str]] = Field(default=None, max_length=3)
    image_data: Optional[str] = Field(default=None)  # base64 data URL from UI paste/upload


class StepResponse(BaseModel):
    agent_name: str
    output: str


class RunResponse(BaseModel):
    user_id: str
    query: str
    steps: list[StepResponse]
    final_output: str


@app.get("/health")
def health():
    if kernel is None:
        raise HTTPException(status_code=503, detail="Kernel not initialized.")
    return kernel.info()


@app.get("/agents")
def list_agents():
    if kernel is None:
        raise HTTPException(status_code=503, detail="Kernel not initialized.")
    return {
        "agents": [
            {
                "name": name,
                "active": kernel.agent_manager.get(name) is not None,
            }
            for name in REGISTERED_AGENTS
        ]
    }


@app.get("/quota")
def get_quota(
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
    x_user_plan: str = Header(default="free", alias="X-User-Plan"),
):
    tenant = tenant_manager.get_context(x_user_id, plan=x_user_plan)
    limits = PLAN_LIMITS[tenant.plan]
    return {
        "user_id": tenant.user_id,
        "plan": tenant.plan,
        "used_today": tenant.daily_count,
        "daily_limit": limits["daily_requests"],
        "max_chain_steps": limits["max_chain_steps"],
        "workspace": str(tenant.workspace),
    }


@app.get("/history")
def get_history(
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
    limit: int = 20,
):
    return {
        "user_id": x_user_id,
        "history": tenant_manager.storage.get_history(x_user_id, limit=limit),
    }



GREETINGS = {
    "hi", "hii", "hiii", "hey", "heyy", "heyyy", "hello", "hola", "yo", "sup",
    "good morning", "good afternoon", "good evening", "how are you", "whats up", "what's up"
}

def is_greeting(text: str) -> bool:
    cleaned = text.lower().strip(" !.,?~")
    return cleaned in GREETINGS

@app.post("/run", response_model=RunResponse)
def run_orchestrator(
    body: RunRequest,
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
    x_user_plan: str = Header(default="free", alias="X-User-Plan"),
):
    if kernel is None:
        raise HTTPException(status_code=503, detail="Kernel not initialized.")

    try:
        # Reply warmly and directly as ELIRA for casual greetings (don't route to specialist agents)
        if not body.agent_sequence and (_is_casual_chat(body.prompt) or is_greeting(body.prompt)):
            return {
                "query": body.prompt,
                "final_output": "Hey! Of course ? I'm right here. What would you like to talk about or work on?",
                "steps": [{"agent_name": "orchestrator", "output": "Direct reply"}],
            }
        requested_steps = len(body.agent_sequence) if body.agent_sequence else 1
        tenant = tenant_manager.check_and_increment_quota(
            x_user_id, plan=x_user_plan, requested_steps=requested_steps
        )
        target = body.agent_sequence[0] if body.agent_sequence else "auto"
        enriched_prompt = enrich_with_research(kernel, body.prompt, target)
        res = kernel.orchestrator.run(
            enriched_prompt,
            agent_sequence=body.agent_sequence,
            image_data=body.image_data,
        )
        steps_payload = [
            {"agent_name": s.agent_name, "output": s.output}
            for s in res.steps
        ]
        tenant_manager.storage.log_run(
            user_id=tenant.user_id,
            query=body.prompt,
            steps=steps_payload,
            final_output=res.final_output,
        )
        return RunResponse(
            user_id=tenant.user_id,
            query=body.prompt,
            steps=[
                StepResponse(agent_name=s.agent_name, output=s.output)
                for s in res.steps
            ],
            final_output=res.final_output,
        )
    except SecurityError as exc:
        raise HTTPException(status_code=403, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


class ChatRequest(BaseModel):
    agent_id: str = Field(..., min_length=1, max_length=64)
    message: str = Field(..., min_length=1, max_length=4000)
    session_id: str = Field(default="default", min_length=1, max_length=80)


@app.get("/chat/{agent_id}")
def get_chat_thread(
    agent_id: str,
    session_id: str = "default",
    limit: int = 50,
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
):
    if agent_id not in REGISTERED_AGENTS:
        raise HTTPException(status_code=404, detail=f"Unknown agent: {agent_id}")
    messages = tenant_manager.storage.get_chat_messages(
        user_id=x_user_id,
        agent_id=agent_id,
        session_id=session_id,
        limit=limit,
    )
    return {
        "user_id": x_user_id,
        "agent_id": agent_id,
        "session_id": session_id,
        "messages": messages,
    }


@app.delete("/chat/{agent_id}")
def clear_chat_thread(
    agent_id: str,
    session_id: str = "default",
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
):
    if agent_id not in REGISTERED_AGENTS:
        raise HTTPException(status_code=404, detail=f"Unknown agent: {agent_id}")
    tenant_manager.storage.clear_chat_messages(
        user_id=x_user_id,
        agent_id=agent_id,
        session_id=session_id,
    )
    return {"status": "cleared", "agent_id": agent_id, "session_id": session_id}


@app.post("/chat")
def chat_with_agent(
    body: ChatRequest,
    x_user_id: str = Header(default="demo_user", alias="X-User-ID"),
    x_user_plan: str = Header(default="free", alias="X-User-Plan"),
):
    if kernel is None:
        raise HTTPException(status_code=503, detail="Kernel not initialized.")
    if body.agent_id not in REGISTERED_AGENTS:
        raise HTTPException(status_code=404, detail=f"Unknown agent: {body.agent_id}")

    try:
        tenant = tenant_manager.check_and_increment_quota(
            x_user_id, plan=x_user_plan, requested_steps=1
        )

        # 1. Load recent conversation context BEFORE saving the new message
        history = tenant_manager.storage.get_chat_messages(
            user_id=tenant.user_id,
            agent_id=body.agent_id,
            session_id=body.session_id,
            limit=12,
        )

        # 2. Save user message
        tenant_manager.storage.add_chat_message(
            user_id=tenant.user_id,
            agent_id=body.agent_id,
            role="user",
            content=body.message,
            session_id=body.session_id,
        )

        # 3. Build context-aware prompt
        if history:
            transcript = "\n".join(
                f"{'User' if m['role'] == 'user' else 'Assistant'}: {m['content']}"
                for m in history
            )
            prompt_with_context = (
                f"Previous conversation with this user:\n{transcript}\n\n"
                f"Latest message from user:\n{body.message}"
            )
        else:
            prompt_with_context = body.message

        # 3b. Auto-fetch live external info via research_agent if needed
        enriched_prompt = enrich_with_research(kernel, body.message, body.agent_id)
        if enriched_prompt != body.message:
            prompt_with_context = (
                f"{prompt_with_context}\n\n{enriched_prompt}"
            )

        # 4. Run the single targeted agent
        res = kernel.orchestrator.run(
            prompt_with_context,
            agent_sequence=[body.agent_id],
        )
        reply = res.final_output

        # 5. Save assistant reply
        tenant_manager.storage.add_chat_message(
            user_id=tenant.user_id,
            agent_id=body.agent_id,
            role="assistant",
            content=reply,
            session_id=body.session_id,
        )

        # 6. Return reply + updated thread
        updated_thread = tenant_manager.storage.get_chat_messages(
            user_id=tenant.user_id,
            agent_id=body.agent_id,
            session_id=body.session_id,
            limit=50,
        )
        return {
            "user_id": tenant.user_id,
            "agent_id": body.agent_id,
            "session_id": body.session_id,
            "reply": reply,
            "messages": updated_thread,
        }
    except SecurityError as exc:
        raise HTTPException(status_code=403, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
