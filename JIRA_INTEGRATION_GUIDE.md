# Jira Integration Guide

This guide explains how to use the Daily Standup Generator with full Jira and Confluence integration.

## 🎯 Overview

The app now has **two modes**:

1. **Standalone Mode** (`simple_standup_generator.py`) - Works anywhere, uses fallback data when Jira isn't available
2. **Jira-Integrated Mode** (`jira_standup.py`) - Requires MCP Atlassian integration for real data

## 🚀 Quick Start

### Using with Real Jira Data (MCP Environment)

```python
# In your MCP environment:
from jira_standup import create_jira_integrated_standup

# Create the integrated generator
generator = create_jira_integrated_standup(mcp__atlassian__invoke_tool)

# Generate reports with real data
report = generator.generate_report(days_back=2, template="standard")
print(report)

# Save to file
generator.save_report(report, "my_standup.md")
```

### Using Standalone (Any Environment)

```bash
# Works anywhere - uses fallback data when Jira unavailable
python simple_standup_generator.py --template standard --save
```

## 📋 Available Templates

| Template | Description | Use Case |
|----------|-------------|----------|
| `standard` | Full daily standup format | Team standups |
| `minimal` | Quick one-liner format | Slack updates |
| `executive` | High-level metrics summary | Management reports |

## 🔧 Configuration

The app uses your existing `config.json` or `simple_config.json`:

```json
{
  "atlassian": {
    "site_url": "https://your-site.atlassian.net",
    "jira": {
      "projects": ["ET", "PROJ"]
    },
    "confluence": {
      "spaces": ["ES", "DOCS"]
    }
  },
  "report": {
    "default_days_back": 1,
    "max_items_per_section": 5
  }
}
```

## 🔍 JQL Queries Used

The integration automatically uses these JQL queries:

- **Recent Issues**: `assignee = currentUser() AND updated >= -{days}d ORDER BY updated DESC`
- **Active Work**: `assignee = currentUser() AND status != Done ORDER BY priority DESC`

## 📝 CQL Queries Used

For Confluence, these CQL queries are used:

- **Recent Pages**: `type=page ORDER BY lastModified DESC`
- **My Updates**: `contributor = currentUser() AND lastModified >= -{days}d ORDER BY lastModified DESC`

## 📊 Example Output

### Standard Template
```markdown
# Daily Standup - 2025-12-07

## ✅ Completed Yesterday
- **ET-1**: example task 1

## 🔄 Working On Today
- **ET-2**: new feature implementation

## 📝 Documentation Updates
- **Project Documentation**
- **API Reference**

## 🚧 Blockers
- None at this time
```

### Minimal Template
```
12/07 ✅ ET-1 🔄 ET-2 📝 2 docs
```

### Executive Template
```markdown
# Executive Summary - December 07, 2025

## Key Metrics
- **Completion Rate**: 50%
- **Active Items**: 1
- **Documentation Updates**: 2

## Status
- 1 items completed
- 1 items in progress
- No blockers reported
```

## 🎛️ Command Line Options

```bash
# Basic usage
python simple_standup_generator.py

# Custom lookback period
python simple_standup_generator.py --days 3

# Different template
python simple_standup_generator.py --template minimal

# Save to file
python simple_standup_generator.py --save

# Save with Slack format
python simple_standup_generator.py --save --slack

# Custom output file
python simple_standup_generator.py --save --output "weekly_update.md"

# List available templates
python simple_standup_generator.py --list-templates
```

## 🔌 Integration Architecture

```
┌─────────────────────┐    ┌─────────────────────┐
│  MCP Environment    │    │  Standalone Mode    │
│  (Jira Available)   │    │  (Any Environment)  │
├─────────────────────┤    ├─────────────────────┤
│ jira_standup.py     │    │ simple_standup      │
│ ↓                   │    │ _generator.py       │
│ jira_integration.py │    │ ↓                   │
│ ↓                   │    │ Fallback data       │
│ Real Jira/Conf data │    │                     │
└─────────────────────┘    └─────────────────────┘
           │                          │
           └──────────┬─────────────────┘
                      ↓
            ┌─────────────────────┐
            │  simple_templates.py │
            │  (Shared Templates)  │
            └─────────────────────┘
```

## 🔧 Extending the Integration

### Adding Custom JQL Queries

Edit `jira_integration.py` to add new query types:

```python
def get_blocked_issues_mcp(mcp_invoke_func, site_url: str) -> List[Dict[str, Any]]:
    """Get blocked issues"""
    jql = "assignee = currentUser() AND status = 'Blocked' ORDER BY priority DESC"
    # ... implementation
```

### Adding Custom Templates

Add to `simple_templates.py`:

```python
def my_custom_template(jira_issues: List[Dict], confluence_pages: List[Dict]) -> str:
    """My custom template"""
    return f"Custom report with {len(jira_issues)} issues"

# Register it
TEMPLATES["custom"] = my_custom_template
```

## 🚨 Troubleshooting

### MCP Not Available
```
📋 MCP not available, using fallback data
```
**Solution**: The app gracefully falls back to placeholder data. No action needed for testing.

### Jira Connection Error
```
⚠️ Error fetching Jira issues: [error details]
```
**Solution**: Check your `site_url` in config.json and ensure you have access to the Jira site.

### Invalid JQL/CQL Query
```
400 Bad Request. Details: Could not parse cql
```
**Solution**: The app uses safe, tested queries. If this occurs, check if your Jira/Confluence instance has any restrictions.

## 🎯 Next Steps

1. **Try the basic integration**: Run `python simple_standup_generator.py --save`
2. **Customize templates**: Add your own template in `simple_templates.py`
3. **Automate reports**: Set up scheduled runs with your preferred template
4. **Integrate with workflows**: Use the programmatic API to embed in larger automation

## 🤝 Contributing

To add new features:

1. Add data fetching logic to `jira_integration.py`
2. Add formatting logic to `simple_templates.py`
3. Update configuration in `config.json`
4. Test both standalone and integrated modes

The integration is designed to be **robust** and **backwards-compatible** - it will always work, whether or not Jira is available!