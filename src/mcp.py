import json

CONFIG_FILE = "config.json"

def load_config():
    """Loads the configuration from the JSON file."""
    try:
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"tools": {}}

def save_config(config):
    """Saves the configuration to the JSON file."""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=4)

import subprocess

class MCP:
    def __init__(self):
        self.config = load_config()

    def run_tool(self, tool_name, args=[]):
        """
        Runs a tool with the given arguments.

        :param tool_name: The name of the tool to run (e.g., "tshark").
        :param args: A list of arguments to pass to the tool.
        :return: A tuple containing (stdout, stderr, return_code).
        """
        tool_path = self.config.get("tools", {}).get(tool_name)

        if not tool_path:
            return "", f"Error: Tool '{tool_name}' not configured.", -1

        command = [tool_path] + args

        try:
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            return result.stdout, result.stderr, result.returncode
        except FileNotFoundError:
            return "", f"Error: Executable not found at '{tool_path}'.", -1
        except Exception as e:
            return "", f"An unexpected error occurred: {e}", -1
