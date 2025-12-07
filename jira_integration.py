#!/usr/bin/env python3
"""
Jira Integration Module

Handles real Jira and Confluence data fetching using MCP Atlassian tools.
"""

import re
from typing import Dict, List, Any, Optional


def parse_jira_search_result(result_text: str, site_url: str) -> List[Dict[str, Any]]:
    """Parse Jira search result text into structured issue data"""
    issues = []
    
    if not isinstance(result_text, str) or "Found" not in result_text:
        return issues
    
    lines = result_text.split('\n')
    current_issue = {}
    
    for line in lines:
        line = line.strip()
        
        # Match issue header like "1. ET-1: example task 1"
        issue_match = re.match(r'^\d+\.\s+([A-Z]+-\d+):\s+(.+)$', line)
        if issue_match:
            # Save previous issue if we have one
            if current_issue.get('key'):
                issues.append(current_issue)
            
            # Start new issue
            key = issue_match.group(1)
            summary = issue_match.group(2)
            current_issue = {
                "key": key,
                "summary": summary,
                "status": "Unknown",
                "priority": "Medium",
                "assignee": "",
                "url": f"https://{site_url.replace('https://', '').replace('http://', '')}/browse/{key}"
            }
        
        # Parse status line
        elif "Status:" in line:
            if current_issue:
                status_match = re.search(r'Status:\s*([^|]+)', line)
                if status_match:
                    current_issue["status"] = status_match.group(1).strip()
        
        # Parse priority
        elif "Priority:" in line:
            if current_issue:
                priority_match = re.search(r'Priority:\s*([^|]+)', line)
                if priority_match:
                    current_issue["priority"] = priority_match.group(1).strip()
        
        # Parse assignee
        elif "Assignee:" in line:
            if current_issue:
                assignee_match = re.search(r'Assignee:\s*(.+)', line)
                if assignee_match:
                    current_issue["assignee"] = assignee_match.group(1).strip()
    
    # Don't forget the last issue
    if current_issue.get('key'):
        issues.append(current_issue)
    
    return issues


def parse_confluence_search_result(result_text: str) -> List[Dict[str, Any]]:
    """Parse Confluence search result text into structured page data"""
    pages = []
    
    if not isinstance(result_text, str) or "Found" not in result_text:
        return pages
    
    lines = result_text.split('\n')
    current_page = {}
    
    for line in lines:
        line = line.strip()
        
        # Match page header like "1. example space Home"
        if re.match(r'^\d+\.\s+', line):
            # Save previous page if we have one
            if current_page.get('title'):
                pages.append(current_page)
            
            # Start new page
            title = re.sub(r'^\d+\.\s+', '', line)
            current_page = {
                "title": title,
                "url": "",
                "space": "",
                "type": "page"
            }
        
        # Parse URL
        elif line.startswith('URL: '):
            if current_page:
                current_page["url"] = line.replace('URL: ', '')
        
        # Parse space
        elif line.startswith('Space: '):
            if current_page:
                space_info = line.replace('Space: ', '')
                current_page["space"] = space_info
    
    # Don't forget the last page
    if current_page.get('title'):
        pages.append(current_page)
    
    return pages


def get_jira_issues_mcp(mcp_invoke_func, site_url: str, days_back: int = 1, limit: int = 25) -> List[Dict[str, Any]]:
    """Get Jira issues using MCP integration"""
    try:
        # Build JQL query for recent issues assigned to current user
        jql = f"assignee = currentUser() AND updated >= -{days_back}d ORDER BY updated DESC"
        
        result = mcp_invoke_func("search_jira_using_jql", {
            "site_url": site_url.replace("https://", "").replace("http://", ""),
            "jql": jql,
            "limit": limit
        })
        
        return parse_jira_search_result(result, site_url)
        
    except Exception as e:
        print(f"⚠️ Error fetching Jira issues: {e}")
        return []


def get_confluence_pages_mcp(mcp_invoke_func, site_url: str, days_back: int = 1, limit: int = 10) -> List[Dict[str, Any]]:
    """Get Confluence pages using MCP integration"""
    try:
        # Build CQL query for recent pages
        cql = f"type=page ORDER BY lastModified DESC"
        
        result = mcp_invoke_func("search_confluence_using_cql", {
            "site_url": site_url.replace("https://", "").replace("http://", ""),
            "cql": cql,
            "limit": limit
        })
        
        return parse_confluence_search_result(result)
        
    except Exception as e:
        print(f"⚠️ Error fetching Confluence pages: {e}")
        return []