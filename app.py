import streamlit as st
import random

st.title("🎮 Number Guessing Game")

# Password check
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    password = st.text_input("Enter password:", type="password")
    if st.button("Login"):
        if password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("❌ Wrong password, try again!")
else:
    st.success("✅ Welcome to the game!")
    
    # Game logic
    if "secret_number" not in st.session_state:
        st.session_state.secret_number = random.randint(1, 20)
        st.session_state.guesses = 0
        st.session_state.game_over = False
    
    if not st.session_state.game_over:
        st.write("I'm thinking of a number between 1 and 20.")
        st.write(f"Guesses left: {4 - st.session_state.guesses}")
        
        guess = st.number_input("What's your guess?", min_value=1, max_value=20)
        
        if st.button("Check"):
            st.session_state.guesses += 1
            
            if guess < st.session_state.secret_number:
                st.warning("📉 Too low! Try higher.")
            elif guess > st.session_state.secret_number:
                st.warning("📈 Too high! Try lower.")
            else:
                st.balloons()
                st.success(f"🎉 You won in {st.session_state.guesses} guesses!")
                st.session_state.game_over = True
            
            if st.session_state.guesses >= 4 and guess != st.session_state.secret_number:
                st.error(f"😢 Game Over! The number was {st.session_state.secret_number}")
                st.session_state.game_over = True
    
    if st.session_state.game_over:
        if st.button("Play Again"):
            st.session_state.secret_number = random.randint(1, 20)
            st.session_state.guesses = 0
            st.session_state.game_over = False
            st.rerun()
    
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()
