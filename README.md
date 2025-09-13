# Windows Installed Applications Scanner

A comprehensive Python script that scans your Windows system to discover and list all installed applications with detailed information.

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🚀 Features

- **Complete System Scan**: Scans multiple Windows Registry locations to find all installed programs
- **Detailed Information**: Extracts comprehensive details about each application including:
  - Application name and version
  - Publisher information
  - Installation date
  - Installation location
  - Estimated size
  - Uninstall information
- **Multiple View Modes**: Choose between summary view or detailed view
- **Export Capability**: Save results to a formatted text file
- **Duplicate Removal**: Automatically removes duplicate entries
- **Alphabetical Sorting**: Results are sorted alphabetically for easy browsing
- **Error Handling**: Robust error handling for registry access issues

## 📋 Prerequisites

- Windows operating system
- Python 3.7 or higher
- No additional dependencies required (uses only Python standard library)

## 🔧 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/windows-installed-apps-scanner.git
   cd windows-installed-apps-scanner
   ```

2. **Ensure Python is installed:**
   ```bash
   python --version
   ```

3. **Run the script:**
   ```bash
   python list_installed_apps.py
   ```

## 💻 Usage

### Basic Usage

Simply run the script and follow the interactive prompts:

```bash
python list_installed_apps.py
```

### Example Output

```
Windows Installed Applications Scanner
========================================
Scanning Windows Registry for installed applications...
This may take a moment...

Found 57 applications.

Show detailed information? (y/N): n

Found 57 installed applications:

================================================================================
  1. ASUS Smart Gesture
     v4.0.9 | by ASUS
  2. Bitwarden
     v2025.6.1 | by Bitwarden Inc.
  3. Brave
     v140.1.82.166 | by Brave Software Inc
  4. Microsoft Visual Studio Code (User)
     v1.104.0 | by Microsoft Corporation
  5. Python 3.13.5 (64-bit)
     v3.13.5150.0 | by Python Software Foundation
...

Save list to file? (y/N): y
Application list saved to: installed_applications.txt
```

### Detailed View

When you choose detailed information (y), you'll see comprehensive details for each application:

```
  1. Microsoft Visual Studio Code (User)
     Version: 1.104.0
     Publisher: Microsoft Corporation
     Install Date: 20250913
     Install Location: C:\Users\username\AppData\Local\Programs\Microsoft VS Code\
     Size: 430.5 MB
------------------------------------------------------------
```

## 🗂️ Registry Locations Scanned

The script scans the following Windows Registry locations:

1. **64-bit programs**: `HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall`
2. **32-bit programs**: `HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall`
3. **User programs**: `HKEY_CURRENT_USER\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall`

## 📁 Output Files

When you choose to save the results, the script creates:
- `installed_applications.txt`: A formatted text file containing all discovered applications with their details

## 🛠️ How It Works

1. **Registry Access**: Uses Python's `winreg` module to access Windows Registry
2. **Data Extraction**: Reads application information from registry keys
3. **Data Processing**: Cleans and formats the extracted data
4. **Duplicate Removal**: Removes duplicate entries based on application names
5. **Sorting**: Alphabetically sorts applications for easy browsing
6. **Display**: Presents results in user-friendly format

## 🔍 What Information Is Extracted

For each installed application, the script attempts to extract:

| Field | Description |
|-------|-------------|
| **Name** | Display name of the application |
| **Version** | Version number |
| **Publisher** | Company or developer name |
| **Install Date** | When the application was installed |
| **Install Location** | File system path where app is installed |
| **Size** | Estimated disk space usage (in MB) |
| **Uninstall String** | Command used to uninstall the application |

## 🚨 Error Handling

The script includes comprehensive error handling for:
- Registry access permissions
- Missing registry keys
- Corrupted registry entries
- File system access issues

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🐛 Known Issues

- Some applications may not appear if they don't follow standard Windows installation practices
- Windows Store apps (UWP apps) are not included in registry scans
- Administrative privileges may be required for complete system scan

## 🔮 Future Enhancements

- [ ] Add support for Windows Store/UWP applications
- [ ] Export to JSON/CSV formats
- [ ] GUI version using tkinter
- [ ] Application categorization
- [ ] Size calculation improvements
- [ ] Filter and search capabilities

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/windows-installed-apps-scanner/issues) section
2. Create a new issue with detailed description
3. Include your Python version and Windows version

## 🙏 Acknowledgments

- Thanks to the Python community for excellent documentation on the `winreg` module
- Inspired by various system administration tools and scripts

---

**Note**: This script reads from the Windows Registry but does not modify any system settings. It's completely safe to run and won't affect your installed applications.