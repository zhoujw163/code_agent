from langchain_community.agent_toolkits import FileManagementToolkit

file_tools = FileManagementToolkit(root_dir=r"C:\Users\Administrator\Desktop\ai\agent-test\.temp").get_tools()