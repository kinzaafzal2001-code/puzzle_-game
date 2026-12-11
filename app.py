import streamlit as st
import random

st.set_page_config(page_title="Puzzle Game", page_icon="🧩")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffb6d9, #b8c9ff, #b5f3e5);
}
h1 { color: #642b91; text-align: center; }
.stButton button {
    background: linear-gradient(90deg, #ff69b4, #8265ff);
    color: white;
    border-radius: 15px;
    height: 65px;
    font-size: 24px;
    font-weight: bold;
    border: none;
}
</style>
""", unsafe_allow_html=True)

st.title("🌈 Color Pop Puzzle")
st.write("Arrange numbers from 1 to 8 in the correct order!")

def new_game():
    board = list(range(1, 9)) + [0]
    for _ in range(150):
        empty = board.index(0)
        row, col = divmod(empty, 3)
        moves = []
        if row > 0: moves.append(empty - 3)
        if row < 2: moves.append(empty + 3)
        if col > 0: moves.append(empty - 1)
        if col < 2: moves.append(empty + 1)
        choice = random.choice(moves)
        board[empty], board[choice] = board[choice], board[empty]

    st.session_state.board = board
    st.session_state.moves = 0

if "board" not in st.session_state:
    new_game()

if st.button("🔀 New Game"):
    new_game()

st.subheader(f"⭐ Moves: {st.session_state.moves}")

board = st.session_state.board

for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        index = row * 3 + col
        value = board[index]

        if cols[col].button(
            str(value) if value else " ",
            key=f"tile_{index}",
            disabled=(value == 0)
        ):
            empty = board.index(0)
            if abs(index // 3 - empty // 3) + abs(index % 3 - empty % 3) == 1:
                board[index], board[empty] = board[empty], board[index]
                st.session_state.moves += 1
                st.rerun()

if board == list(range(1, 9)) + [0]:
    st.success("🎉 Congratulations! You solved the puzzle!")
    st.balloons()