#!/usr/bin/env python3
"""
Simple Daily Standup Generator

A clean, simplified version that generates daily standup reports from Jira and Confluence data.
Focuses on clarity and maintainability.

Author: Rovo Dev
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional
import argparse
from simple_templates import get_template, list_templates


class StandupGenerator:
    """Simple standup report generator"""
    
    def __init__(self, config_file: str = "config.json"):
        """Initialize with configuration"""
        self.config = self._load_config(config_file)
        self.site_url = self.config["atlassian"]["site_url"]
    
    def _load_config(self, config_file: str) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            # Return default config if file doesn't exist
            return {
                "atlassian": {
                    "site_url": "https://your-site.atlassian.net",
                    "jira": {"projects": ["PROJECT"]},
                    "confluence": {"spaces": ["SPACE"]}
                },
                "report": {"default_days_back": 1}
            }
    
    def get_jira_issues(self, days_back: int = 1) -> List[Dict[str, Any]]:
        """Get recent Jira issues using MCP Atlassian integration"""
        print(f"🔍 Fetching Jira issues from last {days_back} day(s)")
        
        try:
            # Try to use MCP integration if available
            try:
                import sys
                if hasattr(sys.modules.get('__main__'), 'mcp__atlassian__invoke_tool'):
                    from jira_integration import get_jira_issues_mcp
                    mcp_func = sys.modules['__main__'].mcp__atlassian__invoke_tool
                    issues = get_jira_issues_mcp(mcp_func, self.site_url, days_back)
                    if issues:
                        print(f"✅ Found {len(issues)} Jira issues")
                        return issues
                else:
                    raise ImportError("MCP not available")
            except (ImportError, AttributeError):
                print("📋 MCP not available, using fallback data")
                
            # Fallback to placeholder data if MCP is not available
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
            # Try to use MCP integration if available
            try:
                import sys
                if hasattr(sys.modules.get('__main__'), 'mcp__atlassian__invoke_tool'):
                    from jira_integration import get_confluence_pages_mcp
                    mcp_func = sys.modules['__main__'].mcp__atlassian__invoke_tool
                    pages = get_confluence_pages_mcp(mcp_func, self.site_url, days_back)
                    if pages:
                        print(f"✅ Found {len(pages)} Confluence pages")
                        return pages
                else:
                    raise ImportError("MCP not available")
            except (ImportError, AttributeError):
                print("📋 MCP not available, using fallback data")
                
            # Fallback to placeholder data if MCP is not available
            return [
                {
                    "title": "example space Home",
                    "url": f"{self.site_url}/wiki/spaces/ES/pages/557154",
                    "space": "example space (ES)",
                    "type": "page"
                },
                {
                    "title": "Recent documentation updates",
                    "url": f"{self.site_url}/wiki/recent",
                    "space": "Documentation",
                    "type": "page"
                }
            ]
            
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
    
    def generate_report(self, days_back: int = 1, template: str = "standard") -> str:
        """Generate standup report"""
        print(f"📊 Generating standup report using '{template}' template...")
        
        # Fetch data
        jira_issues = self.get_jira_issues(days_back)
        confluence_pages = self.get_confluence_pages(days_back)
        
        # Generate report using template
        template_func = get_template(template)
        return template_func(jira_issues, confluence_pages)
    
    
    def save_report(self, report: str, filename: Optional[str] = None) -> str:
        """Save report to file"""
        if not filename:
            date = datetime.now().strftime("%Y-%m-%d")
            filename = f"standup_{date}.md"
        
        # Ensure reports directory exists
        os.makedirs("reports", exist_ok=True)
        filepath = os.path.join("reports", filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)
        
        return filepath
    
    def generate_slack_format(self, report: str) -> str:
        """Convert markdown report to Slack format"""
        # Simple conversion - remove markdown formatting
        slack_text = report.replace("# ", "").replace("## ", "").replace("### ", "")
        slack_text = slack_text.replace("**", "*").replace("_", "")
        slack_text = slack_text.replace("[", "").replace("](", " - ").replace(")", "")
        
        return slack_text


def main():
    """Main entry point"""
    available_templates = list_templates()
    parser = argparse.ArgumentParser(description="Generate daily standup reports")
    parser.add_argument("--days", type=int, default=1, help="Days to look back (default: 1)")
    parser.add_argument("--template", choices=available_templates, default="standard", 
                       help=f"Report template (choices: {', '.join(available_templates)})")
    parser.add_argument("--save", action="store_true", help="Save report to file")
    parser.add_argument("--slack", action="store_true", help="Also generate Slack format")
    parser.add_argument("--output", help="Output filename")
    parser.add_argument("--list-templates", action="store_true", help="List available templates")
    
    args = parser.parse_args()
    
    # List templates if requested
    if args.list_templates:
        print("Available templates:")
        for template in available_templates:
            print(f"  - {template}")
        return
    
    print("🚀 Starting Simple Standup Generator")
    
    # Create generator and generate report
    generator = StandupGenerator()
    report = generator.generate_report(days_back=args.days, template=args.template)
    
    # Display report
    print("\n" + "="*60)
    print(report)
    print("="*60)
    
    # Save if requested
    if args.save:
        filepath = generator.save_report(report, args.output)
        print(f"💾 Report saved to: {filepath}")
        
        # Generate Slack version if requested
        if args.slack:
            slack_report = generator.generate_slack_format(report)
            slack_filepath = filepath.replace(".md", "_slack.txt")
            with open(slack_filepath, 'w', encoding='utf-8') as f:
                f.write(slack_report)
            print(f"💬 Slack format saved to: {slack_filepath}")


if __name__ == "__main__":
    main()