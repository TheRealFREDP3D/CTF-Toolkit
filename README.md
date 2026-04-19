# CTF-Toolkit

A comprehensive terminal-based toolkit for Capture The Flag (CTF) competitions, featuring an integrated terminal, markdown editor, AI assistant, and plugin management system.

![Features](features.png)

## Features

- **Terminal Interface**: Execute shell commands with command history and output display
- **Markdown Editor**: Write and preview markdown notes in a split-pane view
- **AI Assistant**: Get AI-powered help for CTF challenges using LiteLLM
- **Plugin Management**: Track and manage external CTF tools (CyberChef, John the Ripper, Wireshark, Burp Suite, Ghidra)
- **Settings**: Customize text wrapping and markdown preview preferences

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/TheRealFredP3D/CTF-Toolkit.git
cd CTF-Toolkit
```

2. Install dependencies using uv:
```bash
uv pip install -r requirements.txt
```

3. Create a `.env` file from the example:
```bash
cp .env.example .env
```

4. Configure your environment variables in `.env`:
```env
# LLM Configuration
LLM_MODEL=gpt-4o-mini

# API Keys (for your LLM provider)
# Example for OpenAI:
OPENAI_API_KEY=your_api_key_here

# Display Settings
TEXTWRAP_ENABLED=true
TEXTWRAP_WIDTH=80
MARKDOWN_PREVIEW_ENABLED=true
```

## Usage

Run the application:
```bash
python ctf_toolkit.py
```

### Keyboard Shortcuts

- `Ctrl+Q` - Quit the application
- `Ctrl+T` - Switch to Terminal tab
- `Ctrl+M` - Switch to Markdown tab
- `Ctrl+A` - Switch to AI Assistant tab
- `Ctrl+P` - Switch to Plugins tab
- `Ctrl+S` - Switch to Settings tab

### Terminal Tab

Execute shell commands directly in the terminal interface. Commands are executed asynchronously, and output is displayed with color-coded formatting.

### Markdown Tab

Write markdown notes in the left pane and see a live preview in the right pane. Toggle the preview visibility in the Settings tab.

### AI Assistant Tab

Ask questions about CTF challenges, get explanations, or request help with specific problems. The AI assistant uses the configured LLM model to provide responses.

### Plugins Tab

View the installation status of common CTF tools:
- CyberChef (Data manipulation)
- John the Ripper (Password cracking)
- Wireshark (Network analysis)
- Burp Suite (Web security testing)
- Ghidra (Reverse engineering)

Click "Refresh Status" to update the installation status of all plugins.

### Settings Tab

Configure application preferences:
- Toggle text wrapping on/off
- Set text wrap width
- Toggle markdown preview visibility

Settings are automatically saved to the `.env` file.

## Configuration

The application loads configuration from the `.env` file. Key settings include:

| Variable | Description | Default |
|----------|-------------|---------|
| `LLM_MODEL` | LLM model to use for AI assistant | `gpt-4o-mini` |
| `TEXTWRAP_ENABLED` | Enable text wrapping in terminal | `true` |
| `TEXTWRAP_WIDTH` | Width for text wrapping | `80` |
| `MARKDOWN_PREVIEW_ENABLED` | Enable markdown preview | `true` |

## Requirements

- textual>=0.40.0
- python-dotenv>=1.0.0
- litellm>=1.0.0

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues, questions, or suggestions, please open an issue on the GitHub repository.
