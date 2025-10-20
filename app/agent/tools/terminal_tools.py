from app.agent.utils.mcp import create_mcp_stdio_client


async def get_stdio_shell_tools():
    params = {
        "command": "python",
        "args": [
            r"C:\Users\Administrator\Desktop\ai\agent-test\app\agent\mcp\terminal_tools.py",
        ]
    }

    client, tools = await create_mcp_stdio_client(name="terminal_tools", **params)

    return tools
