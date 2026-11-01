import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from datetime import datetime

# ==========================================
# PAGE CONFIGURATION & STYLING
# ==========================================
st.set_page_config(
    page_title="Smart Healthcare SPM Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark Mode High-Contrast CSS Fix
st.markdown("""
    <style>
    [data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #334155;
    }
    [data-testid="stMetricLabel"] { color: #94a3b8 !important; font-size: 14px !important; }
    [data-testid="stMetricValue"] { color: #f8fafc !important; font-size: 20px !important; }
    
    .status-card {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        margin-bottom: 20px;
        color: #f8fafc;
    }
    .status-card-danger {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #dc3545;
        margin-bottom: 20px;
        color: #f8fafc;
    }
    .status-card h4, .status-card-danger h4 { color: #ffffff !important; margin-bottom: 10px; }
    .status-card p, .status-card-danger p { color: #cbd5e1 !important; margin-bottom: 5px; }
    </style>
""", unsafe_allow_html=True)


# ==========================================
# 1. DATABASE SETUP & INITIALIZATION
# ==========================================
def DB_CONN():
    return sqlite3.connect('spm_healthcare.db')

def init_db():
    conn = DB_CONN()
    cursor = conn.cursor()
    
    # Project Charter
    cursor.execute('''CREATE TABLE IF NOT EXISTS project_charter (
                        id INTEGER PRIMARY KEY, name TEXT, objective TEXT, budget REAL, deadline TEXT, status TEXT)''')
    
    # Requirements
    cursor.execute('''CREATE TABLE IF NOT EXISTS requirements (
                        id INTEGER PRIMARY KEY, title TEXT, priority TEXT, status TEXT)''')
    
    # Change Requests
    cursor.execute('''CREATE TABLE IF NOT EXISTS change_requests (
                        id INTEGER PRIMARY KEY, description TEXT, cost_impact REAL, schedule_impact INT, status TEXT)''')
    
    # Tasks & Schedule
    cursor.execute('''CREATE TABLE IF NOT EXISTS tasks (
                        id INTEGER PRIMARY KEY, task_name TEXT, assignee TEXT, duration INT, cost REAL, status TEXT, dependency TEXT)''')
    
    # Defects
    cursor.execute('''CREATE TABLE IF NOT EXISTS defects (
                        id INTEGER PRIMARY KEY, module TEXT, severity TEXT, assignee TEXT, status TEXT)''')
    
    # Quality Checklist
    cursor.execute('''CREATE TABLE IF NOT EXISTS quality_checklist (
                        id INTEGER PRIMARY KEY, item TEXT, module TEXT, status TEXT)''')

    # Risks
    cursor.execute('''CREATE TABLE IF NOT EXISTS risks (
                        id INTEGER PRIMARY KEY, risk_desc TEXT, likelihood TEXT, impact TEXT, mitigation TEXT, status TEXT)''')

    # Default Seed Data
    cursor.execute("SELECT COUNT(*) FROM project_charter")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO project_charter VALUES (1, 'Smart Healthcare SPM System', 'Manage 5 Hospitals Network', 5000000, '16 Weeks', 'Active')")
        
        cursor.execute("INSERT INTO requirements VALUES (1, 'Patient Appointment Management', 'High', 'Approved')")
        cursor.execute("INSERT INTO requirements VALUES (2, 'Laboratory Reports & Billing', 'High', 'Approved')")
        cursor.execute("INSERT INTO requirements VALUES (3, 'AI Diagnosis Module', 'Medium', 'Pending')")
        
        cursor.execute("INSERT INTO change_requests VALUES (1, 'Add AI Diagnosis & Mobile App', 800000, 3, 'Approved')")
        
        cursor.execute("INSERT INTO tasks VALUES (1, 'Database Schema Design', 'DB Developer', 2, 500000, 'Completed', 'None')")
        cursor.execute("INSERT INTO tasks VALUES (2, 'Appointment Scheduling Backend', 'Backend Dev 1', 4, 1200000, 'In Progress', 'Task 1')")
        cursor.execute("INSERT INTO tasks VALUES (3, 'Billing Frontend UI', 'Frontend Dev 1', 3, 800000, 'Pending', 'Task 2')")
        
        cursor.execute("INSERT INTO defects VALUES (1, 'Appointment Scheduling Logic Error', 'Critical', 'Backend Dev 1', 'Open')")
        cursor.execute("INSERT INTO defects VALUES (2, 'Patient Record Sync Bug', 'Critical', 'DB Developer', 'Open')")

        cursor.execute("INSERT INTO quality_checklist VALUES (1, 'Patient Data Encryption Standard Compliance', 'Security', 'Passed')")
        cursor.execute("INSERT INTO quality_checklist VALUES (2, 'Appointment API Response Time < 200ms', 'Performance', 'Failed')")

        cursor.execute("INSERT INTO risks VALUES (1, 'Scope Creep (AI Module + App)', 'High', 'High', 'Impact Analysis via CR', 'Active')")
        cursor.execute("INSERT INTO risks VALUES (2, 'Critical Sync Bug in Patient Records', 'High', 'Critical', 'Code Refactoring', 'Mitigating')")

    conn.commit()
    conn.close()

def run_query(query, params=()):
    conn = DB_CONN()
    df = pd.read_sql_query(query, conn, params=params)
    conn.close()
    return df

def execute_query(query, params=()):
    conn = DB_CONN()
    cursor = conn.cursor()
    cursor.execute(query, params)
    conn.commit()
    conn.close()

init_db()


# ==========================================
# 2. NAVIGATION SIDEBAR
# ==========================================
st.sidebar.image("https://img.icons8.com/color/96/hospital-2.png", width=80)
st.sidebar.title("SPM Healthcare")
st.sidebar.caption("Smart Healthcare Management")

selected_tab = st.sidebar.radio(
    "Navigation Modules", 
    ["Dashboard & Charter", "Scope Management & WBS", "Schedule & Resources", "Cost & EVM Analysis", "Quality & Risk Control"]
)


# ==========================================
# 3. MODULE IMPLEMENTATION
# ==========================================

# ------------------------------------------
# MODULE 1: DASHBOARD & CHARTER
# ------------------------------------------
if selected_tab == "Dashboard & Charter":
    st.title("🏥 Project Initiation & Executive Dashboard")
    st.divider()

    charter = run_query("SELECT * FROM project_charter WHERE id=1").iloc[0]

    # Metrics Overview
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Project Name", charter['name'])
    m2.metric("Target Network", charter['objective'])
    m3.metric("Approved Budget", f"PKR {charter['budget']:,.0f}")
    m4.metric("Deadline", charter['deadline'])

    st.subheader("⚠️ High-Level Status Warning")
    st.warning("Project status is currently flagged **WARNING** due to Scope Changes, Budget Overrun, and Critical Quality Defects.")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="status-card">
            <h4>📋 Approved Scope Additions</h4>
            <p><b>Pending/Approved CRs:</b> +PKR 800,000</p>
            <p><b>Timeline Extension:</b> +3 Weeks</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        open_defects_cnt = run_query("SELECT COUNT(*) as count FROM defects WHERE status='Open'").iloc[0]['count']
        st.markdown(f"""
        <div class="status-card-danger">
            <h4>🐞 Unresolved Critical Defects</h4>
            <p><b>Open Defects:</b> {open_defects_cnt} Critical Issues Pending Fix</p>
            <p><b>Impacted Areas:</b> Scheduling & Data Sync</p>
        </div>
        """, unsafe_allow_html=True)

    # Edit Charter Form
    with st.expander("📝 Update Project Charter Details"):
        with st.form("edit_charter_form"):
            u_name = st.text_input("Project Name", charter['name'])
            u_obj = st.text_input("Objective", charter['objective'])
            u_budget = st.number_input("Budget (PKR)", value=float(charter['budget']))
            u_deadline = st.text_input("Deadline", charter['deadline'])
            u_status = st.selectbox("Status", ["Active", "On Hold", "Completed"], index=0)
            
            if st.form_submit_button("Update Project Charter"):
                execute_query("UPDATE project_charter SET name=?, objective=?, budget=?, deadline=?, status=? WHERE id=1",
                              (u_name, u_obj, u_budget, u_deadline, u_status))
                st.success("Project Charter updated successfully!")
                st.rerun()


# ------------------------------------------
# MODULE 2: SCOPE MANAGEMENT & WBS
# ------------------------------------------
elif selected_tab == "Scope Management & WBS":
    st.title("🎯 Scope Management & WBS")
    st.divider()

    tab1, tab2, tab3 = st.tabs(["Requirements Backlog", "Change Requests (CR)", "WBS Diagram"])

    # --- TAB 1: REQUIREMENTS ---
    with tab1:
        st.subheader("Requirements Backlog")
        
        req_df = run_query("SELECT * FROM requirements")
        st.dataframe(req_df, use_container_width=True, hide_index=True)

        col_add, col_edit = st.columns(2)
        
        # Add Requirement Form
        with col_add:
            with st.expander("➕ Add New Requirement"):
                with st.form("add_req_form"):
                    req_title = st.text_input("Requirement Title")
                    req_priority = st.selectbox("Priority", ["High", "Medium", "Low"])
                    req_status = st.selectbox("Status", ["Pending", "Approved", "Rejected"])
                    
                    if st.form_submit_button("Save Requirement"):
                        if req_title.strip():
                            execute_query("INSERT INTO requirements (title, priority, status) VALUES (?, ?, ?)", 
                                          (req_title, req_priority, req_status))
                            st.success("Requirement Added!")
                            st.rerun()
                        else:
                            st.error("Title cannot be empty!")

        # Edit/Delete Requirement
        with col_edit:
            with st.expander("⚙️ Manage Requirement (Edit/Delete)"):
                if not req_df.empty:
                    selected_req_id = st.selectbox("Select Req ID to Manage", req_df['id'])
                    curr_req = req_df[req_df['id'] == selected_req_id].iloc[0]
                    
                    edit_title = st.text_input("Edit Title", curr_req['title'])
                    edit_prio = st.selectbox("Edit Priority", ["High", "Medium", "Low"], index=["High", "Medium", "Low"].index(curr_req['priority']))
                    edit_stat = st.selectbox("Edit Status", ["Pending", "Approved", "Rejected"], index=["Pending", "Approved", "Rejected"].index(curr_req['status']))
                    
                    b_update, b_delete = st.columns(2)
                    if b_update.button("Update Requirement"):
                        execute_query("UPDATE requirements SET title=?, priority=?, status=? WHERE id=?", (edit_title, edit_prio, edit_stat, selected_req_id))
                        st.success("Updated successfully!")
                        st.rerun()
                    if b_delete.button("Delete Requirement"):
                        execute_query("DELETE FROM requirements WHERE id=?", (selected_req_id,))
                        st.success("Deleted successfully!")
                        st.rerun()

    # --- TAB 2: CHANGE REQUESTS ---
    with tab2:
        st.subheader("Scope Change Requests (CR)")
        cr_df = run_query("SELECT * FROM change_requests")
        st.dataframe(cr_df, use_container_width=True, hide_index=True)

        col_cr1, col_cr2 = st.columns(2)
        with col_cr1:
            with st.expander("➕ Submit New Change Request"):
                with st.form("add_cr_form"):
                    cr_desc = st.text_area("Change Description")
                    cr_cost = st.number_input("Cost Impact (PKR)", min_value=0.0)
                    cr_sched = st.number_input("Schedule Impact (Weeks)", min_value=0)
                    cr_stat = st.selectbox("Approval Status", ["Pending", "Approved", "Rejected"])
                    
                    if st.form_submit_button("Submit CR"):
                        if cr_desc.strip():
                            execute_query("INSERT INTO change_requests (description, cost_impact, schedule_impact, status) VALUES (?, ?, ?, ?)",
                                          (cr_desc, cr_cost, cr_sched, cr_stat))
                            st.success("CR Submitted!")
                            st.rerun()
                        else:
                            st.error("Description is required!")

        with col_cr2:
            with st.expander("⚙️ Manage Change Request"):
                if not cr_df.empty:
                    selected_cr_id = st.selectbox("Select CR ID", cr_df['id'])
                    curr_cr = cr_df[cr_df['id'] == selected_cr_id].iloc[0]
                    
                    c_stat = st.selectbox("Update Status", ["Pending", "Approved", "Rejected"], index=["Pending", "Approved", "Rejected"].index(curr_cr['status']))
                    
                    if st.button("Update CR Status"):
                        execute_query("UPDATE change_requests SET status=? WHERE id=?", (c_stat, selected_cr_id))
                        st.success("CR Status Updated!")
                        st.rerun()
                    if st.button("Delete CR"):
                        execute_query("DELETE FROM change_requests WHERE id=?", (selected_cr_id,))
                        st.success("CR Deleted!")
                        st.rerun()

    # --- TAB 3: WBS DIAGRAM ---
    with tab3:
        st.subheader("Hierarchical WBS Breakdown")
        wbs_data = pd.DataFrame({
            "Level 1": ["Smart Healthcare System"] * 5,
            "Level 2": ["1.1 Core System", "1.1 Core System", "1.1 Core System", "1.2 Extended Scope (CR-01)", "1.2 Extended Scope (CR-01)"],
            "Work Package": ["1.1.1 Database Design", "1.1.2 Backend APIs", "1.1.3 Frontend Interface", "1.2.1 AI Diagnosis Module", "1.2.2 Mobile Application"]
        })
        st.dataframe(wbs_data, use_container_width=True, hide_index=True)


# ------------------------------------------
# MODULE 3: SCHEDULE & RESOURCE MANAGEMENT
# ------------------------------------------
elif selected_tab == "Schedule & Resources":
    st.title("📅 Schedule & Resource Management")
    st.divider()

    tasks_df = run_query("SELECT * FROM tasks")
    
    st.subheader("Activity Schedule & Tasks")
    st.dataframe(tasks_df, use_container_width=True, hide_index=True)

    col_t1, col_t2 = st.columns(2)
    
    with col_t1:
        with st.expander("➕ Define New Task"):
            with st.form("add_task_form"):
                t_name = st.text_input("Task Name")
                t_assignee = st.selectbox("Assignee", ["DB Developer", "Backend Dev 1", "Backend Dev 2", "Frontend Dev 1", "Frontend Dev 2", "QA Engineer"])
                t_duration = st.number_input("Duration (Weeks)", min_value=1, value=2)
                t_cost = st.number_input("Allocated Cost (PKR)", min_value=0.0, value=100000.0)
                t_status = st.selectbox("Status", ["Pending", "In Progress", "Completed"])
                t_dep = st.text_input("Dependencies (e.g., Task 1)", "None")
                
                if st.form_submit_button("Create Task"):
                    if t_name.strip():
                        execute_query("INSERT INTO tasks (task_name, assignee, duration, cost, status, dependency) VALUES (?, ?, ?, ?, ?, ?)",
                                      (t_name, t_assignee, t_duration, t_cost, t_status, t_dep))
                        st.success("Task Created!")
                        st.rerun()

    with col_t2:
        with st.expander("⚙️ Manage Tasks (Edit/Delete)"):
            if not tasks_df.empty:
                selected_t_id = st.selectbox("Select Task ID", tasks_df['id'])
                curr_task = tasks_df[tasks_df['id'] == selected_t_id].iloc[0]
                
                ut_status = st.selectbox("Task Status", ["Pending", "In Progress", "Completed"], index=["Pending", "In Progress", "Completed"].index(curr_task['status']))
                ut_dur = st.number_input("Update Duration", value=int(curr_task['duration']))
                
                b_up_t, b_del_t = st.columns(2)
                if b_up_t.button("Update Task"):
                    execute_query("UPDATE tasks SET status=?, duration=? WHERE id=?", (ut_status, ut_dur, selected_t_id))
                    st.success("Task Updated!")
                    st.rerun()
                if b_del_t.button("Delete Task"):
                    execute_query("DELETE FROM tasks WHERE id=?", (selected_t_id,))
                    st.success("Task Deleted!")
                    st.rerun()

    st.subheader("Gantt Timeline View")
    fig = px.bar(
        tasks_df, 
        x="duration", 
        y="task_name", 
        color="status", 
        orientation='h',
        title="Task Duration (Weeks) & Real-time Progress",
        labels={"duration": "Duration (Weeks)", "task_name": "Task Name"},
        color_discrete_map={'Completed': '#28a745', 'In Progress': '#ffc107', 'Pending': '#6c757d'},
        template="plotly_dark"
    )
    st.plotly_chart(fig, use_container_width=True)


# ------------------------------------------
# MODULE 4: COST MANAGEMENT & EVM ANALYSIS
# ------------------------------------------
elif selected_tab == "Cost & EVM Analysis":
    st.title("💰 Cost Management & Earned Value Analysis (EVM)")
    st.divider()

    # Calculated parameters based on case study and tasks database
    pv = 3500000.0   # Planned Value
    ev = 2800000.0   # Earned Value
    ac = 3800000.0   # Actual Cost
    
    cpi = ev / ac if ac > 0 else 0
    spi = ev / pv if pv > 0 else 0

    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
    kpi1.metric("Planned Value (PV)", f"PKR {pv:,.0f}")
    kpi2.metric("Earned Value (EV)", f"PKR {ev:,.0f}")
    kpi3.metric("Actual Cost (AC)", f"PKR {ac:,.0f}")
    kpi4.metric("CPI", f"{cpi:.2f}", delta="-0.26 (Over Budget)", delta_color="inverse")
    kpi5.metric("SPI", f"{spi:.2f}", delta="-0.20 (Behind Schedule)", delta_color="inverse")

    st.divider()

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Cost Comparison (PV vs EV vs AC)")
        fig_evm = go.Figure(data=[
            go.Bar(name='Planned Value (PV)', x=['Budget Status'], y=[pv], marker_color='#17a2b8'),
            go.Bar(name='Earned Value (EV)', x=['Budget Status'], y=[ev], marker_color='#28a745'),
            go.Bar(name='Actual Cost (AC)', x=['Budget Status'], y=[ac], marker_color='#dc3545')
        ])
        fig_evm.update_layout(barmode='group', yaxis_title="Cost in PKR", template="plotly_dark")
        st.plotly_chart(fig_evm, use_container_width=True)

    with col2:
        st.subheader("Performance Index (CPI Gauge)")
        gauge_cpi = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = cpi,
            title = {'text': "Cost Performance Index (CPI)"},
            gauge = {
                'axis': {'range': [0, 2]},
                'bar': {'color': "red" if cpi < 1 else "green"},
                'steps': [
                    {'range': [0, 1], 'color': "#475569"},
                    {'range': [1, 2], 'color': "#1e293b"}
                ],
                'threshold': {'line': {'color': "white", 'width': 4}, 'thickness': 0.75, 'value': 1.0}
            }
        ))
        gauge_cpi.update_layout(height=300, template="plotly_dark")
        st.plotly_chart(gauge_cpi, use_container_width=True)


# ------------------------------------------
# MODULE 5: QUALITY MANAGEMENT & RISK CONTROL
# ------------------------------------------
elif selected_tab == "Quality & Risk Control":
    st.title("🛡️ Quality QA & Risk Control")
    st.divider()

    q_tab1, q_tab2, q_tab3 = st.tabs(["Defects Tracking", "Quality Checklist", "Risk Matrix & PDPC"])

    # --- TAB 1: DEFECT TRACKING ---
    with q_tab1:
        st.subheader("Defect Tracking Log")
        defects_df = run_query("SELECT * FROM defects")
        st.dataframe(defects_df, use_container_width=True, hide_index=True)

        col_d1, col_d2 = st.columns(2)
        with col_d1:
            with st.expander("🐛 Log New Defect"):
                with st.form("add_defect_form"):
                    d_module = st.text_input("Module Name")
                    d_sev = st.selectbox("Severity", ["Critical", "Major", "Minor"])
                    d_assignee = st.selectbox("Assigned To", ["Backend Dev 1", "Backend Dev 2", "Frontend Dev 1", "DB Developer"])
                    d_status = st.selectbox("Status", ["Open", "In Mitigation", "Resolved"])
                    
                    if st.form_submit_button("Report Defect"):
                        if d_module.strip():
                            execute_query("INSERT INTO defects (module, severity, assignee, status) VALUES (?, ?, ?, ?)",
                                          (d_module, d_sev, d_assignee, d_status))
                            st.success("Defect Logged!")
                            st.rerun()

        with col_d2:
            with st.expander("⚙️ Update/Resolve Defect"):
                if not defects_df.empty:
                    sel_d_id = st.selectbox("Select Defect ID", defects_df['id'])
                    curr_d = defects_df[defects_df['id'] == sel_d_id].iloc[0]
                    
                    u_d_stat = st.selectbox("Update Status", ["Open", "In Mitigation", "Resolved"], index=["Open", "In Mitigation", "Resolved"].index(curr_d['status']))
                    
                    b_u_d, b_del_d = st.columns(2)
                    if b_u_d.button("Update Defect"):
                        execute_query("UPDATE defects SET status=? WHERE id=?", (u_d_stat, sel_d_id))
                        st.success("Defect Status Updated!")
                        st.rerun()
                    if b_del_d.button("Delete Defect Record"):
                        execute_query("DELETE FROM defects WHERE id=?", (sel_d_id,))
                        st.success("Defect Record Removed!")
                        st.rerun()

    # --- TAB 2: QUALITY CHECKLIST ---
    with q_tab2:
        st.subheader("Deliverable Quality Inspections")
        qc_df = run_query("SELECT * FROM quality_checklist")
        st.dataframe(qc_df, use_container_width=True, hide_index=True)

        with st.expander("➕ Add Quality Checklist Item"):
            with st.form("add_qc_form"):
                qc_item = st.text_input("Checklist Item / Metric")
                qc_module = st.text_input("Module / Category")
                qc_status = st.selectbox("Inspection Result", ["Passed", "Failed", "Pending"])
                
                if st.form_submit_button("Add Check Item"):
                    execute_query("INSERT INTO quality_checklist (item, module, status) VALUES (?, ?, ?)", (qc_item, qc_module, qc_status))
                    st.success("Checklist Item Added!")
                    st.rerun()

    # --- TAB 3: RISK MATRIX & PDPC ---
    with q_tab3:
        st.subheader("Risk Prioritization Matrix")
        risks_df = run_query("SELECT * FROM risks")
        st.dataframe(risks_df, use_container_width=True, hide_index=True)

        st.subheader("Process Decision Program Chart (PDPC) - Contingency View")
        st.markdown("""
        * **Potential Problem 1:** Delay in AI Diagnosis & Mobile App scope integration.
            * *Countermeasure:* Assign dedicated Backend Dev 2 & re-baseline 3 additional weeks timeline.
        * **Potential Problem 2:** Appointment Scheduling & Record Sync logic errors.
            * *Countermeasure:* Halt frontend integration until DB Developer resolves concurrency locks.
        """)