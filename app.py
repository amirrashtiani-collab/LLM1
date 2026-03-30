''' from openai import OpenAI
import streamlit as st

st.set_page_config(page_title = "streamlit Chat")
st.title("Chat bot")
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

if "openai_model" not in st.session_state:
    st.session_state["open_model"] = "gpt-4o" '''
# ******************************************
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title = "streamlit Chat")
st.title("Chat bot")

if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False

def complete_setup():
    st.session_state.setup_complete(True)

if not st.session_state:
    st.subheader('Personal information', divider = 'rainbow')

    name = st.text_input(label = "Name", max_chars = None, placeholder = "Enter your name:")

    exprience = st.text_area(label = "Exprience", value ="", height=None, max_chars = None, placeholder = "Describe your experiences")

    skills = st.text_area(label = "Skillds", value ="", height=None, max_chars = None, placeholder = "List your skills")

    st.write(f"**Your Name:** {name}")
    st.write(f"**Your Experiences:** {exprience}")
    st.write(f"**Your Skills:** {skills}")

st.subheader('Company and Position', divider = 'rainbow')

col1, col2 = st.columns(2)
with col1:
    level = st.radio(
        "Choose level",
        key = "visibility",
        options = ["Junior", "Mid-level", "Senior"]
    )

with col2:
    position = st.selectbox(
        "Choose a position",
       
        ("Data Scientist", "Data engineer", "ML engineer", "BI analyst", "Financial analyst")
    )

company = st.selectbox(
        "Choose a company",
       
        ("Amazon", "Meta", "365 Company", "Nestle" , "Spotify")
    )

st.write(f"**Your Information:** {level}, {position} , {company}")
# دریافت کلید API از secrets (که باید در Streamlit secrets تنظیم شده باشد)
api_key = st.secrets["AVALAI_API_KEY"]
base_url = "https://api.avalai.ir/v1"  # آدرس پایه سرویس avalai.ir

# ساخت کلاینت با base_url و api_key جدید
client = OpenAI(api_key=api_key, base_url=base_url)

# نام مدل‌های موجود در avalai.ir را بررسی کنید. معمولاً مشابه gpt-4o یا gpt-4 هستند
if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-4o"  # یا مدل مورد نظر avalai.ir

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "You are an HR executive that interviews an interviewee called {name} with experince {experince} and skills {skills}. You should interview them for the position {level} {position} at the company {company}."}]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

if prompt := st.chat_input("Your Answer."):
    st.session_state.message.append({"role": "user", "content":"prompt"})

if prompt := st.chat_input(name):
    st.session_state.messages.append({"role": "user", "content":"prompt"} )
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        stream = client.chat.completions.create(
            model = st.session_state["openai_model"],
            messages = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages
            ],
            stream=True,
        )
        response = st.write_stream(stream)
    st.session_state.messages.append({"role": "assistant", "content": response})

            