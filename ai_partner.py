import streamlit as st
import os
from openai import OpenAI
st.set_page_config(
    page_title="重邮答疑系统",
    page_icon="💋",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get help': 'https://www.bilibili.com/',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# 喵~"
    }
)

#初始化
if "messages" not in st.session_state:
    st.session_state.messages = []
#每次更新
for message in st.session_state.messages:
    st.chat_message(message["role"],avatar=message["avatar"],width=message.get("width")).write(message["content"])


prompt = st.chat_input("有什么想问的呀随时可以问我！")
if prompt:#字符串自动转化为布尔值，非空为True，空值为False
    st.session_state.messages.append({"role":"user","content":prompt,"avatar":"🍓","width":"stretch"})
    ai_messages = [
        {"role": msg["role"], "content": msg["content"]} for msg in st.session_state.messages
    ]
    st.chat_message("邮兵",avatar="🍓").write(f" {prompt}")
    # st.chat_message("邮宝",avatar="🍥",width="content")
    # st.write(f"马上马上")

    client = OpenAI(
        # 创建与大模型交互的api对象，deepseek_api_key环境变量，我加在系统变量里了。
        api_key=os.environ.get('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")
    #response是一个树形结构，包含多个属性，每个属性都是一个字典
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[
            {"role": "system",
             "content": "你是一名重庆邮电大学的学姐，回答新生关于学校的问题，语气亲切。"},
            *ai_messages
        ],
        stream=True)
    #流式输出的解析方式
    response_message=st.empty()#创建一个空组件，用于返回大模型的结果
    full_response=""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content=chunk.choices[0].delta.content
            full_response+=content
            response_message.chat_message("邮宝",avatar="🍥").write(full_response)

    # #输出回答(非流式输出)
    # st.chat_message("邮宝",avatar="🍥",width="content").write(response.choices[0].message.content)
    #保存会话
    st.session_state.messages.append({"role":"assistant","avatar":"🍥","content":full_response,"width":"content"})