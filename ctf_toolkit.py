
__version__ = "1.0.0"

import asyncio
import os
import shutil
import textwrap
from datetime import datetime
from rich.text import Text
from rich.syntax import Syntax
from rich.traceback import Traceback

from textual.app import App, ComposeResult
from textual.containers import Container, VerticalScroll, Horizontal
from textual.widgets import Header, Footer, TabbedContent, TabPane, Input, Button, Static, RichLog, TextArea, Markdown
from textual.reactive import reactive

from dotenv import load_dotenv
from litellm import completion

class TerminalManager:
    """Manages terminal command execution and history."""

    def __init__(self):
        self.history = []
        self.working_directory = os.getcwd()

    async def execute_command(self, command: str):
        """Executes a shell command asynchronously."""
        process = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
            cwd=self.working_directory
        )
        stdout, stderr = await process.communicate()

        decoded_stdout = stdout.decode().strip()
        decoded_stderr = stderr.decode().strip()

        self.history.append({
            "command": command,
            "stdout": decoded_stdout,
            "stderr": decoded_stderr,
            "return_code": process.returncode,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })

        if process.returncode == 0:
            return decoded_stdout, None, process.returncode
        else:
            return None, decoded_stderr, process.returncode

    def get_history(self):
        """Returns the command history."""
        return self.history

    def set_working_directory(self, path: str):
        """Sets the current working directory."""
        if os.path.isdir(path):
            self.working_directory = path
            return True
        return False


class MarkdownManager:
    """Manages markdown content for note-taking and preview."""

    def __init__(self):
        self.content = ""

    def update_content(self, content: str):
        """Updates the markdown content."""
        self.content = content

    def get_content(self) -> str:
        """Retrieves the current markdown content."""
        return self.content


class LLMManager:
    """Integrates AI assistance for CTF challenges using LiteLLM."""

    def __init__(self):
        load_dotenv()  # Load environment variables for API keys
        self.model = os.getenv("LLM_MODEL", "gpt-4o-mini")  # Default to gpt-4o-mini
        self.history = []

    def query_llm(self, prompt: str, context: str) -> str:
        """Queries the LLM with a given prompt and context."""
        messages = [
            {"role": "system", "content": "You are a helpful CTF assistant."},
            {"role": "user", "content": f"Context: {context}\n\nPrompt: {prompt}"}
        ]
        try:
            response = completion(model=self.model, messages=messages)
            ai_response = response.choices[0].message.content
            self.history.append({"prompt": prompt, "context": context, "response": ai_response})
            return ai_response
        except Exception as e:
            return f"Error querying LLM: {e}"

    def get_history(self):
        """Returns the conversation history."""
        return self.history


class SettingsManager:
    """Manages application settings."""

    def __init__(self):
        load_dotenv()  # Load environment variables
        self.settings = {
            "textwrap_enabled": os.getenv("TEXTWRAP_ENABLED", "true").lower() == "true",
            "textwrap_width": int(os.getenv("TEXTWRAP_WIDTH", "80")),
            "markdown_preview_enabled": os.getenv("MARKDOWN_PREVIEW_ENABLED", "true").lower() == "true",
        }

    def get_setting(self, key: str, default=None):
        """Get a setting value."""
        return self.settings.get(key, default)

    def set_setting(self, key: str, value):
        """Set a setting value."""
        self.settings[key] = value

    def toggle_textwrap(self):
        """Toggle text wrapping on/off."""
        self.settings["textwrap_enabled"] = not self.settings["textwrap_enabled"]
        return self.settings["textwrap_enabled"]

    def toggle_markdown_preview(self):
        """Toggle markdown preview on/off."""
        self.settings["markdown_preview_enabled"] = not self.settings["markdown_preview_enabled"]
        return self.settings["markdown_preview_enabled"]

    def save_to_env_file(self):
        """Save current settings to .env file."""
        env_file = ".env"
        lines = []
        
        # Read existing .env file
        try:
            with open(env_file, 'r') as f:
                lines = f.readlines()
        except FileNotFoundError:
            lines = []
        
        # Update or add settings
        settings_to_update = {
            "TEXTWRAP_ENABLED": str(self.settings["textwrap_enabled"]).lower(),
            "TEXTWRAP_WIDTH": str(self.settings["textwrap_width"]),
            "MARKDOWN_PREVIEW_ENABLED": str(self.settings["markdown_preview_enabled"]).lower(),
        }
        
        # Process each line
        updated_lines = []
        settings_updated = set()
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                updated_lines.append(line + '\n')
                continue
            
            key, value = line.split('=', 1)
            key = key.strip()
            if key in settings_to_update:
                updated_lines.append(f"{key}={settings_to_update[key]}\n")
                settings_updated.add(key)
            else:
                updated_lines.append(line + '\n')
        
        # Add any missing settings
        for key, value in settings_to_update.items():
            if key not in settings_updated:
                updated_lines.append(f"{key}={value}\n")
        
        # Write back to file
        with open(env_file, 'w') as f:
            f.writelines(updated_lines)


class PluginManager:
    """Manages external CTF tools and utilities."""

    def __init__(self):
        self.plugins = {
            "CyberChef": {"status": "Not Installed", "description": "Data manipulation", "command": "cyberchef"},
            "John the Ripper": {"status": "Not Installed", "description": "Password cracking", "command": "john"},
            "Wireshark": {"status": "Not Installed", "description": "Network analysis", "command": "wireshark"},
            "Burp Suite": {"status": "Not Installed", "description": "Web security testing", "command": "burpsuite"},
            "Ghidra": {"status": "Not Installed", "description": "Reverse engineering", "command": "ghidraRun"},
        }
        self._check_plugin_status()

    def _check_plugin_status(self):
        """Check actual installation status of plugins."""
        for name, data in self.plugins.items():
            command = data.get("command", name.lower())
            if shutil.which(command):
                self.plugins[name]["status"] = "Installed"
            else:
                self.plugins[name]["status"] = "Not Installed"

    def get_plugin_status(self) -> dict:
        """Returns the status of all managed plugins."""
        return self.plugins

    def update_plugin_status(self, plugin_name: str, status: str) -> bool:
        """Updates the status of a specific plugin."""
        if plugin_name in self.plugins:
            self.plugins[plugin_name]["status"] = status
            return True
        return False

    def add_plugin(self, plugin_name: str, description: str):
        """Adds a new plugin to the manager."""
        if plugin_name not in self.plugins:
            self.plugins[plugin_name] = {"status": "Unknown", "description": description}
            return True
        return False


class TerminalTab(Container):
    """Terminal interface tab."""

    def __init__(self, terminal_manager: TerminalManager, settings_manager: SettingsManager, **kwargs):
        super().__init__(**kwargs)
        self.terminal_manager = terminal_manager
        self.settings_manager = settings_manager

    def compose(self) -> ComposeResult:
        yield RichLog(classes="-output", id="terminal_output")
        yield Input(placeholder="Enter command", id="terminal_input")

    async def on_input_submitted(self, event: Input.Submitted):
        command = event.value
        event.input.value = ""
        output_display = self.query_one("#terminal_output", RichLog)
        output_display.write(Text.from_markup(f"[bold cyan]>>> {command}[/bold cyan]"))

        stdout, stderr, return_code = await self.terminal_manager.execute_command(command)

        if stdout:
            if self.settings_manager.get_setting('textwrap_enabled'):
                wrapped_stdout = textwrap.fill(stdout, width=self.settings_manager.get_setting('textwrap_width'))
                output_display.write(wrapped_stdout)
            else:
                output_display.write(stdout)
        if stderr:
            if self.settings_manager.get_setting('textwrap_enabled'):
                wrapped_stderr = textwrap.fill(stderr, width=self.settings_manager.get_setting('textwrap_width'))
                output_display.write(Text.from_markup(f"[bold bright_red]{wrapped_stderr}[/bold bright_red]"))
            else:
                output_display.write(Text.from_markup(f"[bold bright_red]{stderr}[/bold bright_red]"))
        if return_code != 0:
            output_display.write(Text.from_markup(f"[bold bright_red]Command exited with code {return_code}[/bold bright_red]"))

        output_display.scroll_end()


class MarkdownTab(Container):
    """Markdown editing and preview tab."""

    def __init__(self, markdown_manager: MarkdownManager, settings_manager: SettingsManager, **kwargs):
        super().__init__(**kwargs)
        self.markdown_manager = markdown_manager
        self.settings_manager = settings_manager

    def compose(self) -> ComposeResult:
        with Horizontal(id="markdown_split"):
            yield TextArea(id="markdown_input")
            yield Markdown(id="markdown_preview")

    def on_mount(self) -> None:
        self._update_preview_visibility()

    def _update_preview_visibility(self):
        preview_enabled = self.settings_manager.get_setting('markdown_preview_enabled')
        preview = self.query_one("#markdown_preview", Markdown)
        preview.display = "block" if preview_enabled else "none"
        if preview_enabled:
            self.remove_class("-preview-hidden")
        else:
            self.add_class("-preview-hidden")

    def on_text_area_changed(self, event: TextArea.Changed):
        text_area = self.query_one("#markdown_input", TextArea)
        content = text_area.text
        self.markdown_manager.update_content(content)
        self.query_one("#markdown_preview", Markdown).update(self.markdown_manager.get_content())


class AITab(Container):
    """AI Assistant tab."""

    def __init__(self, llm_manager: LLMManager, settings_manager: SettingsManager, **kwargs):
        super().__init__(**kwargs)
        self.llm_manager = llm_manager
        self.settings_manager = settings_manager

    def compose(self) -> ComposeResult:
        yield RichLog(classes="-output", id="ai_output")
        yield Input(placeholder="Ask the AI assistant", id="ai_input")

    async def on_input_submitted(self, event: Input.Submitted):
        prompt = event.value
        event.input.value = ""
        output_display = self.query_one("#ai_output", RichLog)
        output_display.write(Text.from_markup(f"[bold cyan]You: {prompt}[/bold cyan]"))

        # For now, context is empty. Will be improved later.
        response = await asyncio.to_thread(self.llm_manager.query_llm, prompt, "")
        
        # Wrap AI response if textwrap is enabled
        if self.settings_manager.get_setting('textwrap_enabled'):
            wrapped_response = textwrap.fill(response, width=self.settings_manager.get_setting('textwrap_width'))
            output_display.write(Text.from_markup(f"[bold green]AI: {wrapped_response}[/bold green]"))
        else:
            output_display.write(Text.from_markup(f"[bold green]AI: {response}[/bold green]"))
        
        # Add separator between turns
        output_display.write(Text.from_markup("[dim]---[/dim]"))
        output_display.scroll_end()


class SettingsTab(Container):
    """Settings management tab."""

    def __init__(self, settings_manager: SettingsManager, **kwargs):
        super().__init__(**kwargs)
        self.settings_manager = settings_manager

    def compose(self) -> ComposeResult:
        yield Static("Application Settings", id="settings_title")
        
        # Text Wrap Section
        yield Static("---", id="separator1")
        yield Static(f"Text Wrap: {'Enabled' if self.settings_manager.get_setting('textwrap_enabled') else 'Disabled'}", id="textwrap_status")
        yield Static(f"Wrap Width: {self.settings_manager.get_setting('textwrap_width')} characters", id="textwrap_width")
        textwrap_enabled = self.settings_manager.get_setting('textwrap_enabled')
        yield Button("Disable Text Wrap" if textwrap_enabled else "Enable Text Wrap", 
                    id="toggle_textwrap", 
                    variant="error" if textwrap_enabled else "success")
        
        # Markdown Preview Section
        yield Static("---", id="separator2")
        yield Static(f"Markdown Preview: {'Enabled' if self.settings_manager.get_setting('markdown_preview_enabled') else 'Disabled'}", id="markdown_preview_status")
        markdown_preview_enabled = self.settings_manager.get_setting('markdown_preview_enabled')
        yield Button("Disable Markdown Preview" if markdown_preview_enabled else "Enable Markdown Preview", 
                    id="toggle_markdown_preview", 
                    variant="error" if markdown_preview_enabled else "success")

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "toggle_textwrap":
            new_state = self.settings_manager.toggle_textwrap()
            self.query_one("#textwrap_status", Static).update(f"Text Wrap: {'Enabled' if new_state else 'Disabled'}")
            # Update button text and color
            button = self.query_one("#toggle_textwrap", Button)
            button.label = "Disable Text Wrap" if new_state else "Enable Text Wrap"
            button.variant = "error" if new_state else "success"
            # Save settings to .env file
            self.settings_manager.save_to_env_file()
        elif event.button.id == "toggle_markdown_preview":
            new_state = self.settings_manager.toggle_markdown_preview()
            self.query_one("#markdown_preview_status", Static).update(f"Markdown Preview: {'Enabled' if new_state else 'Disabled'}")
            # Update button text and color
            button = self.query_one("#toggle_markdown_preview", Button)
            button.label = "Disable Markdown Preview" if new_state else "Enable Markdown Preview"
            button.variant = "error" if new_state else "success"
            # Update markdown tab if it exists
            try:
                markdown_tab = self.app.query_one(MarkdownTab)
                markdown_tab._update_preview_visibility()
            except:
                pass
            # Save settings to .env file
            self.settings_manager.save_to_env_file()


class PluginTab(Container):
    """Plugin management tab."""

    def __init__(self, plugin_manager: PluginManager, **kwargs):
        super().__init__(**kwargs)
        self.plugin_manager = plugin_manager

    def compose(self) -> ComposeResult:
        yield Static(self._render_plugins(), id="plugin_status")
        yield Button("Refresh Status", id="refresh_plugins")

    def _render_plugins(self) -> str:
        table_data = "| Tool | Status | Description |\n|---|---|---|\n"
        for name, data in self.plugin_manager.get_plugin_status().items():
            status = data["status"]
            desc = data["description"]
            table_data += f"| {name} | {status} | {desc} |\n"
        return table_data

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "refresh_plugins":
            self.plugin_manager._check_plugin_status()
            self.query_one("#plugin_status", Static).update(self._render_plugins())


class CTFToolkitApp(App):
    """The main CTF Toolkit application."""

    CSS = """
    #markdown_split {
        height: 1fr;
    }
    #markdown_split > TextArea {
        width: 1fr;
        height: 100%;
    }
    #markdown_split > Markdown {
        width: 1fr;
        height: 100%;
    }
    MarkdownTab.-preview-hidden #markdown_input {
        width: 100%;
    }
    """

    BINDINGS = [
        ("ctrl+q", "quit", "Quit"),
        ("ctrl+t", "set_tab('terminal')", "Terminal"),
        ("ctrl+m", "set_tab('markdown')", "Markdown"),
        ("ctrl+a", "set_tab('ai')", "AI Assistant"),
        ("ctrl+p", "set_tab('plugins')", "Plugins"),
        ("ctrl+s", "set_tab('settings')", "Settings"),
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.settings_manager = SettingsManager()
        self.terminal_manager = TerminalManager()
        self.markdown_manager = MarkdownManager()
        self.llm_manager = LLMManager()
        self.plugin_manager = PluginManager()

    def compose(self) -> ComposeResult:
        yield Header()
        yield Footer()
        with TabbedContent(id="tabs"):
            with TabPane("Terminal", id="terminal"):
                yield TerminalTab(self.terminal_manager, self.settings_manager)
            with TabPane("Markdown", id="markdown"):
                yield MarkdownTab(self.markdown_manager, self.settings_manager)
            with TabPane("AI Assistant", id="ai"):
                yield AITab(self.llm_manager, self.settings_manager)
            with TabPane("Plugins", id="plugins"):
                yield PluginTab(self.plugin_manager)
            with TabPane("Settings", id="settings"):
                yield SettingsTab(self.settings_manager)

    def action_set_tab(self, tab_id: str):
        self.query_one("#tabs").active = tab_id

    def action_quit(self):
        self.exit()


if __name__ == "__main__":
    app = CTFToolkitApp()
    app.run()
