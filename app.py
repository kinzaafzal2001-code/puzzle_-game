import streamlit as st
import random

st.set_page_config(page_title="Color Puzzle", page_icon="🧩")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#ffb6d9,#b8c9ff,#b5f3e5);
}
h1 {
    color: #642b91;
    text-align: center;
}
div[data-testid="stHorizontalBlock"] {
    flex-wrap: wrap !important;
    gap: 8px !important;
}
div[data-testid="column"] {
    flex: 0 0 calc(33.33% - 8px) !important;
    min-width: 0 !important;
}
.stButton button {
    width: 100%;
    height: 75px;
    background: #8054D8;
    color: white;
    font-size: 25px;
    font-weight: bold;
    border-radius: 15px;
    border: 2px solid white;
}
</style>
""", unsafe_allow_html=True)

st.title("🌈 Color Pop Puzzle")
st.write("Arrange numbers from 1 to 8 in order!")

def new_game():
    board = list(range(1, 9)) + [0]

    for _ in range(8):
        empty = board.index(0)
        r, c = divmod(empty, 3)
        choices = []

        if r > 0: choices.append(empty - 3)
        if r < 2: choices.append(empty + 3)
        if c > 0: choices.append(empty - 1)
        if c < 2: choices.append(empty + 1)

        move = random.choice(choices)
        board[empty], board[move] = board[move], board[empty]

    st.session_state.board = board
    st.session_state.moves = 0

if "board" not in st.session_state:
    new_game()

if st.button("🔀 New Game"):
    new_game()

st.subheader(f"⭐ Moves: {st.session_state.moves}")

board = st.session_state.board

for r in range(3):
    cols = st.columns(3)

    for c in range(3):
        i = r * 3 + c
        value = board[i]

        if cols[c].button(
            str(value) if value else "⬜",
            key=f"tile_{i}",
            disabled=(value == 0)
        ):
            empty = board.index(0)

            if abs(i // 3 - empty // 3) + abs(i % 3 - empty % 3) == 1:
                board[i], board[empty] = board[empty], board[i]
                st.session_state.moves += 1
                st.rerun()

if board == list(range(1, 9)) + [0]:
    st.success("🎉 Congratulations! You Won!")
    st.balloons()

st.caption("💜 Click only the number next to the empty box.")
