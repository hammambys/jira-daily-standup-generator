#!/usr/bin/env python3
"""
Setup script for Daily Standup Generator

Helps users get started quickly with the application.
"""

import os
import json
import sys
from pathlib import Path


def create_reports_directory():
    """Create reports directory if it doesn't exist"""
    reports_dir = Path("reports")
    if not reports_dir.exists():
        reports_dir.mkdir()
        print("✅ Created 'reports' directory")
    else:
        print("📁 Reports directory already exists")


def verify_config():
    """Verify and optionally update configuration"""
    config_file = Path("config.json")
    
    if not config_file.exists():
        print("❌ config.json not found!")
        return False
    
    try:
        with open(config_file) as f:
            config = json.load(f)
        
        site_url = config.get('atlassian', {}).get('site_url', '')
        print(f"✅ Configuration loaded")
        print(f"   Site URL: {site_url}")
        
        # Ask user if they want to update the configuration
        if 'hammambenyounes' in site_url:
            print("\n🔧 Configuration Setup")
            print("   The config is set to the demo site. You may want to update it.")
            print(f"   Current site: {site_url}")
            
            update = input("   Update site URL? (y/n): ").lower().strip()
            if update == 'y':
                new_site = input("   Enter your Atlassian site URL: ").strip()
                if new_site:
                    config['atlassian']['site_url'] = new_site
                    
                    with open(config_file, 'w') as f:
                        json.dump(config, f, indent=2)
                    print(f"✅ Updated site URL to: {new_site}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error reading config: {e}")
        return False


def check_dependencies():
    """Check if all dependencies are available"""
    print("🔍 Checking dependencies...")
    
    required_modules = ['json', 'os', 'sys', 'datetime', 'typing', 'argparse']
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"   ✅ {module}")
        except ImportError:
            print(f"   ❌ {module} - Missing!")
            return False
    
    print("✅ All core dependencies available")
    return True


def test_applications():
    """Test that the simplified application runs without errors"""
    print("🧪 Testing simplified standup generator...")
    
    try:
        import subprocess
        result = subprocess.run("python simple_standup_generator.py --help", 
                              shell=True, capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("   ✅ Simple standup generator is working")
        else:
            print("   ⚠️  Simple standup generator needs attention")
    except Exception as e:
        print(f"   ❌ Test failed: {e}")


def show_usage_examples():
    """Show usage examples to the user"""
    print("\n🚀 Ready to Generate Standup Reports!")
    print("=" * 50)
    print()
    print("📋 Simple Usage Examples:")
    print()
    print("1. Generate today's standup:")
    print("   python simple_standup_generator.py")
    print()
    print("2. Generate and save report:")
    print("   python simple_standup_generator.py --save")
    print()
    print("3. Look back 2 days:")
    print("   python simple_standup_generator.py --days 2")
    print()
    print("4. Use minimal format:")
    print("   python simple_standup_generator.py --template minimal")
    print()
    print("5. List available templates:")
    print("   python simple_standup_generator.py --list-templates")
    print()
    print("6. Generate with Slack format:")
    print("   python simple_standup_generator.py --save --slack")
    print()
    print("📚 For more options, run:")
    print("   python simple_standup_generator.py --help")
    print()


def main():
    """Main setup function"""
    print("Daily Standup Generator - Setup")
    print("=" * 40)
    print()
    
    # Setup steps
    steps = [
        ("Create directories", create_reports_directory),
        ("Verify configuration", verify_config),
        ("Check dependencies", check_dependencies),
        ("Test applications", test_applications)
    ]
    
    all_passed = True
    
    for step_name, step_func in steps:
        print(f"🔧 {step_name}...")
        try:
            result = step_func()
            if result is False:
                all_passed = False
        except Exception as e:
            print(f"   ❌ Error in {step_name}: {e}")
            all_passed = False
        print()
    
    # Summary
    if all_passed:
        print("🎉 Setup completed successfully!")
        show_usage_examples()
    else:
        print("⚠️  Setup completed with some issues.")
        print("   Check the messages above for details.")
        print()
        print("🔧 Common solutions:")
        print("   1. Ensure you have Python 3.7+ installed")
        print("   2. Check that all files are in the same directory")
        print("   3. Verify your Atlassian site URL in config.json")
        print()


if __name__ == "__main__":
    main()