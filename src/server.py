import sys
import os
import asyncio
import traceback
import json

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure logging to stderr immediately
def log(msg):
    sys.stderr.write(f"[mcp-tw-moedict] {msg}\n")
    sys.stderr.flush()

try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    import mcp.types as types
except ImportError:
    log("CRITICAL: mcp package not found. Please install requirements.txt")
    sys.exit(1)

try:
    import logic
except ImportError as e:
    log(f"CRITICAL: Failed to import logic: {e}")
    # We will continue but tools will fail
    logic = None

app = Server("mcp-tw-moedict")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="lookup_word",
            description="Look up a Chinese word in the Taiwan Ministry of Education Dictionary (Moedict). Returns definitions, pronunciation (Bopomofo/Pinyin), and translations.",
            inputSchema={
                "type": "object",
                "properties": {
                    "word": {
                        "type": "string", 
                        "description": "The Traditional Chinese word to look up (e.g., '電腦', '台灣')."
                    }
                },
                "required": ["word"]
            }
        ),
        types.Tool(
            name="get_translation",
            description="Get English/French/German translations for a Chinese word.",
            inputSchema={
                "type": "object",
                "properties": {
                    "word": {
                        "type": "string",
                        "description": "The Traditional Chinese word to look up."
                    }
                },
                "required": ["word"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    if logic is None:
        return [types.TextContent(type="text", text="Error: Logic module not loaded.")]

    try:
        if name == "lookup_word":
            word = arguments.get("word")
            if not word:
                return [types.TextContent(type="text", text="Error: 'word' argument is required.")]
            
            log(f"Looking up word: {word}")
            raw_data = logic.fetch_definition(word)
            
            if not raw_data:
                return [types.TextContent(type="text", text=f"No definition found for '{word}'.")]
            
            processed = logic.process_definition(raw_data)
            return [types.TextContent(type="text", text=json.dumps(processed, ensure_ascii=False, indent=2))]

        elif name == "get_translation":
            word = arguments.get("word")
            if not word:
                return [types.TextContent(type="text", text="Error: 'word' argument is required.")]
            
            log(f"Getting translation for: {word}")
            raw_data = logic.fetch_definition(word)
            
            if not raw_data:
                return [types.TextContent(type="text", text=f"No definition found for '{word}'.")]
            
            translations = raw_data.get("translation", {})
            if not translations:
                return [types.TextContent(type="text", text=f"No translations found for '{word}'.")]
                
            return [types.TextContent(type="text", text=json.dumps(translations, ensure_ascii=False, indent=2))]
            
        else:
            raise ValueError(f"Unknown tool: {name}")

    except Exception as e:
        log(f"Error executing tool {name}: {e}")
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    log("Starting MCP server...")
    try:
        async with stdio_server() as (read_stream, write_stream):
            await app.run(
                read_stream,
                write_stream,
                app.create_initialization_options()
            )
    except Exception as e:
        log(f"Server crash: {e}")
        traceback.print_exc(file=sys.stderr)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        log("Server stopped by user.")
    except Exception as e:
        log(f"Fatal error: {e}")
