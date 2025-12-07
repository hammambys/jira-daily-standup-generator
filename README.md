# Daily Standup Generator

A simple, clean tool that automatically generates daily standup reports by fetching data from Jira and Confluence.

> **✨ This project has been simplified for better maintainability!** See `SIMPLIFIED_README.md` for details on improvements made.

## Features

🎯 **Automated Data Collection**
- Fetches your recent Jira issues (assigned, updated, completed)
- Retrieves Confluence page updates you've contributed to
- Planned: Bitbucket commit summaries

📊 **Multiple Report Formats**
- Standard markdown reports for detailed sharing
- Slack/Teams summaries for quick team updates
- Executive summaries for management visibility
- Developer-focused technical reports
- Scrum master coordination formats

🔧 **Flexible Configuration**
- Customizable time ranges (look back 1-7 days)
- Configurable project and space filtering
- Multiple output formats and templates
- Personal branding and user information

## Quick Start

### Basic Usage

```bash
# Generate today's standup report
python simple_standup_generator.py

# Look back 2 days and save to file
python simple_standup_generator.py --days 2 --save

# Generate minimal format
python simple_standup_generator.py --template minimal

# Save with Slack format
python simple_standup_generator.py --save --slack
```

### Configuration

Edit `config.json` to customize:

```json
{
  "atlassian": {
    "site_url": "https://your-site.atlassian.net",
    "jira": {
      "projects": ["PROJ1", "PROJ2"]
    },
    "confluence": {
      "spaces": ["DEV", "TEAM"]
    }
  }
}
```

## Command Line Options

```
usage: standup_generator_mcp.py [-h] [--days DAYS] [--user USER] 
                                [--save] [--format {markdown,slack,both}] 
                                [--quiet]

Generate daily standup reports from Atlassian data

optional arguments:
  -h, --help            show this help message and exit
  --days DAYS           Number of days to look back (default: 1)
  --user USER           Your name for the report
  --save                Save reports to files
  --format {markdown,slack,both}
                        Output format (default: both)
  --quiet               Minimize console output
```

## Report Templates

### Standard Report
- Comprehensive overview with completed work, current tasks, and blockers
- Links to Jira issues and Confluence pages
- Team statistics and quick links

### Slack Summary
- Concise format perfect for team channels
- Highlights key accomplishments and current work
- Easy copy-paste for messaging platforms

### Executive Summary
- High-level metrics and productivity indicators
- Focus on delivery and risk management
- Resource allocation insights

### Developer Focus
- Technical details and development activities
- Code quality and testing status
- Technical debt and improvement opportunities

### Scrum Master Format
- Sprint progress and team coordination
- Impediment tracking and action items
- Team health indicators

## Integration Options

### Confluence Publishing
The app can automatically create Confluence pages with your standup reports:

```python
# Enable in the app
app.publish_to_confluence(report, "TEAM-SPACE")
```

### Jira Work Item Creation
Automatically create follow-up Jira issues for identified tasks:

```python
# Create tracking items for TODOs and blockers
app.create_follow_up_issues(blockers_list)
```

## File Structure

```
daily-standup-generator/
├── standup_generator_mcp.py    # Main application with MCP integration
├── daily_standup_generator.py  # Basic version without MCP
├── templates.py                # Report templates and formatting
├── config.json                 # Configuration settings
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── reports/                    # Generated reports (created automatically)
```

## Sample Output

### Markdown Report
```markdown
# Daily Standup - Monday, January 15, 2024
**Team Member:** John Developer
**Generated:** 9:15 AM

## 🎯 What I accomplished yesterday

### ✅ Completed Issues
- **ET-123**: Implement user authentication system
- **ET-124**: Fix database connection timeout bug

### 📝 Documentation & Knowledge Sharing
- **API Documentation Update** - Updated authentication endpoints

## 🚀 What I'm working on today
- **ET-125**: Design user dashboard wireframes
- **ET-126**: Review security implementation

## 🚧 Blockers & Challenges
- No current blockers 🎉
```

### Slack Summary
```
📅 *Daily Standup Summary*

✅ *Completed:* 2 issue(s)
  • ET-123: Implement user authentication system
  • ET-124: Fix database connection timeout bug

🔄 *In Progress:* 2 issue(s)
  • ET-125: Design user dashboard wireframes
  • ET-126: Review security implementation

📝 *Docs Updated:* 1 page(s)
```

## Advanced Features

### Custom Filters
Modify JQL and CQL queries in the configuration to focus on specific work:

```json
{
  "jira": {
    "default_filters": {
      "my_issues": "assignee = currentUser() AND sprint in openSprints()",
      "team_work": "project = MYPROJ AND updated >= -1d"
    }
  }
}
```

### Template Customization
Create custom report templates by extending the `ReportTemplates` class:

```python
@staticmethod
def custom_template(data: Dict[str, Any]) -> str:
    # Your custom formatting logic
    return formatted_report
```

### Automated Scheduling
Set up automated daily reports using cron (Linux/Mac) or Task Scheduler (Windows):

```bash
# Run every weekday at 9 AM
0 9 * * 1-5 /usr/bin/python3 /path/to/standup_generator_mcp.py --save --quiet
```

## Troubleshooting

### Common Issues

**"No issues found"**
- Check your Atlassian permissions
- Verify project keys in configuration
- Ensure you have assigned issues or recent activity

**"Connection errors"**
- Verify site URL in configuration
- Check network connectivity
- Ensure MCP tools are properly configured

**"Template formatting issues"**
- Check that all required data fields are available
- Verify template syntax if using custom templates

### Debug Mode
Run with additional logging:

```bash
python standup_generator_mcp.py --days 7 --format both 2>&1 | tee debug.log
```

## Contributing

This tool is designed to be extensible. Areas for contribution:

1. **Additional Integrations**: Bitbucket, GitHub, Azure DevOps
2. **New Templates**: Custom formatting for different team needs
3. **Export Formats**: PDF, HTML, JSON APIs
4. **Advanced Analytics**: Trend analysis, productivity metrics
5. **Team Features**: Multi-user reports, team summaries

## License

This project is open source. Feel free to use, modify, and distribute according to your organization's needs.

---

**Generated by Rovo Dev** 🤖  
*Making daily standups effortless and insightful*