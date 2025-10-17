import base64
import requests
from typing import Union


class GitHubDeployer:
    def __init__(self, owner: str, pat: str):
        self.owner = owner
        self.headers = {
            "Authorization": f"token {pat}",
            "Accept": "application/vnd.github.v3+json",
        }
        self.base_url = "https://api.github.com"

    def create_repository(self, name: str, description: str):
        url = f"{self.base_url}/user/repos"
        payload = {"name": name, "description": description, "private": False, "auto_init": True}
        resp = requests.post(url, headers=self.headers, json=payload)
        resp.raise_for_status()
        return resp.json()

    def get_file_sha(self, repo: str, path: str = "index.html"):
        url = f"{self.base_url}/repos/{self.owner}/{repo}/contents/{path}"
        try:
            resp = requests.get(url, headers=self.headers)
            resp.raise_for_status()
            return resp.json().get('sha')
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise

    def commit_file(self, repo: str, content: Union[str, bytes], commit_message: str, path: str = "index.html"):
        url = f"{self.base_url}/repos/{self.owner}/{repo}/contents/{path}"
        sha = self.get_file_sha(repo, path)

        if isinstance(content, bytes):
            encoded = base64.b64encode(content).decode('utf-8')
        else:
            encoded = base64.b64encode(content.encode('utf-8')).decode('utf-8')

        payload = {"message": commit_message, "content": encoded}
        if sha:
            payload['sha'] = sha

        resp = requests.put(url, headers=self.headers, json=payload)
        resp.raise_for_status()
        return resp.json()

    def enable_pages(self, repo: str):
        url = f"{self.base_url}/repos/{self.owner}/{repo}/pages"
        payload = {"source": {"branch": "main", "path": "/"}}
        try:
            resp = requests.post(url, headers=self.headers, json=payload)
            resp.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 409:
                return
            raise

    def get_repo_details(self, repo: str):
        url = f"{self.base_url}/repos/{self.owner}/{repo}"
        try:
            resp = requests.get(url, headers=self.headers)
            resp.raise_for_status()
            return resp.json()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise

    def get_pages_url(self, repo: str):
        url = f"{self.base_url}/repos/{self.owner}/{repo}/pages"
        try:
            resp = requests.get(url, headers=self.headers)
            resp.raise_for_status()
            return resp.json().get('html_url')
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return None
            raise
