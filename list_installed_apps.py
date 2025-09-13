#!/usr/bin/env python3
"""
Windows Installed Applications Lister
This script scans the Windows Registry to find and display all installed applications.
"""

import winreg
import sys
from typing import List, Dict, Optional

def get_installed_apps_from_registry(registry_key: int, registry_path: str) -> List[Dict[str, str]]:
    """
    Extract installed applications from a specific registry path.
    
    Args:
        registry_key: Registry hive (e.g., winreg.HKEY_LOCAL_MACHINE)
        registry_path: Path to the registry key containing installed programs
    
    Returns:
        List of dictionaries containing application information
    """
    apps = []
    
    try:
        # Open the registry key
        with winreg.OpenKey(registry_key, registry_path) as key:
            # Get the number of subkeys
            num_subkeys = winreg.QueryInfoKey(key)[0]
            
            # Iterate through all subkeys
            for i in range(num_subkeys):
                try:
                    # Get subkey name
                    subkey_name = winreg.EnumKey(key, i)
                    
                    # Open the subkey
                    with winreg.OpenKey(key, subkey_name) as subkey:
                        app_info = {}
                        
                        # Try to get common application information
                        try:
                            display_name = winreg.QueryValueEx(subkey, "DisplayName")[0]
                            app_info["Name"] = display_name
                        except FileNotFoundError:
                            continue  # Skip if no DisplayName
                        
                        # Get optional information
                        optional_fields = {
                            "Version": "DisplayVersion",
                            "Publisher": "Publisher", 
                            "Install Date": "InstallDate",
                            "Install Location": "InstallLocation",
                            "Uninstall String": "UninstallString",
                            "Size": "EstimatedSize"
                        }
                        
                        for field_name, reg_value in optional_fields.items():
                            try:
                                value = winreg.QueryValueEx(subkey, reg_value)[0]
                                if field_name == "Size" and isinstance(value, int):
                                    # Convert size from KB to MB
                                    app_info[field_name] = f"{value / 1024:.1f} MB"
                                else:
                                    app_info[field_name] = str(value)
                            except FileNotFoundError:
                                app_info[field_name] = "N/A"
                        
                        # Only add if we have a valid display name
                        if app_info.get("Name"):
                            apps.append(app_info)
                            
                except Exception as e:
                    # Skip problematic entries
                    continue
                    
    except Exception as e:
        print(f"Error accessing registry path {registry_path}: {e}")
    
    return apps

def get_all_installed_applications() -> List[Dict[str, str]]:
    """
    Get all installed applications from multiple registry locations.
    
    Returns:
        List of all installed applications
    """
    all_apps = []
    
    # Registry paths where installed programs are typically listed
    registry_paths = [
        # 64-bit programs on 64-bit systems
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
        # 32-bit programs on 64-bit systems
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
        # Current user installed programs
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
    ]
    
    print("Scanning Windows Registry for installed applications...")
    print("This may take a moment...\n")
    
    for registry_key, registry_path in registry_paths:
        apps = get_installed_apps_from_registry(registry_key, registry_path)
        all_apps.extend(apps)
    
    # Remove duplicates based on application name
    seen_names = set()
    unique_apps = []
    for app in all_apps:
        if app["Name"] not in seen_names:
            seen_names.add(app["Name"])
            unique_apps.append(app)
    
    return sorted(unique_apps, key=lambda x: x["Name"].lower())

def display_applications(apps: List[Dict[str, str]], show_details: bool = False):
    """
    Display the applications in a formatted manner.
    
    Args:
        apps: List of application dictionaries
        show_details: Whether to show detailed information
    """
    if not apps:
        print("No installed applications found.")
        return
    
    print(f"Found {len(apps)} installed applications:\n")
    print("=" * 80)
    
    for i, app in enumerate(apps, 1):
        print(f"{i:3d}. {app['Name']}")
        
        if show_details:
            details = ["Version", "Publisher", "Install Date", "Install Location", "Size"]
            for detail in details:
                if app.get(detail) and app[detail] != "N/A":
                    print(f"     {detail}: {app[detail]}")
            print("-" * 60)
        else:
            # Show just version and publisher on the same line if available
            info_parts = []
            if app.get("Version") and app["Version"] != "N/A":
                info_parts.append(f"v{app['Version']}")
            if app.get("Publisher") and app["Publisher"] != "N/A":
                info_parts.append(f"by {app['Publisher']}")
            
            if info_parts:
                print(f"     {' | '.join(info_parts)}")

def main():
    """Main function to run the application lister."""
    print("Windows Installed Applications Scanner")
    print("=" * 40)
    
    # Check if running on Windows
    if sys.platform != "win32":
        print("This script is designed to run on Windows only.")
        return
    
    try:
        # Get all installed applications
        apps = get_all_installed_applications()
        
        # Ask user for display preference
        print(f"\nFound {len(apps)} applications.")
        choice = input("\nShow detailed information? (y/N): ").lower().strip()
        show_details = choice in ['y', 'yes']
        
        print("\n")
        display_applications(apps, show_details)
        
        # Option to save to file
        save_choice = input(f"\nSave list to file? (y/N): ").lower().strip()
        if save_choice in ['y', 'yes']:
            filename = "installed_applications.txt"
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write("Windows Installed Applications\n")
                    f.write("=" * 40 + "\n\n")
                    
                    for i, app in enumerate(apps, 1):
                        f.write(f"{i:3d}. {app['Name']}\n")
                        
                        if app.get("Version") and app["Version"] != "N/A":
                            f.write(f"     Version: {app['Version']}\n")
                        if app.get("Publisher") and app["Publisher"] != "N/A":
                            f.write(f"     Publisher: {app['Publisher']}\n")
                        if app.get("Install Date") and app["Install Date"] != "N/A":
                            f.write(f"     Install Date: {app['Install Date']}\n")
                        if app.get("Install Location") and app["Install Location"] != "N/A":
                            f.write(f"     Install Location: {app['Install Location']}\n")
                        if app.get("Size") and app["Size"] != "N/A":
                            f.write(f"     Size: {app['Size']}\n")
                        f.write("\n")
                
                print(f"Application list saved to: {filename}")
                
            except Exception as e:
                print(f"Error saving to file: {e}")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Make sure you're running this script with appropriate permissions.")

if __name__ == "__main__":
    main()