import streamlit as st
import os
import sys
import json
from pathlib import Path
from datetime import datetime, timedelta

# Add the parent directory to the path so we can import config
sys.path.append(str(Path(__file__).parent.parent))

# Import our modules
from fetch_data import GitHubDataFetcher
from analyze_data import RepositoryAnalyzer
from visualize import RepositoryVisualizer
from config import GITHUB_TOKEN, DATA_DIR, CHARTS_DIR, OUTPUT_DIR

# Set page config
st.set_page_config(
    page_title="GitHub Health Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

def load_data(filename):
    """Helper function to load JSON data."""
    filepath = os.path.join(DATA_DIR, f"{filename}.json")
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return None

def main():
    st.title("GitHub Repository Health Dashboard")
    
    # Initialize session state
    if 'repo_data' not in st.session_state:
        st.session_state.repo_data = None
    if 'analysis' not in st.session_state:
        st.session_state.analysis = None
    
    # Sidebar for repository input
    with st.sidebar:
        st.header("Repository Information")
        repo_url = st.text_input("GitHub Repository URL", 
                               placeholder="https://github.com/username/repo")
        
        if st.button("Analyze Repository") and repo_url:
            try:
                # Extract owner and repo from URL
                parts = repo_url.strip('/').split('/')
                if len(parts) >= 2:
                    owner = parts[-2]
                    repo = parts[-1]
                    
                    with st.spinner(f"Fetching data for {owner}/{repo}..."):
                        # Initialize data fetcher
                        fetcher = GitHubDataFetcher(GITHUB_TOKEN)
                        
                        # Fetch data
                        repo_data = fetcher.get_repo_data(owner, repo)
                        commits = fetcher.get_commits(owner, repo)
                        issues = fetcher.get_issues(owner, repo)
                        
                        # Save data
                        fetcher.save_data(repo_data, 'repo_data')
                        fetcher.save_data(commits, 'commits')
                        fetcher.save_data(issues, 'issues')
                        
                        # Store in session state
                        st.session_state.repo_data = repo_data
                        st.session_state.commits = commits
                        st.session_state.issues = issues
                        
                        # Analyze data
                        analyzer = RepositoryAnalyzer()
                        st.session_state.analysis = analyzer.analyze_repository(
                            repo_data, commits, issues
                        )
                        
                        # Generate visualizations
                        visualizer = RepositoryVisualizer()
                        commit_chart = visualizer.create_commit_history_chart(commits)
                        issues_chart = visualizer.create_issues_chart(issues)
                        metrics_chart = visualizer.create_repo_metrics_chart(repo_data)
                        
                        st.session_state.charts = {
                            'commit_history': commit_chart,
                            'issue_distribution': issues_chart,
                            'repo_metrics': metrics_chart
                        }
                        
                        st.success("Analysis complete!")
                else:
                    st.error("Invalid GitHub repository URL")
            except Exception as e:
                st.error(f"Error analyzing repository: {str(e)}")
    
    # Main content area
    if st.session_state.analysis:
        analysis = st.session_state.analysis
        repo = analysis['repository']
        metrics = analysis['metrics']
        
        # Repository header
        st.header(repo['name'])
        st.markdown(f"**Description:** {repo.get('description', 'No description')}")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("⭐ Stars", f"{repo['stargazers_count']:,}")
        with col2:
            st.metric("🍴 Forks", f"{repo['forks_count']:,}")
        with col3:
            st.metric("👀 Watchers", f"{repo['watchers_count']:,}")
        with col4:
            st.metric("📝 Open Issues", f"{repo['open_issues_count']:,}")
        
        # Visualizations
        st.subheader("Repository Metrics")
        if 'repo_metrics' in st.session_state.charts and os.path.exists(st.session_state.charts['repo_metrics']):
            st.components.v1.html(open(st.session_state.charts['repo_metrics'], 'r', encoding='utf-8').read(), 
                                height=400)
        
        st.subheader("Commit History")
        if 'commit_history' in st.session_state.charts and os.path.exists(st.session_state.charts['commit_history']):
            st.components.v1.html(open(st.session_state.charts['commit_history'], 'r', encoding='utf-8').read(), 
                                height=400)
        
        st.subheader("Issue Distribution")
        if 'issue_distribution' in st.session_state.charts and os.path.exists(st.session_state.charts['issue_distribution']):
            st.components.v1.html(open(st.session_state.charts['issue_distribution'], 'r', encoding='utf-8').read(), 
                                height=500)
    else:
        # Show welcome/instructions
        st.markdown("""
        ## Welcome to GitHub Repository Health Dashboard
        
        To get started:
        1. Enter a GitHub repository URL in the sidebar
        2. Click "Analyze Repository" to fetch and analyze the data
        3. View the repository health metrics and visualizations
        
        **Note:** For private repositories, make sure to set up your GitHub token in the `.env` file.
        """)

if __name__ == "__main__":
    # Create necessary directories
    for directory in [DATA_DIR, CHARTS_DIR, OUTPUT_DIR]:
        os.makedirs(directory, exist_ok=True)
    
    # Run the app
    main()
