import os
from fastapi import FastAPI, HTTPException, status

from models import EvalRequest, AppResponse
from helpers import generate_repo_from_eval


GITHUB_PAT = os.environ.get("GITHUB_PAT")
GITHUB_OWNER = os.environ.get("GITHUB_OWNER")


app = FastAPI(title="AI Code Deployer", description="Generates an HTML app using OpenAI and deploys it to GitHub Pages.")


def require_config():
    if not all([os.environ.get('OPENAI_API_KEY'), GITHUB_PAT, GITHUB_OWNER]):
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="API keys and owner not configured in environment variables.")


@app.post("/deploy_app", response_model=AppResponse)
async def deploy_app(request: EvalRequest):
    """Synchronous deploy endpoint: generate, commit, enable pages and POST to evaluation_url,
    then return repo/pages/commit details to the caller."""
    require_config()

    expected_secret = os.environ.get('EVAL_SECRET') or os.environ.get('SECRET')
    if expected_secret and request.secret != expected_secret:
        raise HTTPException(status_code=403, detail='Invalid secret')

    env_vars = dict(os.environ)
    result = generate_repo_from_eval(request, env_vars)

    if result.get('status') != 'success':
        raise HTTPException(status_code=500, detail=f"Deployment failed: {result.get('error')}")

    return AppResponse(repo_name=result.get('repo_name'), github_url=result.get('repo_url'), pages_url=result.get('pages_url'), commit_sha=result.get('commit_sha'), status='deployed')
