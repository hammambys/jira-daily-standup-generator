#!/usr/bin/env python3
"""
Jira-Integrated Standup Generator

This is the MCP-enabled version that directly integrates with Atlassian tools.
Use this when you want real Jira and Confluence data.
"""

import sys
import os
from datetime import datetime
from typing import Dict, List, Any

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from simple_standup_generator import StandupGenerator
from jira_integration import get_jira_issues_mcp, get_confluence_pages_mcp


def mcp_atlassian_invoke_tool(tool_name: str, tool_input: Dict[str, Any]) -> str:
    """
    Placeholder function for MCP integration.
    
    In the actual MCP environment, this would be replaced with the real
    mcp__atlassian__invoke_tool function.
    """
    raise ImportError("MCP Atlassian tools not available in this environment")


class JiraIntegratedStandupGenerator(StandupGenerator):
    """Enhanced standup generator with direct Jira integration"""
    
    def __init__(self, config_file: str = "config.json", mcp_invoke_func=None):
        super().__init__(config_file)
        self.mcp_invoke_func = mcp_invoke_func or mcp_atlassian_invoke_tool
        
    def get_jira_issues(self, days_back: int = 1) -> List[Dict[str, Any]]:
        """Get recent Jira issues using MCP Atlassian integration"""
        print(f"🔍 Fetching Jira issues from last {days_back} day(s)")
        
        try:
            issues = get_jira_issues_mcp(self.mcp_invoke_func, self.site_url, days_back)
            print(f"✅ Found {len(issues)} Jira issues")
            return issues
            
        except Exception as e:
            print(f"⚠️ Error fetching Jira issues: {e}")
            print("📋 Using fallback placeholder data")
            
            return [
                {
                    "key": "ET-1",
                    "summary": "example task 1",
                    "status": "Done", 
                    "priority": "Medium",
                    "assignee": "Current User",
                    "url": f"{self.site_url}/browse/ET-1"
                }
            ]
    
    def get_confluence_pages(self, days_back: int = 1) -> List[Dict[str, Any]]:
        """Get recent Confluence updates using MCP Atlassian integration"""
        print(f"🔍 Fetching Confluence updates from last {days_back} day(s)")
        
        try:
            pages = get_confluence_pages_mcp(self.mcp_invoke_func, self.site_url, days_back)
            print(f"✅ Found {len(pages)} Confluence pages")
            return pages
            
        except Exception as e:
            print(f"⚠️ Error fetching Confluence pages: {e}")
            print("📋 Using fallback placeholder data")
            
            return [
                {
                    "title": "example space Home",
                    "url": f"{self.site_url}/wiki/spaces/ES/pages/557154",
                    "space": "example space (ES)",
                    "type": "page"
                }
            ]


def create_jira_integrated_standup(mcp_invoke_func) -> JiraIntegratedStandupGenerator:
    """
    Factory function to create a Jira-integrated standup generator.
    
    This should be called from the MCP environment with the actual
    mcp__atlassian__invoke_tool function.
    """
    return JiraIntegratedStandupGenerator(mcp_invoke_func=mcp_invoke_func)


if __name__ == "__main__":
    print("🚀 Jira-Integrated Standup Generator")
    print("⚠️  This version requires MCP Atlassian integration to be available.")
    print("💡 Use simple_standup_generator.py for standalone operation.")
    
    try:
        # Try to create integrated generator
        generator = JiraIntegratedStandupGenerator()
        report = generator.generate_report()
        print("\n" + "="*60)
        print(report)
        print("="*60)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Please ensure MCP Atlassian tools are available or use simple_standup_generator.py")