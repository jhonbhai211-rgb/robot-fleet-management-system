"""
Streamlit web app for the Robot Fleet Management System.

The design lives in this file; all robot rules live in logic.py.
Built with vibe coding as asked in the assignment, then read and
tested against logic.py.
"""

import html

import streamlit as st

from logic import Robot, DeliveryRobot, Fleet

DATA_FILE = "fleet_data.json"

st.set_page_config(
    page_title="Robot Fleet Management System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# Styling: Inter for UI text, Manrope for headings, JetBrains Mono
# for IDs and numbers.
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Manrope:wght@600;700;800&family=JetBrains+Mono:wght@500;700&display=swap');

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp {
        background:
            radial-gradient(900px 420px at 85% -10%, rgba(34,211,238,.20), transparent 60%),
            radial-gradient(800px 420px at -10% 0%, rgba(99,102,241,.18), transparent 60%),
            #f6f8fc;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827 0%, #1e1b4b 100%);
    }
    section[data-testid="stSidebar"] * { color: #e5e7eb !important; }
    section[data-testid="stSidebar"] input {
        color: #111827 !important; border-radius: 10px;
    }

    .hero {
        background: linear-gradient(120deg, #312e81 0%, #4f46e5 48%, #0891b2 100%);
        border-radius: 24px; padding: 30px 34px; color: white;
        box-shadow: 0 18px 40px rgba(79,70,229,.28); margin-bottom: 20px;
    }
    .hero .kicker {
        font-family: 'JetBrains Mono', monospace; font-size: 12px;
        letter-spacing: .22em; text-transform: uppercase; color: #a5f3fc;
    }
    .hero h1 {
        font-family: 'Manrope', sans-serif; font-size: 40px; font-weight: 800;
        margin: 6px 0 6px 0; color: white; line-height: 1.1;
    }
    .hero p { margin: 0; color: #e0e7ff; font-size: 15px; }

    .kpi {
        background: white; border: 1px solid #e5eaf3; border-radius: 18px;
        padding: 18px 20px; box-shadow: 0 8px 24px rgba(15,23,42,.06);
        border-top: 4px solid #6366f1;
    }
    .kpi.cyan { border-top-color: #06b6d4; }
    .kpi.amber { border-top-color: #f59e0b; }
    .kpi.green { border-top-color: #10b981; }
    .kpi.rose { border-top-color: #f43f5e; }
    .kpi .label {
        font-size: 11px; font-weight: 700; letter-spacing: .14em;
        text-transform: uppercase; color: #64748b;
    }
    .kpi .value {
        font-family: 'Manrope', sans-serif; font-size: 34px; font-weight: 800;
        color: #0f172a; line-height: 1.15;
    }
    .kpi .sub { font-size: 12.5px; color: #64748b; }

    .robot-card {
        background: white; border: 1px solid #e5eaf3; border-radius: 18px;
        padding: 18px; margin-bottom: 16px; min-height: 196px;
        box-shadow: 0 8px 24px rgba(15,23,42,.06);
        transition: transform .18s ease, box-shadow .18s ease;
    }
    .robot-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 16px 34px rgba(15,23,42,.12);
    }
    .robot-name {
        font-family: 'Manrope', sans-serif; font-size: 20px;
        font-weight: 800; color: #0f172a;
    }
    .robot-id {
        font-family: 'JetBrains Mono', monospace; font-size: 12px;
        color: #6366f1; font-weight: 700;
    }
    .robot-role { font-size: 13px; color: #64748b; margin-bottom: 12px; }
    .pill {
        display: inline-block; padding: 3px 10px; border-radius: 999px;
        font-size: 11px; font-weight: 700; letter-spacing: .04em;
    }
    .pill-idle { background: #d1fae5; color: #065f46; }
    .pill-busy { background: #e0e7ff; color: #3730a3; }
    .pill-charging { background: #fef3c7; color: #92400e; }
    .battery-track {
        height: 10px; background: #eef2f7; border-radius: 999px;
        overflow: hidden; margin: 6px 0 4px 0;
    }
    .battery-fill { height: 100%; border-radius: 999px; }
    .battery-text {
        font-family: 'JetBrains Mono', monospace; font-size: 12px;
        color: #475569;
    }
    .task-line { font-size: 13px; color: #334155; margin-top: 10px; }
    .meta-line { font-size: 12.5px; color: #64748b; margin-top: 4px; }

    .stButton > button, .stFormSubmitButton > button {
        font-family: 'Inter', sans-serif; font-weight: 700;
        border-radius: 12px; border: none; padding: .62rem 1.2rem;
        background: linear-gradient(120deg, #4f46e5, #0891b2);
        color: white; box-shadow: 0 8px 20px rgba(79,70,229,.28);
        transition: transform .15s ease, box-shadow .15s ease;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        transform: translateY(-1px); color: white;
        box-shadow: 0 12px 26px rgba(79,70,229,.36);
    }
    .stTabs [data-baseweb="tab-list"] { gap: 8px; }
    .stTabs [data-baseweb="tab"] {
        font-family: 'Manrope', sans-serif; font-weight: 700;
        background: white; border: 1px solid #e5eaf3;
        border-radius: 999px; padding: 8px 18px;
    }
    .stTabs [aria-selected="true"] {
        background: #4f46e5 !important; color: white !important;
    }
    div[data-testid="stForm"] {
        background: white; border: 1px solid #e5eaf3;
        border-radius: 18px; padding: 20px;
        box-shadow: 0 8px 24px rgba(15,23,42,.06);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# Data: one Fleet object kept in session state, saved to JSON
# after every change.
# ------------------------------------------------------------------
if "fleet" not in st.session_state:
    st.session_state.fleet = Fleet.load_from_file(DATA_FILE)
fleet = st.session_state.fleet


def save_fleet():
    try:
        fleet.save_to_file(DATA_FILE)
    except OSError:
        # Streamlit Cloud storage can be read-only between restarts;
        # the app still works for the current session.
        pass


def show_message(message):
    if "successfully" in message:
        st.success(message)
    else:
        st.warning(message)


def battery_colour(battery):
    if battery >= 60:
        return "#10b981"
    if battery >= 30:
        return "#f59e0b"
    return "#f43f5e"


# ------------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🤖 Robot Fleet")
    st.caption("OOP Project · 2026–27")
    st.divider()
    search = st.text_input("Search by name or ID")
    status_filter = st.selectbox(
        "Status", ["All", "Idle", "Busy", "Charging"])
    st.divider()
    st.caption("Abhimanyu Singh")
    st.caption("26UAIS0318")
    st.caption("Data saved to fleet_data.json")

# ------------------------------------------------------------------
# Header and KPI cards
# ------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="kicker">Fleet Operations</div>
        <h1>Robot Fleet Dashboard</h1>
        <p>Add robots, assign tasks and deliveries, recharge batteries
           and watch the whole fleet from one place.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

summary = fleet.summary()
kpis = [
    ("", "Total Robots", summary["total"], "in the fleet"),
    ("green", "Available", summary["idle"], "idle and ready"),
    ("cyan", "On Task", summary["busy"], "currently busy"),
    ("amber", "Charging", summary["charging"], "plugged in"),
    ("rose", "Low Battery", summary["low_battery"], "below 30%"),
]
for column, (style, label, value, sub) in zip(st.columns(5), kpis):
    column.markdown(
        f'<div class="kpi {style}"><div class="label">{label}</div>'
        f'<div class="value">{value}</div><div class="sub">{sub}</div></div>',
        unsafe_allow_html=True,
    )
st.write("")

dashboard_tab, add_tab, assign_tab, recharge_tab, status_tab = st.tabs(
    ["Dashboard", "Add Robot", "Assign Task", "Recharge", "Fleet Status"])

# ------------------------------------------------------------------
# Dashboard: one card per robot
# ------------------------------------------------------------------
with dashboard_tab:
    robots = list(fleet.robots.values())
    if search:
        robots = [r for r in robots
                  if search.lower() in r.name.lower()
                  or search.lower() in r.robot_id.lower()]
    if status_filter != "All":
        robots = [r for r in robots if r.status == status_filter]

    if not robots:
        st.info("No robots match. Add one from the Add Robot tab.")
    for start in range(0, len(robots), 3):
        for column, robot in zip(st.columns(3), robots[start:start + 3]):
            task = html.escape(robot.current_task or "No task assigned")
            meta = ""
            if isinstance(robot, DeliveryRobot):
                meta = (f'<div class="meta-line">Capacity '
                        f'{robot.capacity_kg:g} kg · '
                        f'{robot.deliveries_completed} deliveries done</div>')
            column.markdown(
                f"""
                <div class="robot-card">
                    <div class="robot-id">{html.escape(robot.robot_id)}</div>
                    <div class="robot-name">{html.escape(robot.name)}</div>
                    <div class="robot-role">{robot.get_role()}</div>
                    <span class="pill pill-{robot.status.lower()}">{robot.status}</span>
                    <div class="battery-track">
                        <div class="battery-fill" style="width:{robot.battery}%;
                             background:{battery_colour(robot.battery)}"></div>
                    </div>
                    <div class="battery-text">Battery {robot.battery}%</div>
                    <div class="task-line">{task}</div>
                    {meta}
                </div>
                """,
                unsafe_allow_html=True,
            )

# ------------------------------------------------------------------
# Add robot
# ------------------------------------------------------------------
with add_tab:
    st.subheader("Add a new robot")
    with st.form("add_robot_form"):
        left, right = st.columns(2)
        robot_id = left.text_input("Robot ID", placeholder="e.g. R007")
        name = right.text_input("Robot name", placeholder="e.g. Bolt")
        kind = left.radio("Robot type",
                          ["General Robot", "Delivery Robot"],
                          horizontal=True)
        battery = right.slider("Battery %", 0, 100, 100)
        capacity = left.number_input(
            "Capacity in kg (delivery robots only)",
            min_value=1.0, max_value=100.0, value=10.0)
        submitted = st.form_submit_button("Add Robot")
    if submitted:
        if not robot_id.strip() or not name.strip():
            st.warning("Please enter a robot ID and a name.")
        elif kind == "Delivery Robot":
            message = fleet.add_robot(DeliveryRobot(
                robot_id.strip(), name.strip(), battery, capacity))
            save_fleet()
            show_message(message)
        else:
            message = fleet.add_robot(Robot(
                robot_id.strip(), name.strip(), battery))
            save_fleet()
            show_message(message)

# ------------------------------------------------------------------
# Assign task / delivery
# ------------------------------------------------------------------
with assign_tab:
    robot_ids = list(fleet.robots.keys())
    if not robot_ids:
        st.info("Add a robot first.")
    else:
        st.subheader("Assign a general task")
        with st.form("assign_task_form"):
            left, right = st.columns(2)
            chosen = left.selectbox("Robot", robot_ids)
            task = right.text_input(
                "Task", placeholder="e.g. Inspect Warehouse A")
            submitted = st.form_submit_button("Assign Task")
        if submitted:
            if not task.strip():
                st.warning("Please enter a task.")
            else:
                message = fleet.assign_task(chosen, task.strip())
                save_fleet()
                show_message(message)

        st.subheader("Assign a delivery")
        delivery_ids = [r.robot_id for r in fleet.robots.values()
                        if isinstance(r, DeliveryRobot)]
        if not delivery_ids:
            st.info("No delivery robots in the fleet yet.")
        else:
            with st.form("assign_delivery_form"):
                left, middle, right = st.columns(3)
                chosen = left.selectbox("Delivery robot", delivery_ids)
                destination = middle.text_input(
                    "Destination", placeholder="e.g. Block C, Room 204")
                weight = right.number_input(
                    "Package weight (kg)", min_value=0.1,
                    max_value=100.0, value=2.0)
                submitted = st.form_submit_button("Assign Delivery")
            if submitted:
                if not destination.strip():
                    st.warning("Please enter a destination.")
                else:
                    message = fleet.assign_delivery(
                        chosen, destination.strip(), weight)
                    save_fleet()
                    show_message(message)

# ------------------------------------------------------------------
# Recharge / complete task
# ------------------------------------------------------------------
with recharge_tab:
    robot_ids = list(fleet.robots.keys())
    if not robot_ids:
        st.info("Add a robot first.")
    else:
        st.subheader("Recharge or finish a task")
        chosen = st.selectbox("Robot", robot_ids, key="recharge_robot")
        robot = fleet.find_robot(chosen)
        st.markdown(
            f'<div class="battery-text">{html.escape(robot.name)} · '
            f'{robot.status} · Battery {robot.battery}%</div>',
            unsafe_allow_html=True)
        st.progress(robot.battery / 100)
        amount = st.slider("Recharge by %", 10, 100, 50, step=10)
        left, right = st.columns(2)
        if left.button("Recharge Robot", width="stretch"):
            message = fleet.recharge_robot(chosen, amount)
            save_fleet()
            show_message(message)
        if right.button("Complete Current Task", width="stretch"):
            message = fleet.complete_task(chosen)
            save_fleet()
            show_message(message)

# ------------------------------------------------------------------
# Fleet status table
# ------------------------------------------------------------------
with status_tab:
    st.subheader("Fleet status")
    rows = []
    for robot in fleet.robots.values():
        rows.append({
            "ID": robot.robot_id,
            "Name": robot.name,
            "Type": robot.get_role(),
            "Battery %": robot.battery,
            "Status": robot.status,
            "Current Task": robot.current_task or "—",
        })
    if rows:
        st.dataframe(rows, width="stretch", hide_index=True)
        st.caption(
            f"{summary['total']} robots · {summary['deliveries']} "
            "deliveries completed · data saved in fleet_data.json")
    else:
        st.info("No robots in the fleet yet.")
