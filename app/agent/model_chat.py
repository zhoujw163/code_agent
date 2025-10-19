# import uuid
#
# from langchain_community.agent_toolkits import FileManagementToolkit
# from langchain_core.output_parsers import StrOutputParser
# from langchain_community.chat_message_histories import FileChatMessageHistory
# from langchain_core.runnables import RunnableWithMessageHistory, RunnableConfig
#
# from app.agent.prompts.multi_chat_prompts import multi_chat_prompt
# from app.agent.model.qwen import llm_qwen
#
# # chat_session_id = uuid.uuid4()
# chat_session_id = '1'
# # 通过 session id 查询对话记录
# def get_session_history(session_id: str):
#     return FileChatMessageHistory(f"{session_id}.json")
#
# # 设置对话保存目录
# file_toolkit = FileManagementToolkit(root_dir=r"C:\Users\Administrator\Desktop\ai\agent-test\.temp")
# file_tools = file_toolkit.get_tools()
#
# llm_with_tools = llm_qwen.bind_tools(tools=file_tools)
#
# chain = multi_chat_prompt | llm_with_tools | StrOutputParser()
#
# # input_messages_key 提示词中的变量名
# # history_messages_key MessagePlaceholder 中的变量名
# # 通过 config 配置将 session_id 作为输入参数传递 get_session_history 函数
# chain_with_history = RunnableWithMessageHistory(
#     runnable=chain,
#     get_session_history=get_session_history,
#     input_messages_key="question",
#     history_messages_key="chat_history"
# )
#
# while True:
#     user_input = input("用户：")
#     if user_input == "exit" or user_input ==  "exit":
#         break
#
#     for chunk in chain_with_history.stream(
#         {"question": user_input},
#         RunnableConfig(configurable={"session_id": chat_session_id})
#     ):
#         print(chunk, end="")
#
#     print("\n")
