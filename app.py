import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import streamlit as st
import os
from main import crew # main.py eke crew logic eka gannawa

# --- Page Config ---
st.set_page_config(page_title="AI Research Swarm", page_icon="🚀", layout="wide")

# --- Custom CSS for Background Image ---
# Oya deepu image link eka methanata set karala thiyenne
bg_image_url = "https://media.licdn.com/dms/image/v2/D4E10AQFTQlp-qUn1RQ/image-shrink_800/image-shrink_800/0/1733353612305?e=2147483647&v=beta&t=iPHJQfCYQc6psN0iP7ufxDJc454ZTK0su3NphnRoy38"

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.75)), url("{bg_image_url}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {{
        background-color: rgba(20, 20, 20, 0.8) !important;
        border-right: 1px solid #444;
    }}
    
    /* Input Box styling */
    .stTextInput>div>div>input {{
        background-color: rgba(255, 255, 255, 0.1) !important;
        color: white !important;
    }}

    /* Text Color */
    h1, h2, h3, p, span, label, .stMarkdown {{
        color: white !important;
    }}

    /* Final Report Box */
    .report-output {{
        background-color: rgba(0, 0, 0, 0.6);
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #555;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# --- UI Layout ---
st.title("🚀 Multi-Agent Research Swarm")
st.write("Your AI agents are ready to generate a clean report for you.")

# --- Sidebar ---
with st.sidebar:
    st.image(bg_image_url, caption="Multi-Agent Pipeline", use_container_width=True)
    st.header("Settings")
    topic = st.text_input("Research Topic:", placeholder="e.g. Agriculture in AI")
    run_button = st.button("Launch Research", use_container_width=True)

# --- Execution ---
if run_button:
    if not topic:
        st.error("Please enter a topic!")
    else:
        # Spinner vitharak pennanawa (No Thinking Process Logs)
        try:
            with st.spinner(f"🕵️ Agents are working on '{topic}'... Please wait."):
                # Backend eka run wenawa (Logs terminal eke vitharak penewi)
                final_result = crew.kickoff(inputs={'topic': topic})
            
            st.success("✅ Research Completed!")
            
            st.markdown("---")
            st.subheader("📄 Final Research Report")
            
            # Report eka lassanata container ekaka pennamu
            st.markdown('<div class="report-output">', unsafe_allow_html=True)
            st.markdown(final_result)
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("###")
            # Download Button
            st.download_button(
                label="📥 Download Report (.md)",
                data=str(final_result),
                file_name=f"{topic.replace(' ', '_')}_report.md",
                mime="text/markdown"
            )

        except Exception as e:
            st.error(f"An error occurred: {e}")