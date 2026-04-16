import streamlit as st
import os
import shutil
import time

# ---------------- SETUP ----------------
DISKS = ["disks/disk1", "disks/disk2", "disks/disk3"]

for d in DISKS:
    os.makedirs(d, exist_ok=True)

# ---------------- STATE ----------------
if "logs" not in st.session_state:
    st.session_state.logs = []

# ---------------- UTILS ----------------
def split_blocks(data, size):
    return [list(data[i:i+size]) for i in range(0, len(data), size)]

def calculate_parity(block):
    parity = 0
    for ch in block:
        parity ^= ord(ch)
    return chr(parity)

# ---------------- RAID LOGIC ----------------
def raid0(data):
    disks = [[] for _ in range(3)]
    for i, ch in enumerate(data):
        disks[i % 3].append(ch)
    return disks

def raid1(data):
    return [list(data) for _ in range(3)]

def raid5(data):
    disks = [[] for _ in range(3)]
    blocks = split_blocks(data, 2)

    for block in blocks:
        parity = calculate_parity(block)

        for i in range(3):
            if i < len(block):
                disks[i].append(block[i])
            else:
                disks[i].append(f"P({parity})")  # mark parity clearly

    return disks

def get_distribution(data, raid):
    if raid == "RAID 0":
        return raid0(data)
    elif raid == "RAID 1":
        return raid1(data)
    elif raid == "RAID 5":
        return raid5(data)

# ---------------- LOG ----------------
def log(msg):
    st.session_state.logs.append(msg)

# ---------------- VISUALIZATION ----------------
def visualize(disks):
    st.markdown("## ⚡ RAID Process")

    cols = st.columns(len(disks))

    for i, disk in enumerate(disks):
        with cols[i]:
            if os.path.exists(DISKS[i]):
                st.success(f"💽 Disk {i+1}")
            else:
                st.error(f"💽 Disk {i+1} FAILED")

            for block in disk:
                color = "#ef4444" if "P(" in block else "#22c55e"

                st.markdown(f"""
                <div style="
                    padding:12px;
                    margin:6px;
                    border-radius:10px;
                    background-color:{color};
                    text-align:center;
                    font-weight:bold;
                    color:white;
                    font-size:18px;
                ">
                {block}
                </div>
                """, unsafe_allow_html=True)

# ---------------- ANIMATION ----------------
def animate(data, raid):
    st.markdown("## 🚀 Live Data Flow")

    disks = [[] for _ in range(3)]
    placeholder = st.empty()

    for i, ch in enumerate(data):

        if raid == "RAID 0":
            disks[i % 3].append(ch)

        elif raid == "RAID 1":
            for d in disks:
                d.append(ch)

        elif raid == "RAID 5":
            disks[i % 3].append(ch)  # simplified animation

        with placeholder.container():
            visualize(disks)

        time.sleep(0.4)

# ---------------- UI ----------------
st.set_page_config(layout="wide")
st.title("💾 RAID Storage Visualizer")

raid_level = st.selectbox("Select RAID Level", ["RAID 0", "RAID 1", "RAID 5"])
data_input = st.text_input("Enter Data (e.g. HELLO)")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("Show Process"):
        disks = get_distribution(data_input, raid_level)
        visualize(disks)
        log(f"{raid_level} distribution shown")

with col2:
    if st.button("Animate"):
        animate(data_input, raid_level)
        log(f"{raid_level} animation executed")

with col3:
    if st.button("Fail Disk 2"):
        shutil.rmtree(DISKS[1], ignore_errors=True)
        log("Disk 2 failed")

# ---------------- RECOVERY ----------------
if st.button("Recover System"):
    for d in DISKS:
        os.makedirs(d, exist_ok=True)
    log("System recovered")

# ---------------- LOG PANEL ----------------
st.markdown("## 📜 Logs")
for l in st.session_state.logs:
    st.write(f"- {l}")