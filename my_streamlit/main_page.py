import streamlit as st

st.title("💩즐거운 끝말잇기 게임💩")
st.text("""
        여기는 끝말잇기를 할 수 있는 페이지입니다.
        아래의 버튼을 누르면 게임을 시작할 수 있습니다.

        ❗'포기합니다.'를 입력하여 게임을 포기할 수 있습니다.
        """)

if "state" not in st.session_state:
    st.session_state.state = False
    st.session_state.used = set()
    st.session_state.prev = None

if st.button("GAME START"):
    st.session_state.state = True

if st.session_state.state:
    prompt = st.chat_input("단어를 입력하세요.")

    if prompt:
        if prompt == "포기합니다.":
            st.write(f"게임을 포기하였습니다.")
            st.write(f"새 게임을 위해 버튼을 다시 눌러주십시오.")
            st.session_state.state = False

        else:
            st.write(f"입력한 단어: {prompt}")
            st.session_state.used.add(prompt)
            st.session_state.prev = prompt            