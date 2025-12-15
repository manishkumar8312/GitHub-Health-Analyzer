import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import pandas as pd
import json
import sys
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime
import os

# Add the parent directory to the path so we can import config
sys.path.append(str(Path(__file__).parent.parent))
from config import CHARTS_DIR, OUTPUT_DIR

class RepositoryVisualizer:
    def __init__(self, output_dir: str = None):
        self.output_dir = Path(output_dir) if output_dir else Path(OUTPUT_DIR)
        os.makedirs(CHARTS_DIR, exist_ok=True)
    
    def _save_chart(self, fig, filename: str):
        """Save plotly figure to HTML file."""
        filepath = os.path.join(CHARTS_DIR, f"{filename}.html")
        fig.write_html(filepath)
        return filepath
    
    def create_commit_history_chart(self, commits: List[dict]) -> str:
        """Create a chart showing commit history over time."""
        if not commits:
            return ""
            
        # Extract commit dates
        commit_dates = []
        for commit in commits:
            try:
                date_str = commit['commit']['author']['date']
                date = datetime.strptime(date_str, '%Y-%m-%dT%H:%M:%SZ')
                commit_dates.append(date.date())
            except (KeyError, ValueError):
                continue
        
        if not commit_dates:
            return ""
            
        # Create a time series of commits
        df = pd.DataFrame(commit_dates, columns=['date'])
        df['count'] = 1
        df = df.groupby('date').count().reset_index()
        
        # Create the chart
        fig = px.line(df, x='date', y='count', 
                     title='Commit History',
                     labels={'date': 'Date', 'count': 'Number of Commits'})
        
        # Update layout
        fig.update_layout(
            xaxis_title='Date',
            yaxis_title='Number of Commits',
            showlegend=False,
            template='plotly_white'
        )
        
        return self._save_chart(fig, 'commit_history')
    
    def create_issues_chart(self, issues: List[dict]) -> str:
        """Create a chart showing issue statistics."""
        if not issues:
            return ""
            
        # Categorize issues
        open_issues = [i for i in issues if i['state'] == 'open']
        closed_issues = [i for i in issues if i['state'] == 'closed']
        
        # Create data for the chart
        issue_data = {
            'Status': ['Open', 'Closed'],
            'Count': [len(open_issues), len(closed_issues)]
        }
        
        # Create the chart
        fig = px.pie(issue_data, values='Count', names='Status',
                     title='Issue Status Distribution',
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        
        # Update layout
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(showlegend=False)
        
        return self._save_chart(fig, 'issue_distribution')
    
    def create_repo_metrics_chart(self, metrics: dict) -> str:
        """Create a chart showing repository metrics."""
        if not metrics:
            return ""
            
        # Prepare data for the chart
        metrics_data = {
            'Metric': ['Stars', 'Forks', 'Watchers', 'Open Issues'],
            'Count': [
                metrics.get('stargazers_count', 0),
                metrics.get('forks_count', 0),
                metrics.get('watchers_count', 0),
                metrics.get('open_issues_count', 0)
            ]
        }
        
        # Create the chart
        fig = px.bar(metrics_data, x='Metric', y='Count',
                     title='Repository Metrics',
                     color='Metric',
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        
        # Update layout
        fig.update_layout(showlegend=False, xaxis_title='', yaxis_title='Count')
        
        return self._save_chart(fig, 'repo_metrics')
