import streamlit as st


def footer_home():
    st.markdown("""
        <div style="margin-top:2rem; display:flex; justify-content:center; align-items:center">
            <p style="font-weight:800; color:#D1FAE5; background:rgba(255,255,255,0.14); padding:10px 18px; border-radius:999px;">Created by Asha</p>
        </div>
                """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div style="margin-top:2rem; display:flex; justify-content:center; align-items:center">
            <p style="font-weight:800; color:black; background:rgba(255,255,255,0.55); padding:10px 18px; border-radius:999px;">Created by Asha</p>
        </div>
                """, unsafe_allow_html=True)
