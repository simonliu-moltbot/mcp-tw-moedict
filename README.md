# Taiwan Moedict MCP Server (台灣萌典 MCP)

An MCP server that provides access to the **Ministry of Education (Taiwan) Revised Mandarin Dictionary** via [Moedict (萌典)](https://www.moedict.tw/).

這是一個 MCP Server，透過萌典 API 提供教育部國語辭典的查詢功能。

## 🌟 Features
- **Word Lookup**: Get definitions, pronunciation (Bopomofo/Pinyin), and examples.
- **Translation**: Get English, French, and German translations for Chinese words.
- **Zero-Config**: Uses public API, no API key required.

## 🛠 Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/simonliu-moltbot/mcp-tw-moedict.git
   cd mcp-tw-moedict
   ```

2. Create virtual environment and install dependencies:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

### Claude Desktop
Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tw-moedict": {
      "command": "/Users/simonliuyuwei/clawd/projects/mcp-tw-moedict/.venv/bin/python",
      "args": [
        "/Users/simonliuyuwei/clawd/projects/mcp-tw-moedict/src/server.py"
      ]
    }
  }
}
```

### Dive
- **Type**: `stdio`
- **Command**: `/Users/simonliuyuwei/clawd/projects/mcp-tw-moedict/.venv/bin/python`
- **Args**: `/Users/simonliuyuwei/clawd/projects/mcp-tw-moedict/src/server.py`

## 📊 Data Source
- [Moedict (萌典)](https://www.moedict.tw/)
- [Ministry of Education, R.O.C. (Taiwan)](https://www.edu.tw/)

## 📜 License
MIT
