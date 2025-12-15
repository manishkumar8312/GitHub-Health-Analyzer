import requests
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Add the parent directory to the path so we can import config
sys.path.append(str(Path(__file__).parent.parent))
from config import GITHUB_TOKEN, GITHUB_API_URL, DATA_DIR

class GitHubDataFetcher:
    def __init__(self, token=None):
        self.token = token or GITHUB_TOKEN
        self.headers = {
            'Authorization': f'token {self.token}',
            'Accept': 'application/vnd.github.v3+json'
        }
        
    def _make_request(self, url):
        """Make a GET request to the GitHub API."""
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def get_repo_data(self, owner, repo):
        """Fetch basic repository information."""
        url = f"{GITHUB_API_URL}/repos/{owner}/{repo}"
        return self._make_request(url)
    
    def get_commits(self, owner, repo, since=None, until=None):
        """Fetch commit history for a repository."""
        url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/commits"
        params = {}
        if since:
            params['since'] = since
        if until:
            params['until'] = until
            
        return self._make_request(url)
    
    def get_issues(self, owner, repo, state='all'):
        """Fetch issues for a repository."""
        url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
        params = {'state': state, 'per_page': 100}
        return self._make_request(f"{url}?{'&'.join(f'{k}={v}' for k, v in params.items())}")
    
    def save_data(self, data, filename):
        """Save data to a JSON file in the data directory."""
        os.makedirs(DATA_DIR, exist_ok=True)
        filepath = os.path.join(DATA_DIR, f"{filename}.json")
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
        return filepath
