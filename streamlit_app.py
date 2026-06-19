import streamlit as st
import json
import os
import re

st.set_page_config(page_title="User Portal", layout="wide")

DB_FILE = "users.json"

# ------------------ DATABASE FUNCTIONS ------------------

def load_users():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w") as f:
            json.dump({}, f)
    with open(DB_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(DB_FILE, "w") as f:
        json.dump(users, f)

# ------------------ SESSION STATE ------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "Login"

if "username" not in st.session_state:
    st.session_state.username = ""

# ------------------ LOGIN FUNCTION ------------------

def login():
    users = load_users()
    username = st.session_state.login_username
    password = st.session_state.login_password

    if username in users and users[username]["password"] == password:
        st.session_state.logged_in = True
        st.session_state.username = username
    else:
        st.error("Invalid username or password")

def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.page = "Login"

# ------------------ REGISTER FUNCTION ------------------

def register():
    users = load_users()
    username = st.session_state.reg_username
    password = st.session_state.reg_password
    email = st.session_state.reg_email

    users[username] = {
        "password": password,
        "email": email,
    }

    save_users(users)
    st.success("Account created successfully! Please login.")
    st.session_state.page = "Login"

# -------- SIDEBAR STYLE --------

st.markdown("""
<style>
/* Make sidebar text bigger */
section[data-testid="stSidebar"] * {
    font-size: 18px !important;
}

/* Style sidebar buttons */
div[data-testid="stSidebar"] button {
    width: 100%;
    height: 50px;
    font-size: 18px !important;
    margin-bottom: 10px;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* Increase sidebar title size */
section[data-testid="stSidebar"] h1 {
    font-size: 32px !important;
}

/* Optional: make sidebar text slightly bigger too */
section[data-testid="stSidebar"] {
    font-size: 18px;
}
</style>
""", unsafe_allow_html=True)

# -------- SIDEBAR CONTENT --------

st.sidebar.image("logoresize.png", use_container_width="stretch")

st.sidebar.divider()
if "sidebar_page" not in st.session_state:
    st.session_state.sidebar_page = "About"
if st.sidebar.button("📘 About", use_container_width=True):
    st.session_state.sidebar_page = "About"
if st.sidebar.button("🪄 Founder", use_container_width=True):
    st.session_state.sidebar_page = "Founder"
if st.sidebar.button("❓ FAQs", use_container_width=True):
    st.session_state.sidebar_page = "FAQs"
if st.sidebar.button("🤝 Collaboration", use_container_width=True):
    st.session_state.sidebar_page = "Collaboration"
if st.sidebar.button("📝 Change Log", use_container_width=True):
    st.session_state.sidebar_page = "Change Log"

st.sidebar.divider()
if st.sidebar.button("🔐 Download ParentLensAI", use_container_width=True):
    st.session_state.sidebar_page = "Download"
if st.sidebar.button("📩 Contact Us", use_container_width=True):
    st.session_state.sidebar_page = "Contact Us"
    st.rerun()

# -------- PAGE CONTENT --------

page = st.session_state.sidebar_page

if page == "About":
    st.title("📘 About")
    st.write("ParentLensAI is an early-stage AI software product currently in beta testing.  \n" 
                "It runs as a privacy-first, on-device AI companion for parents of children with autism,  \n"
                "giving them a single, clear lens into their child’s journey — IEPs, therapies, clinical notes,  \n"
                "challenges, and progress — without ever compromising privacy.")

    st.write("Parents of children with autism are welcome to join us and become our beta testers!")
    st.markdown("Share this link to other beta testers: https://parentlensai.streamlit.app")
    st.markdown("")

    st.subheader("Here is an introduction to the features of the app:")

elif page == "Founder":
    st.title("🪄 Founder")
    st.subheader("Brady Zhou")
    st.image("founder.png", width=200)
    st.markdown("")
    st.write("Founder, ParentLensAI  \n"
            "Student Representative, Walton High School STEM Academy (Class of 2027), Marietta, Georgia  \n"
            "President of FirstStep, an independent student volunteer nonprofit organization serving Atlanta metro area  \n"
            "Finalist of International Science & Engineering Fair (ISEF)  \n"
            "Principal Second Violin, Walton Chamber Orchestra"
            )
    
    st.image("masonbetter.JPG", width=400)

    st.header("The Story Behind ParentLensAI")
    st.write("⠀⠀⠀“What inspired me to create ParentLensAI was watching my parents  \n"
            "navigate the daily challenges of caring for my autistic brother.  \n"
            "⠀⠀⠀Living through our family’s autism care journey gave me firsthand  \n"
            "insight into what overwhelmed parents truly need.  \n"
            "⠀⠀⠀My parents have used and tested every version of ParentLensAI  \n"
            "in real life to manage my brother’s day-to-day care.”  \n"
            "⠀⠀⠀⠀⠀⠀— Brady"         
            )

elif page == "FAQs":
    st.title("❓ Frequently Asked Questions")

    with st.expander("Q: Who is the primary user of ParentLensAI?"):
        st.write("A: The primary users are parents and caregivers of children with autism, especially those managing complex schedules, therapies, medications, school communication, and documentation across multiple providers.")

    with st.expander("Q: How is ParentLensAI different from existing parenting or health apps?"):
        st.write("A: ParentLensAI is not another tracker or generic health app. It acts as a personal AI assistant for parents of children with autism, organizing fragmented information—medical notes, school reports, therapy updates, schedules, and reminders—into one structured, searchable system designed specifically for their daily realities.")

    with st.expander("Q: How does ParentLensAI protect user privacy and sensitive family information?"):
        st.write("A: Privacy is a core design principle. ParentLensAI is built with on-device AI, which runs on parents’ local computers, and gives them full control of their child’s data. Nothing leaves the device without parents explicit consent. No data is shared with or sold to third parties.")

    with st.expander("Q: Is ParentLensAI meant to replace doctors, therapists, or educators?"):
        st.write("A: No. ParentLensAI is a support and organization tool, not a diagnostic or medical decision-making system. Its goal is to help parents stay organized, prepared, and informed so conversations with providers are more effective—not to replace professional care.")

    with st.expander("Q: How will ParentLensAI grow and improve over time?"):
        st.write("A: ParentLensAI follows a roadmap driven by real parent feedback, adding smarter summaries, trend insights, and personalized tools over time. The platform is designed to scale gradually—starting with core organization features and expanding as user needs evolve.")

elif page == "Collaboration":
    st.title("🤝 Collaboration")
    st.write("ParentLensAI is an early-stage startup building privacy-first, on-device AI tools for  \n"
    "families navigating autism and related neurodevelopmental conditions.  \n"
    "We welcome collaboration with individuals and organizations who share our mission,  \n"
    "including autism nonprofits, clinicians, advocates, technical mentors, and mission-aligned angel investors.  \n"
    "We are especially interested in collaborators with experience in **autism, epilepsy, ADHD, or special needs care.**  \n"
    "If you’re interested in working with us, please contact inquiry@parentlens.ai"
    )

elif page == "Contact Us":
    st.title("📩 Contact Us")

    st.subheader("Contact us and give ParentLensAI feedback at inquiry@parentlens.ai")

elif page == "Change Log":
    st.title("📝 Change Log")

    st.header("Version 1.0.0 - 1/25/26")
    st.subheader("MVP Created")
    st.write("LLM, Calendar, Quick Notes, Trends, and File Uploader added")

elif page == "Download":

    if not st.session_state.logged_in:

        if st.session_state.page == "Login":

            st.title("🔐 Login")

            st.text_input("Username", key="login_username", width=600)
            st.text_input("Password", type="password", key="login_password", width=600)

            st.button("Login", on_click=login)

            st.write("Don't have an account?")
            if st.button("Go to Register"):
                st.session_state.page = "Register"
                st.rerun()

        elif st.session_state.page == "Register":
            st.title("📝 Register")
            st.write("Fill out every question to register as a beta tester for ParentLensAI.")

            meds = ["", "Yes", "No"]
            schools = ["", "Private", "Public", "Homeschool", "Other"]
            genders = ["", "Male", "Female", "Other"]
            disorders = ["", "ASD/ADHD", "Other"]
            therapies = ["None", "Speech", "OT", "PT", "ABA", "CBT", "Hippo", "Others"]
            programs = ["None", "IEP", "SB10", "504 Plan", "Medicaid/Katie Beckett", "Other"] 

            st.text_input("Username", key="reg_username", width=600)
            if st.session_state.reg_username in load_users() and st.session_state.reg_username != "":
                st.error("Username already taken", width=600)
            elif (st.session_state.reg_username != ""):
                st.success("Unique username", width=600)

            st.text_input("Password", type="password", key="reg_password", width=600)
            st.text_input("Email", key="reg_email", width=600)
            def is_valid_email(email):
                email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
                return re.match(email_pattern, email) is not None
            if st.session_state.reg_email:
                if not is_valid_email(st.session_state.reg_email):
                    st.error("Please enter a valid email address.", width=600)
                else:
                    st.success("Valid email", width=600)
        
            required_filled = (
            st.session_state.reg_username.strip() != "" and
            st.session_state.reg_password.strip() != "" and
            st.session_state.reg_email.strip() != ""
            )

            st.button(
            "Create Account",
            on_click=register,
            disabled=not required_filled
            )

            if st.button("Back to Login"):
                st.session_state.page = "Login"
                st.rerun()

    else:
        st.write("Parents of children with autism are welcome to join us and become our beta testers!")
        st.link_button("Download HERE", "https://drive.google.com/drive/folders/1K9-1hZRYdFzRoc296yyhZN0fZzPD0MAt?usp=sharing")
        st.markdown("Share this link to other beta testers: https://parentlensai.streamlit.app")
        if st.button("🚪 Logout"):
            logout()
            st.rerun()

