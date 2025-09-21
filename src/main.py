import tkinter as tk
from mcp import MCP, save_config

class MainApplication(tk.Frame):
    def __init__(self, parent, *args, **kwargs):
        tk.Frame.__init__(self, parent, *args, **kwargs)
        self.parent = parent
        self.mcp = MCP()
        self.config = self.mcp.config

        # Set the title
        self.parent.title("CTF MCP")

        # Create and place the widgets
        self.tshark_path_label = tk.Label(self, text="TShark Path:")
        self.tshark_path_label.pack(pady=5)

        self.tshark_path_var = tk.StringVar()
        self.tshark_path_entry = tk.Entry(self, textvariable=self.tshark_path_var, width=50)
        self.tshark_path_entry.pack(pady=5)

        self.save_button = tk.Button(self, text="Save", command=self.save_tshark_path)
        self.save_button.pack(pady=5)

        self.test_button = tk.Button(self, text="Test TShark", command=self.run_tshark_test)
        self.test_button.pack(pady=5)

        self.output_text = tk.Text(self, height=10, width=80)
        self.output_text.pack(pady=10)

        # Load the initial path
        self.load_tshark_path()

    def load_tshark_path(self):
        """Loads the tshark path from the config and sets it in the entry."""
        tshark_path = self.config.get("tools", {}).get("tshark", "")
        self.tshark_path_var.set(tshark_path)

    def save_tshark_path(self):
        """Saves the tshark path to the config file."""
        self.config["tools"]["tshark"] = self.tshark_path_var.get()
        save_config(self.config)
        self.output_text.insert(tk.END, "Configuration saved.\n")


    def run_tshark_test(self):
        """Runs tshark --version and displays the output."""
        self.output_text.delete(1.0, tk.END)
        stdout, stderr, returncode = self.mcp.run_tool("tshark", ["--version"])

        if returncode == 0:
            self.output_text.insert(tk.END, "TShark test successful!\n")
            self.output_text.insert(tk.END, stdout)
        else:
            self.output_text.insert(tk.END, f"TShark test failed (code {returncode}):\n")
            self.output_text.insert(tk.END, stderr)

if __name__ == "__main__":
    root = tk.Tk()
    MainApplication(root).pack(side="top", fill="both", expand=True)
    root.mainloop()
