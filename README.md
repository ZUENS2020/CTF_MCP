# CTF MCP Tool: User and Developer Guide

This guide provides all the necessary information to get started with the CTF MCP tool, from running the application to extending it with new tools and using its AI interface.

---

## 1. Overview

The CTF MCP (Multi-purpose Cyber-Security Platform) is a Python application designed to streamline the use of common cybersecurity tools during Capture The Flag (CTF) competitions. It provides:

*   A **Graphical User Interface (GUI)** to easily manage the file paths of your tools.
*   A **unified programming interface (API)** that allows an AI or any other script to execute these tools without needing to know their specific paths.

---

## 2. File Structure

The project is organized into the following key files:

*   `config.json`: This file stores the configuration, specifically the paths to your tools. You can edit this file manually, but it's designed to be managed by the GUI.
    ```json
    {
        "tools": {
            "tshark": ""
        }
    }
    ```

*   `src/main.py`: This is the entry point for the GUI application. It's built using Python's `tkinter` library and contains all the visual elements like input fields, buttons, and text areas.

*   `src/mcp.py`: This file contains the core logic of the application.
    *   **Configuration Functions**: `load_config()` and `save_config()` handle reading from and writing to `config.json`.
    *   **`MCP` Class**: This class is the heart of the tool's programmatic interface. It loads the configuration and provides the `run_tool()` method for executing tools.

---

## 3. How to Run the Application

To run the application, you need Python 3 installed on your system, as `tkinter` is part of the standard library.

1.  Open your terminal or command prompt.
2.  Navigate to the root directory of the project.
3.  Run the following command:

    ```bash
    python3 src/main.py
    ```

This will launch the GUI window.

---

## 4. Using the GUI

The GUI is simple and straightforward:

1.  **TShark Path**: This is the input field where you should enter the full path to your `tshark` executable.
    *   On Linux/macOS, this might be `/usr/bin/tshark` or `/usr/local/bin/tshark`. You can find the path by running `which tshark` in your terminal.
    *   On Windows, this would be the path to `tshark.exe`, for example, `C:\\Program Files\\Wireshark\\tshark.exe`.

2.  **Save Button**: After entering the path, click this button. It saves the path into the `config.json` file. A "Configuration saved." message will appear in the output box below.

3.  **Test TShark Button**: Click this button to verify your configuration. The application will attempt to run `tshark --version` using the saved path.
    *   If successful, the version information for TShark will be displayed in the output box.
    *   If it fails (e.g., the path is wrong), an error message will be displayed instead.

---

## 5. Using the AI Interface (Programmatic Usage)

The primary goal of this tool is to allow a script (or an "AI") to easily run tools. This is done by using the `MCP` class from `src/mcp.py`.

Here is an example of how you would use it in your own Python script:

```python
# example_ai_script.py

from src.mcp import MCP

# 1. Create an instance of the MCP controller
mcp_controller = MCP()

# 2. Define the tool and its arguments
tool_to_run = "tshark"
# Example: run tshark to read a pcap file and filter for http
arguments = ["-r", "capture.pcap", "-Y", "http"]

# 3. Execute the tool
print(f"Running {tool_to_run} with arguments: {arguments}")
stdout, stderr, return_code = mcp_controller.run_tool(tool_to_run, arguments)

# 4. Process the results
if return_code == 0:
    print("Command executed successfully!")
    print("\n--- OUTPUT ---")
    print(stdout)
else:
    print(f"Command failed with return code: {return_code}")
    print("\n--- ERROR ---")
    print(stderr)

```

This script can be run from anywhere as long as the `src` directory is accessible. The `MCP` class handles finding the correct path from `config.json` and executing the command.

---

## 6. How to Add More Tools

Extending the tool with support for other programs like `sqlmap`, `nmap`, or `gobuster` is easy:

1.  **Update `config.json`**: Add a new entry for your tool inside the `"tools"` object.
    ```json
    {
        "tools": {
            "tshark": "/usr/bin/tshark",
            "nmap": "",
            "sqlmap": ""
        }
    }
    ```

2.  **(Optional) Update the GUI**: If you want to manage the new tool from the GUI, you will need to edit `src/main.py` to add a new label, entry field, and potentially a new test button for that tool.

3.  **Use it in your script**: You can immediately use the new tool with the `run_tool` method.
    ```python
    # Run nmap
    stdout, _, _ = mcp_controller.run_tool("nmap", ["-sV", "scanme.nmap.org"])
    print(stdout)
    ```