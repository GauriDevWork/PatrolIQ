import streamlit as st
from streamlit_app.Home import main as home_main

st.set_page_config(page_title='PatrolIQ', layout='wide')

pages = {
    "Home": home_main,
}

st.sidebar.title("PatrolIQ")
selection = st.sidebar.radio("Go to", list(pages.keys()))
pages[selection]()
