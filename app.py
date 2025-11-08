import streamlit as st
import random
from puzzles_data import puzzles  # importing the large question bank

# ------------------------------------------
# PAGE CONFIG
# ------------------------------------------
st.set_page_config(page_title="🧠 Logic Puzzle Quiz", page_icon="🧩", layout="centered")

st.title("🧩 Logic Puzzle & Riddle Quiz")
st.markdown("### Sharpen your mind with logic puzzles! Choose wisely and learn from explanations 🧠")

# ------------------------------------------
# SELECT DIFFICULTY
# ------------------------------------------
difficulty = st.radio("🎯 Select Difficulty Level:", ["Easy", "Medium", "Hard"], horizontal=True)

# ------------------------------------------
# SESSION STATE SETUP
# ------------------------------------------
if "current_puzzle" not in st.session_state:
    st.session_state.current_puzzle = None
if "user_answer" not in st.session_state:
    st.session_state.user_answer = None
if "answered" not in st.session_state:
    st.session_state.answered = False
if "selected" not in st.session_state:
    st.session_state.selected = None

# ------------------------------------------
# BUTTON TO LOAD NEW PUZZLE
# ------------------------------------------
if st.button("🆕 New Puzzle"):
    st.session_state.current_puzzle = random.choice(puzzles[difficulty])
    st.session_state.user_answer = None
    st.session_state.answered = False
    st.session_state.selected = None

# ------------------------------------------
# DISPLAY PUZZLE (MCQ)
# ------------------------------------------
if st.session_state.current_puzzle:
    q = st.session_state.current_puzzle

    st.subheader("🧩 Puzzle Question:")
    st.write(q["question"])

    disabled = st.session_state.answered
    user_choice = st.radio(
        "Choose your answer:",
        q["options"],
        index=None,
        key="mcq_radio",
        disabled=disabled
    )
    st.session_state.selected = user_choice

    if not st.session_state.answered:
        if st.button("✅ Submit Answer"):
            st.session_state.user_answer = user_choice
            st.session_state.answered = True

            if user_choice == q["answer"]:
                st.success("🎉 Correct! Well done!")
                st.info(f"💡 Explanation: {q['explanation']}")
            else:
                st.error(f"❌ Incorrect! You chose {user_choice}.")
                st.info(f"✅ Correct answer: {q['answer']}")
                st.info(f"💡 Explanation: {q['explanation']}")
    else:
        if st.session_state.user_answer == q["answer"]:
            st.success("🎯 Great job! You got it right.")
            st.info(f"💡 Explanation: {q['explanation']}")
        else:
            st.error(f"💥 You answered: {st.session_state.user_answer} — that is incorrect.")
            st.info(f"✅ Correct answer: {q['answer']}")
            st.info(f"💡 Explanation: {q['explanation']}")

else:
    st.info("Click New Puzzle to start playing!")

st.divider()
st.caption("Made with ❤ using Streamlit | 150 logic puzzles with explanations 🧠")