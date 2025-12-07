#!/usr/bin/env python3
"""
Simple Report Templates

Clean, focused templates for different standup report formats.
"""

from datetime import datetime
from typing import Dict, List, Any


def standard_template(jira_issues: List[Dict], confluence_pages: List[Dict]) -> str:
    """Standard daily standup format"""
    date = datetime.now().strftime("%Y-%m-%d")
    
    # Categorize issues
    completed = [i for i in jira_issues if i.get("status", "").lower() in ["done", "completed", "closed"]]
    in_progress = [i for i in jira_issues if "progress" in i.get("status", "").lower()]
    
    report = f"""# Daily Standup - {date}

## ✅ Completed Yesterday
"""
    
    if completed:
        for issue in completed:
            report += f"- **{issue['key']}**: {issue['summary']}\n"
    else:
        report += "- No completed items\n"
    
    report += "\n## 🔄 Working On Today\n"
    
    if in_progress:
        for issue in in_progress:
            report += f"- **{issue['key']}**: {issue['summary']}\n"
    else:
        report += "- Planning next tasks\n"
    
    if confluence_pages:
        report += "\n## 📝 Documentation Updates\n"
        for page in confluence_pages:
            report += f"- **{page['title']}**\n"
    
    report += "\n## 🚧 Blockers\n- None at this time\n"
    
    return report


def minimal_template(jira_issues: List[Dict], confluence_pages: List[Dict]) -> str:
    """Minimal format for quick updates"""
    date = datetime.now().strftime("%m/%d")
    
    completed = [i['key'] for i in jira_issues if i.get("status", "").lower() in ["done", "completed"]]
    working = [i['key'] for i in jira_issues if "progress" in i.get("status", "").lower()]
    
    report = f"**{date}** "
    
    if completed:
        report += f"✅ {', '.join(completed)} "
    
    if working:
        report += f"🔄 {', '.join(working)} "
    
    if confluence_pages:
        report += f"📝 {len(confluence_pages)} docs "
    
    return report.strip()


def executive_template(jira_issues: List[Dict], confluence_pages: List[Dict]) -> str:
    """Executive summary format"""
    date = datetime.now().strftime("%B %d, %Y")
    
    total_issues = len(jira_issues)
    completed = len([i for i in jira_issues if i.get("status", "").lower() in ["done", "completed"]])
    in_progress = len([i for i in jira_issues if "progress" in i.get("status", "").lower()])
    
    completion_rate = (completed / max(1, total_issues)) * 100
    
    return f"""# Executive Summary - {date}

## Key Metrics
- **Completion Rate**: {completion_rate:.0f}%
- **Active Items**: {in_progress}
- **Documentation Updates**: {len(confluence_pages)}

## Status
- {completed} items completed
- {in_progress} items in progress
- No blockers reported
"""


# Template registry
TEMPLATES = {
    "standard": standard_template,
    "minimal": minimal_template, 
    "executive": executive_template
}


def get_template(name: str):
    """Get template function by name"""
    return TEMPLATES.get(name, standard_template)


def list_templates() -> List[str]:
    """Get list of available template names"""
    return list(TEMPLATES.keys())