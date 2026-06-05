import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #0F766E !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#F8FAFC !important;
                    padding:2rem !important;
                    border-radius: 1.4rem !important;
                    border: 2px solid #99F6E4 !important;
                    box-shadow: 0 16px 35px rgba(15, 118, 110, 0.24) !important;
                    text-align:center !important;
                    }

                .stApp div[data-testid="stColumn"]:hover {
                    border-color:#F97316 !important;
                    transform: translateY(-3px);
                    transition: all 0.25s ease-in-out;
                }

                .stApp h1 {
                    color:#D1FAE5 !important;
                    font-size:2.6rem !important;
                }

                .stApp h2, .stApp h3 {
                    color:#134E4A !important;
                    font-size:1.3rem !important;
                }

                .stApp p {
                    font-size:0.9rem !important;
                }

                .stApp button {
                    background-color:#F97316 !important;
                    color:white !important;
                    width:100% !important;
                    box-shadow: 0 8px 18px rgba(249, 115, 22, 0.24) !important;
                }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu,
            footer,
            header,
            [data-testid="stToolbar"],
            [data-testid="stDecoration"],
            [data-testid="stStatusWidget"],
            [data-testid="manage-app-button"],
            .stDeployButton {
                visibility: hidden !important;
                display: none !important;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}
        </style>  

                """
            ,unsafe_allow_html=True)
