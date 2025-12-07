# Simplified Daily Standup Generator

A clean, simplified version of the daily standup report generator that focuses on clarity and maintainability.

## Key Improvements Made

### ✅ **Simplified Architecture**
- **Before**: Multiple duplicate files (`daily_standup_generator.py`, `standup_generator_mcp.py`, `standup_generator_real.py`)
- **After**: Single main file (`simple_standup_generator.py`) with clear separation of concerns

### ✅ **Cleaner Templates**
- **Before**: Complex template system with overly detailed classes and methods
- **After**: Simple template functions in `simple_templates.py` - easy to read and extend

### ✅ **Streamlined Configuration**
- **Before**: Complex nested configuration structure
- **After**: Simple, focused configuration in `simple_config.json`

### ✅ **Reduced Complexity**
- **Before**: ~1000+ lines across multiple files with complex inheritance
- **After**: ~150 lines total with clear, readable code

## Usage

### Basic Usage
```bash
# Generate standard report
python simple_standup_generator.py

# Generate minimal format
python simple_standup_generator.py --template minimal

# Save report to file
python simple_standup_generator.py --save

# Include Slack format
python simple_standup_generator.py --save --slack
```

### Available Templates
```bash
# List all available templates
python simple_standup_generator.py --list-templates

# Use different templates
python simple_standup_generator.py --template standard   # Default detailed format
python simple_standup_generator.py --template minimal    # Quick one-liner format  
python simple_standup_generator.py --template executive  # High-level summary
```

### Advanced Options
```bash
# Look back more days
python simple_standup_generator.py --days 3

# Custom output filename
python simple_standup_generator.py --save --output "my_standup.md"
```

## File Structure

### Core Files
- `simple_standup_generator.py` - Main application
- `simple_templates.py` - Template functions
- `simple_config.json` - Configuration

### Generated Reports
- `reports/standup_YYYY-MM-DD.md` - Markdown format
- `reports/standup_YYYY-MM-DD_slack.txt` - Slack format

## Key Benefits

1. **Easy to Understand** - Simple, linear code flow
2. **Easy to Extend** - Add new templates by writing simple functions
3. **Easy to Maintain** - Single responsibility per module
4. **Easy to Test** - Clear separation of data fetching and formatting
5. **Easy to Deploy** - Minimal dependencies and configuration

## Adding Custom Templates

To add a new template, simply add a function to `simple_templates.py`:

```python
def my_custom_template(jira_issues: List[Dict], confluence_pages: List[Dict]) -> str:
    """My custom template description"""
    # Your formatting logic here
    return "formatted report"

# Add to registry
TEMPLATES["custom"] = my_custom_template
```

## Integration with MCP

The simplified version maintains placeholders for MCP integration:

```python
# Replace these placeholder functions with actual MCP calls:
def get_jira_issues(self, days_back: int = 1) -> List[Dict[str, Any]]:
    # TODO: Replace with mcp_atlassian_invoke_tool("search_jira_using_jql", {...})
    
def get_confluence_pages(self, days_back: int = 1) -> List[Dict[str, Any]]:
    # TODO: Replace with mcp_atlassian_invoke_tool("search_confluence_using_cql", {...})
```

This approach makes the code much more maintainable while preserving all functionality!