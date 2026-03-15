import streamlit as st
import random

def play_game(user_choice):
    item_list = ['rock', 'paper', 'scissors']
    
    if user_choice not in item_list:
        st.session_state.last_result = "❌ Invalid input! Choose rock, paper, or scissors."
        st.rerun()
    
    computer_choice = random.choice(item_list)
    st.session_state.last_result = f"**You:** {user_choice.title()} | **Computer:** {computer_choice.title()}"
    
    # logic part T-T
    if user_choice == computer_choice:
        st.session_state.last_result += "\n**Both choices same: IT'S A DRAW !** "
    elif user_choice == 'rock':
        if computer_choice == 'paper':
            st.session_state.comp_score += 1
            st.session_state.last_result += "\n**Paper covers rock: Peasant WINS!** "
        else:
            st.session_state.user_score += 1
            st.session_state.last_result += "\n**Rock smashes scissors: YOU WIN!**"
    elif user_choice == 'paper':
        if computer_choice == 'scissors':
            st.session_state.comp_score += 1
            st.session_state.last_result += "\n**Scissors cut paper: Peasant WINS (Queen lets a peasant to win hehe)/!** "
        else:
            st.session_state.user_score += 1
            st.session_state.last_result += "\n**Paper covers rock: Queen always win !** "
    elif user_choice == 'scissors':
        if computer_choice == 'rock':
            st.session_state.comp_score += 1
            st.session_state.last_result += "\n**Rock smashes scissors: queen you win!** "
        else:
            st.session_state.user_score += 1
            st.session_state.last_result += "\n**Scissors cut paper: YOU WIN!** "
    
    st.rerun()


st.set_page_config(page_title="RPS Game -Queen", page_icon="🪨", layout="wide")

st.title("Rock Paper Scissors")
st.markdown("---")


if 'user_score' not in st.session_state:
    st.session_state.user_score = 0
if 'comp_score' not in st.session_state:
    st.session_state.comp_score = 0
if 'last_result' not in st.session_state:
    st.session_state.last_result = "Click any button to play!"

col1, col2 = st.columns(2)
col1.metric("**You/queen**", st.session_state.user_score)
col2.metric("**computer/peasant**", st.session_state.comp_score)

st.markdown("---")

# buttons
col_rock, col_paper, col_scissors = st.columns(3)
with col_rock:
    if st.button("🪨 **Rock**", use_container_width=True, type="primary"):
        play_game("rock")
with col_paper:
    if st.button("📄 **Paper**", use_container_width=True):
        play_game("paper")
with col_scissors:
    if st.button("✂️ **Scissors**", use_container_width=True):
        play_game("scissors")

if st.button("🔄 **New Game**", use_container_width=True):
    st.session_state.user_score = 0
    st.session_state.comp_score = 0
    st.session_state.last_result = "WWIII started lets see whose gonna win!"
    st.rerun()

st.markdown("---")
if 'last_result' in st.session_state:
    st.markdown(f"**Last Round:** {st.session_state.last_result}")
