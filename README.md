# GitHub Health Analyzer
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![GitHub](https://img.shields.io/badge/GitHub-API-black)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Project-Completed-success)

GitHub Health Analyzer is a Python-based project that analyzes the overall health of a GitHub repository by fetching repository data, commits, and issues, and then generating insightful visual reports in the form of interactive HTML charts.
This project helps developers, teams, and open-source contributors quickly understand repository activity, contribution patterns, and issue distribution.

---

## Features

* Fetches repository metadata using the GitHub API
* Analyzes commit history over time
* Analyzes issue distribution (open vs closed)
* Generates interactive HTML charts
* Stores raw data in JSON format for transparency and reuse
* Modular and easy-to-extend codebase

---

## Project Structure

```
GitHub-Health-Analyzer/
│
├── data/
│   ├── commits.json
│   ├── issues.json
│   └── repo_data.json
│
├── output/
│   └── charts/
│       ├── commit_history.html
│       ├── issue_distribution.html
│       └── repo_metrics.html
│
├── analyze_data.py
├── fetch_data.py
├── dashboard.py
└── README.md
```

---

## How It Works

1. **Data Fetching**
   `fetch_data.py` connects to the GitHub API and retrieves repository details, commits, and issues, storing them as JSON files.

2. **Data Analysis**
   `analyze_data.py` processes the fetched data and extracts meaningful metrics.

3. **Visualization**
   The analysis results are converted into interactive HTML charts and saved in the `output/charts` directory.

4. **Dashboard**
   `dashboard.py` serves as the main entry point to generate and view all analytics.

---

## Requirements

* Python 3.9 or higher
* GitHub Personal Access Token (to avoid API rate limits)

---

## Installation

```bash
git clone https://github.com/your-username/GitHub-Health-Analyzer.git
cd GitHub-Health-Analyzer
pip install -r requirements.txt
```

---

## Usage

1. Configure your GitHub token inside the project (environment variable or config file).
2. Run the data fetch script:

   ```bash
   python fetch_data.py
   ```
3. Analyze the data:

   ```bash
   python analyze_data.py
   ```
4. Generate the dashboard and charts:

   ```bash
   python dashboard.py
   ```
5. Open the generated HTML files from `output/charts/` in your browser.

---

## Output

* `commit_history.html` – Visual representation of commits over time
* `issue_distribution.html` – Open vs closed issue analysis
* `repo_metrics.html` – Overall repository statistics

---

## Use Cases

* Repository health assessment
* Open-source project analysis
* Developer productivity insights
* DevOps and engineering analytics projects

---

## Future Improvements

* Contributor-level analysis
* Pull request analytics
* CI/CD activity insights
* Web-based dashboard using Streamlit or Flask

---

## License
This project is open-source and available under the MIT License.

---
Maintained by: Manish Kumar Sah
