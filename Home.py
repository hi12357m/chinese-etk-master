import streamlit as st

st.set_option("client.showSidebarNavigation", False)

st.set_page_config(
    page_title="Chinese ETK Trainer",
    page_icon="🈶",
    layout="wide"
)

st.markdown("""
<style>
/* All buttons */
div[data-testid="stButton"] button {
    width: 100%;
    height: 180px;
    border-radius: 24px;
    background-color: white;
    color: #26324B;
    border: 2px solid #DCE5F1;
    font-size: 32px !important;
    font-weight: bold;
    box-shadow: 0 6px 16px rgba(15, 23, 42, 0.08);
}

/* Button text */
div[data-testid="stButton"] button p {
    font-size: 32px !important;
    font-weight: 700 !important;
}

/* Simplified button */
div.st-key-simplified button {
    background-color: #4287f5 !important;
    color: white !important;
    border-color: #4287f5 !important;
}

div.st-key-simplified button p {
    color: white !important;
}

/* General hover effect */
div[data-testid="stButton"] button:hover {
    background-color: #E6F9FC;
    border: 2px solid #06B6D4;
    color: #0891B2;
}

/* Simplified hover effect */
div.st-key-simplified button:hover {
    background-color: #2273f5 !important;
    color: white !important;
    border-color: #2273f5 !important;
}

div.st-key-simplified button:hover p {
    color: white !important;
}

/* Traditional button */
div.st-key-traditional button {
    background-color: #2E8B57 !important;
    color: white !important;
    border-color: #2E8B57 !important;
}

div.st-key-traditional button p {
    color: white !important;
}


/* Traditional hover effect */
div.st-key-traditional button:hover {
    background-color: #31c43d !important;
    color: white !important;
    border-color: #31c43d !important;
}

div.st-key-traditional button:hover p {
    color: white !important;
}





""", unsafe_allow_html=True)


st.markdown("""
<h1 style="text-align:center;">
🈶 Chinese ETK Trainer
</h1>
""", unsafe_allow_html=True)


st.write("")

# Learning activities
with st.container(border=True):
    st.subheader("Choose an option")

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        if st.button("Simplified", key="simplified", width="stretch"):
            st.switch_page("pages/HomeSimplified.py")

    with col2:
        if st.button("Traditional", key="traditional", width="stretch", use_container_width=True):
            st.switch_page("pages/HomeTraditional.py")
