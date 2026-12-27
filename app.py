# app.py
# Run with: streamlit run app.py
import streamlit as st
import time
import heapq
from collections import deque

st.set_page_config(page_title="Mini Sudoku AI Solver", layout="centered")

PUZZLES = [
    [0,0,3,0, 0,0,0,2, 0,1,0,0, 4,0,0,0],
    [1,0,0,0, 0,0,4,0, 0,3,0,0, 0,0,0,2],
    [0,2,0,0, 0,0,0,1, 4,0,0,0, 0,0,2,0],
]

def is_valid(board, idx, val):
    r, c = idx // 4, idx % 4
    for cc in range(4):
        if board[r*4+cc] == val:
            return False
    for rr in range(4):
        if board[rr*4+c] == val:
            return False
    br, bc = (r//2)*2, (c//2)*2
    for rr in range(br, br+2):
        for cc in range(bc, bc+2):
            if board[rr*4+cc] == val:
                return False
    return True

def find_empty(board):
    for i, v in enumerate(board):
        if v == 0:
            return i
    return -1

def heuristic(board):
    return sum(1 for v in board if v == 0)

def bfs_solve(start):
    q = deque([tuple(start)])
    seen = {tuple(start)}
    nodes = 0
    while q:
        board = list(q.popleft())
        nodes += 1
        empty = find_empty(board)
        if empty == -1:
            yield board, -1, nodes
            return
        for v in range(1, 5):
            if is_valid(board, empty, v):
                nb = board.copy()
                nb[empty] = v
                if tuple(nb) not in seen:
                    seen.add(tuple(nb))
                    q.append(tuple(nb))
                    yield nb, empty, nodes
    yield None, -1, nodes

def dfs_solve(start):
    stack = [tuple(start)]
    seen = {tuple(start)}
    nodes = 0
    while stack:
        board = list(stack.pop())
        nodes += 1
        empty = find_empty(board)
        if empty == -1:
            yield board, -1, nodes
            return
        for v in range(4, 0, -1):
            if is_valid(board, empty, v):
                nb = board.copy()
                nb[empty] = v
                if tuple(nb) not in seen:
                    seen.add(tuple(nb))
                    stack.append(tuple(nb))
                    yield nb, empty, nodes
    yield None, -1, nodes

def dls(board, limit, seen, nodes_ref):
    nodes_ref[0] += 1
    empty = find_empty(board)
    if empty == -1:
        yield board, -1, nodes_ref[0]
        return True
    if limit == 0:
        return False
    for v in range(1, 5):
        if is_valid(board, empty, v):
            nb = board.copy()
            nb[empty] = v
            if tuple(nb) not in seen:
                seen.add(tuple(nb))
                yield nb, empty, nodes_ref[0]
                found = yield from dls(nb, limit-1, seen, nodes_ref)
                if found:
                    return True
    return False

def iddfs_solve(start):
    for depth in range(1, 17):
        seen = {tuple(start)}
        nodes_ref = [0]
        found = yield from dls(list(start), depth, seen, nodes_ref)
        if found:
            return
        yield list(start), -1, nodes_ref[0]
    yield None, -1, nodes_ref[0]

def greedy_solve(start):
    pq = [(heuristic(start), 0, tuple(start))]
    seen = {tuple(start)}
    counter = 1
    nodes = 0
    while pq:
        _, _, bt = heapq.heappop(pq)
        board = list(bt)
        nodes += 1
        empty = find_empty(board)
        if empty == -1:
            yield board, -1, nodes
            return
        for v in range(1, 5):
            if is_valid(board, empty, v):
                nb = board.copy()
                nb[empty] = v
                if tuple(nb) not in seen:
                    seen.add(tuple(nb))
                    heapq.heappush(pq, (heuristic(nb), counter, tuple(nb)))
                    counter += 1
                    yield nb, empty, nodes
    yield None, -1, nodes

def astar_solve(start):
    pq = [(heuristic(start), 0, 0, tuple(start))]
    seen = {tuple(start): 0}
    counter = 1
    nodes = 0
    while pq:
        _, g, _, bt = heapq.heappop(pq)
        board = list(bt)
        nodes += 1
        empty = find_empty(board)
        if empty == -1:
            yield board, -1, nodes
            return
        for v in range(1, 5):
            if is_valid(board, empty, v):
                nb = board.copy()
                nb[empty] = v
                ng = g + 1
                if tuple(nb) not in seen or ng < seen[tuple(nb)]:
                    seen[tuple(nb)] = ng
                    heapq.heappush(pq, (ng + heuristic(nb), ng, counter, tuple(nb)))
                    counter += 1
                    yield nb, empty, nodes
    yield None, -1, nodes

METHODS = {
    "BFS": bfs_solve,
    "DFS": dfs_solve,
    "Iterative Deepening (IDDFS)": iddfs_solve,
    "Greedy Best-First": greedy_solve,
    "A* Search": astar_solve,
}

if "board" not in st.session_state:
    st.session_state.board = PUZZLES[0].copy()
    st.session_state.original = PUZZLES[0].copy()
    st.session_state.puzzle_idx = 0

st.title("Mini Sudoku 4x4 - AI Search Visualizer")
st.caption("1 Player Game | Choose a search method and watch the AI solve it live")

col1, col2 = st.columns([1, 1])
with col1:
    method = st.selectbox("Choose Search Method:", list(METHODS.keys()))
with col2:
    speed = st.slider("Animation Speed", 0.05, 0.8, 0.2, help="Lower = Faster")

c1, c2, c3 = st.columns(3)
with c1:
    solve_btn = st.button("Solve", type="primary", use_container_width=True)
with c2:
    if st.button("New Puzzle", use_container_width=True):
        st.session_state.puzzle_idx = (st.session_state.puzzle_idx + 1) % len(PUZZLES)
        st.session_state.original = PUZZLES[st.session_state.puzzle_idx].copy()
        st.session_state.board = PUZZLES[st.session_state.puzzle_idx].copy()
        st.rerun()
with c3:
    if st.button("Reset", use_container_width=True):
        st.session_state.board = st.session_state.original.copy()
        st.rerun()

board_placeholder = st.empty()
stats_placeholder = st.empty()

def render_board(board, highlight=-1):
    html = "<div style='display:grid; grid-template-columns: repeat(4, 70px); gap:4px; justify-content:center; margin:20px 0;'>"
    for r in range(4):
        for c in range(4):
            idx = r*4+c
            val = board[idx]
            is_fixed = st.session_state.original[idx] != 0
            if idx == highlight:
                bg, color = "#FFEB3B", "black"
            elif is_fixed:
                bg, color = "#E0E0E0", "black"
            else:
                bg = "#FFFFFF" if (r//2 + c//2) % 2 == 0 else "#E8F0FF"
                color = "#1565C0"
            html += f"<div style='width:70px; height:70px; background:{bg}; color:{color}; display:flex; align-items:center; justify-content:center; font-size:32px; font-weight:bold; border:2px solid #333; border-radius:8px;'>{val if val!=0 else ''}</div>"
    html += "</div>"
    board_placeholder.markdown(html, unsafe_allow_html=True)

render_board(st.session_state.board)

if solve_btn:
    gen = METHODS[method](st.session_state.board.copy())
    start_time = time.time()
    solved = False
    for board, idx, nodes in gen:
        if board is None:
            st.error("No solution found!")
            break
        st.session_state.board = board
        render_board(board, idx)
        elapsed = time.time() - start_time
        stats_placeholder.info(f"**Method:** {method} | **Nodes Visited:** {nodes} | **Time:** {elapsed:.2f}s | **Current Cell:** {idx+1 if idx!=-1 else 'Done'}")
        if find_empty(board) == -1:
            st.success(f"Solved with {method}! Nodes: {nodes} | Time: {elapsed:.2f}s")
            solved = True
            break
        time.sleep(speed)
    if not solved:
        st.warning("Stopped - try another method or puzzle")

st.divider()
st.markdown("""
**How it works:**
- **BFS:** Explores level by level, guarantees shortest solution
- **DFS:** Goes deep first, then backtracks
- **IDDFS:** DFS with increasing depth limit, low memory + optimal
- **Greedy:** Chooses state with fewest empty cells
- **A*:** Cost + Heuristic, optimal and faster than BFS
""")