import streamlit as st

st.write("Hello, World!")
st.title("This is a title")
st.subheader("This is a subheader")
st.header("This is a header")
st.markdown("# This is a markdown"
            "## This is a subheader" 
            "### This is a subheader"
            )
user_table = {
    "姓名": ["张三", "李四", "王五", "赵六"],
    "年龄": [18, 19, 20, 21],
    "信息": [{"password": "123456", "age": 18}, {"password": "123456", "age": 19}, {"password": "123456", "age": 20}, {"password": "123456", "age": 21}]
}
st.table(user_table)
st.set_page_config(
    page_title="Ex-stream-ly Cool App",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)