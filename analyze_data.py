import pandas as pd
import sys
from datetime import datetime
import json
from pathlib import Path
from typing import Dict, List, Optional

# Add the parent directory to the path so we can import config
sys.path.append(str(Path(__file__).parent.parent))
from config import DATA_DIR

class RepositoryAnalyzer:
    def __init__(self, data_dir: str = None):
        self.data_dir = Path(data_dir) if data_dir else Path(DATA_DIR)
        
    def load_data(self, filename: str) -> dict:
        """Load JSON data from file."""
        filepath = self.data_dir / f"{filename}.json"
        with open(filepath, 'r') as f:
            return json.load(f)
    
    def calculate_commit_metrics(self, commits: List[dict]) -> dict:
        """Calculate metrics from commit data."""
        if not commits:
            return {}
            
        commit_dates = [datetime.strptime(
            commit['commit']['author']['date'], 
            '%Y-%m-%dT%H:%M:%SZ'
        ) for commit in commits if commit.get('commit', {}).get('author', {}).get('date')]
        
        if not commit_dates:
            return {}
            
        return {
            'total_commits': len(commits),
            'first_commit': min(commit_dates).strftime('%Y-%m-%d'),
            'last_commit': max(commit_dates).strftime('%Y-%m-%d'),
            'commit_frequency': len(commits) / max(1, (max(commit_dates) - min(commit_dates)).days) if len(commit_dates) > 1 else 0
        }
    
    def calculate_issue_metrics(self, issues: List[dict]) -> dict:
        """Calculate metrics from issue data."""
        if not issues:
            return {}
            
        open_issues = [i for i in issues if i['state'] == 'open']
        closed_issues = [i for i in issues if i['state'] == 'closed']
        
        return {
            'total_issues': len(issues),
            'open_issues': len(open_issues),
            'closed_issues': len(closed_issues),
            'issue_closure_rate': len(closed_issues) / max(1, len(issues))
        }
    
    def analyze_repository(self, repo_data: dict, commits: List[dict], issues: List[dict]) -> dict:
        """Generate a comprehensive analysis of the repository."""
        commit_metrics = self.calculate_commit_metrics(commits)
        issue_metrics = self.calculate_issue_metrics(issues)
        
        return {
            'repository': {
                'name': repo_data.get('name', ''),
                'full_name': repo_data.get('full_name', ''),
                'description': repo_data.get('description', ''),
                'url': repo_data.get('html_url', ''),
                'created_at': repo_data.get('created_at', ''),
                'updated_at': repo_data.get('updated_at', ''),
                'language': repo_data.get('language', ''),
                'forks_count': repo_data.get('forks_count', 0),
                'stargazers_count': repo_data.get('stargazers_count', 0),
                'watchers_count': repo_data.get('watchers_count', 0),
                'open_issues_count': repo_data.get('open_issues_count', 0),
                'subscribers_count': repo_data.get('subscribers_count', 0)
            },
            'metrics': {
                **commit_metrics,
                **issue_metrics
            }
        }
