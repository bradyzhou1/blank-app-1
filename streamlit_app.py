import streamlit as st
import json
import os
import re

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="User Portal", layout="wide")

DB_FILE = "users.json"

# ------------------ THEME ------------------

st.markdown("""
<style>
/* Main app background */
.stApp {
    background-color: #10171c;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background-color: #2B323D;
}
</style>
""", unsafe_allow_html=True)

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

# ------------------ REGISTER FUNCTION ------------------

def register():
    users = load_users()
    username = st.session_state.reg_username
    password = st.session_state.reg_password
    email = st.session_state.reg_email

    gender = st.session_state.reg_gender    
    age = st.session_state.reg_age
    severity = st.session_state.reg_severity
    school_type = st.session_state.reg_school_type
    special_type = st.session_state.reg_special_type
    medication = st.session_state.reg_medication
    therapies = st.session_state.reg_therapies
    programs = st.session_state.reg_programs

    users[username] = {
        "password": password,
        "email": email,
        "gender": gender,
        "age": age,
        "severity": severity,
        "school_type": school_type,
        "special_type": special_type,
        "medication": medication,
        "therapies": therapies,
        "programs": programs
    }

    save_users(users)
    st.success("Account created successfully! Please login.")
    st.session_state.page = "Login"

# ------------------ LOGOUT FUNCTION ------------------

def logout():
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.page = "Login"

# ------------------ UPDATE USERNAME FUNCTION ------------------

def update_username():
    users = load_users()
    old_username = st.session_state.username
    new_username = st.session_state.new_username.strip()

    if new_username == "":
        st.error("Username cannot be empty.")
        return

    if new_username in users:
        st.error("Username already exists.")
        return

    # Copy old data to new username
    users[new_username] = users[old_username]

    # Delete old username
    del users[old_username]

    save_users(users)

    # Update session
    st.session_state.username = new_username

    st.success("✅ Username updated successfully!")
    st.rerun()

# ------------------ UPDATE ACCOUNT FUNCTION ------------------

def update_account():
    users = load_users()
    username = st.session_state.username

    users[username]["email"] = st.session_state.update_email
    users[username]["gender"] = st.session_state.update_gender
    users[username]["age"] = st.session_state.update_age
    users[username]["severity"] = st.session_state.update_severity
    users[username]["school_type"] = st.session_state.update_school_type
    users[username]["medication"] = st.session_state.update_medication
    users[username]["therapies"] = st.session_state.update_therapies
    users[username]["special_type"] = st.session_state.update_special_type
    users[username]["programs"] = st.session_state.update_programs


    # Only change password if user typed something
    if st.session_state.update_password.strip() != "":
        users[username]["password"] = st.session_state.update_password

    save_users(users)
    st.success("✅ Account updated successfully!")

# ☰☰☰☰☰☰☰☰☰☰☰☰ RENDERING ☰☰☰☰☰☰☰☰☰☰☰☰

# ================== NOT LOGGED IN ==================

if not st.session_state.logged_in:

    if st.session_state.page == "Login":
        st.image("logoresize.png", width=600)

        st.markdown(" ")

        st.write("ParentLensAI is an early-stage AI software product currently in beta testing.  \n" 
                 "It runs as a privacy-first, on-device AI companion for parents of children with autism,  \n"
                 "giving them a single, clear lens into their child’s journey — IEPs, therapies, clinical notes,  \n" 
                 "challenges, and progress — without ever compromising privacy.")
        st.write("Parents of children with autism are welcome to join us and become our beta testers!")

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
            
        st.number_input("Child age", min_value=0, max_value=120, key="reg_age", width=160)
        st.selectbox("Child gender", genders, key="reg_gender", width=160)
        st.selectbox("Type of school", schools, key="reg_school_type", width=160)
        st.selectbox("Type of special needs", disorders, key="reg_special_type", width=160)
        st.number_input("Level of severity (1-5)", min_value=0, max_value=5, key="reg_severity", width=160)
        st.multiselect("Is your child covered by any special programs (multiselect)?", programs, key="reg_programs", width=400)
        st.multiselect("Does your child recieve any therapies (multiselect)?", therapies, key="reg_therapies", width=400)
        st.selectbox("Does your child take medications for ASD or other disorders?", meds, key="reg_medication", width=400)
    

        required_filled = (
        st.session_state.reg_username.strip() != "" and
        st.session_state.reg_password.strip() != "" and
        st.session_state.reg_email.strip() != "" and
        st.session_state.reg_gender != "" and
        st.session_state.reg_age != 0 and
        st.session_state.reg_severity != 0 and
        st.session_state.reg_school_type != "" and
        st.session_state.reg_special_type != "" and
        st.session_state.reg_medication != ""
        )

        st.button(
        "Create Account",
        on_click=register,
        disabled=not required_filled
        )

        if st.button("Back to Login"):
            st.session_state.page = "Login"
            st.rerun()

# ================== LOGGED IN ==================

else:

    users = load_users()
    user_data = users[st.session_state.username]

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

    st.sidebar.image("logoresize.png", width="stretch")

    st.sidebar.title(f"🏡 {st.session_state.username}")

    st.sidebar.divider()
    if "sidebar_page" not in st.session_state:
        st.session_state.sidebar_page = "About"
    if st.sidebar.button("📘 About", width="stretch"):
        st.session_state.sidebar_page = "About"
    if st.sidebar.button("🪄 Founder", width="stretch"):
        st.session_state.sidebar_page = "Founder"
    if st.sidebar.button("❓ FAQs", width="stretch"):
        st.session_state.sidebar_page = "FAQs"
    if st.sidebar.button("🤝 Collaboration", width="stretch"):
        st.session_state.sidebar_page = "Collaboration"
    if st.sidebar.button("📝 Change Log", width="stretch"):
        st.session_state.sidebar_page = "Change Log"

    st.sidebar.divider()
    if st.sidebar.button("👤 Account Info", width="stretch"):
        st.session_state.sidebar_page = "Account Info"
    if st.sidebar.button("📩 Contact Us", width="stretch"):
        st.session_state.sidebar_page = "Contact Us"
    if st.sidebar.button("🚪 Logout", width="stretch"):
        logout()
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
        st.link_button("Download HERE", "https://www.google.com")
        st.markdown("Share this link to other beta testers: https://parentlensai.streamlit.app")

    elif page == "Founder":
        st.title("🪄 Founder")
        st.subheader("Brady Zhou")
        st.image("founder.png", width=200)
        st.markdown("")
        st.write("Founder, ParentLensAI  \n"
                "Student Representative, Walton High School STEM Academy (Class of 2027), Marietta, Georgia  \n"
                "President of FirstStep, an independent student volunteer nonprofit organization serving Atlanta metro area  \n"
                "Finalist of Georgia Science & Engineering Fair (GSEF)  \n"
                "Finalist of Georgia Tech K12 InVenture Prize State Final  \n"
                "Principal Second Violin, Walton Chamber Orchestra"
                )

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

    elif page == "Account Info":
        st.title("👤 Account Info")

        users = load_users()
        user_data = users[st.session_state.username]

        st.write("### Change Username")
        st.text_input("New Username", value=st.session_state.username, key="new_username")
        if st.button("Update Username"):
            update_username()
        st.divider()

        st.write("### Update Your Information")

        st.text_input("Email", value=user_data["email"], key="update_email")

        genders = ["Male", "Female", "Other"]
        st.selectbox("Child gender", genders, index=genders.index(user_data["gender"]), key="update_gender")

        st.number_input("Child age", min_value=0, max_value=120, value=user_data["age"], key="update_age")

        schools = ["Private", "Public", "Homeschool"]
        st.selectbox("School Type", schools, index=schools.index(user_data["school_type"]), key="update_school_type")

        disorders = ["", "ASD/ADHD", "Other"]
        st.selectbox("Type of special needs", disorders, index=disorders.index(user_data["special_type"]), key="update_special_type")

        st.number_input("Level of severity (1-5)", min_value=1, max_value=5, value=user_data["severity"], key="update_severity")

        programs = ["None", "IEP", "SB10", "504 Plan", "Medicaid/Katie Beckett", "Other"] 
        st.multiselect("Is your child covered by any special programs (multiselect)?", programs, default=user_data["programs"], key="update_programs")

        therapies = ["None", "Speech", "OT", "PT", "ABA", "CBT", "Hippo", "Others"]
        st.multiselect("Does your child recieve any therapies (multiselect)?", therapies, default=user_data["therapies"], key="update_therapies")

        meds = ["Yes", "No"]
        st.selectbox("Does your child take medications for ASD or other disorders?", meds, index=meds.index(user_data["medication"]), key="update_medication")

        # Password change
        st.text_input("New Password (leave blank to keep current password)", type="password", key="update_password")

        if st.button("💾 Save Changes"):
            update_account()

    elif page == "Change Log":
        st.title("📝 Change Log")

        st.link_button("Download Latest Version HERE", "https://www.google.com")

        st.header("Version 1.0.0 - 1/25/26")
        st.subheader("MVP Created")
        st.write("LLM, Calendar, Quick Notes, Trends, and File Uploader added")
