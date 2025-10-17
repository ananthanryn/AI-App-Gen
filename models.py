from typing import Optional, List, Dict, Any
from pydantic import BaseModel


class AppRequest(BaseModel):
    task_name: str
    functionality: str
    modification_prompt: Optional[str] = None


class EvalRequest(BaseModel):
    email: str
    secret: str
    task: str
    round: int
    nonce: str
    brief: Optional[str] = None
    checks: Optional[List[str]] = None
    evaluation_url: Optional[str] = None
    attachments: Optional[List[Dict[str, Any]]] = None


class AppResponse(BaseModel):
    repo_name: str
    github_url: str
    pages_url: Optional[str] = None
    commit_sha: Optional[str] = None
    status: str
