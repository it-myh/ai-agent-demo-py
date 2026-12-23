import streamlit as st
from openai import OpenAI
import os
# 设置页面配置
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)
# 设置页面标题
st.title("AI智能伴侣")

# 设置一个系统提示
system_prompt = "你是毛永豪"

# 创建一个session_state
if "messages" not in st.session_state:
    st.session_state.messages = []

# 然后遍历session_state.messages，展示历史记录
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# 创建一个OpenAI客户端
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com",
)

# 设置用户聊天输入框
prompt = st.chat_input("请输入你的问题")

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages # 使得大模型理解历史对话，拥有对话记忆
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}},
    )
    # 使用非流式方式获取大模型的回复
    #assistant_reply = response.choices[0].message.content

    # 使用流式方式获取大模型的回复
    assistant_reply = ""
    response_messages = st.empty() # 创建一个空容器，然后每当有新内容时，就写入这个容器，实现流式效果
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            assistant_reply += chunk.choices[0].delta.content
            response_messages.chat_message("assistant").write(assistant_reply)

    st.session_state.messages.append({"role": "assistant", "content": assistant_reply})
    #st.chat_message("assistant").write(assistant_reply)
