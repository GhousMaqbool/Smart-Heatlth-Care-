# 🏥 Smart Healthcare Project Management System

An interactive, web-based Software Project Management (SPM) dashboard built with **Streamlit**, **Python**, and **SQLite**. Designed for planning, executing, monitoring, and controlling healthcare software projects using SPM principles, Earned Value Management (EVM), and Quality Control frameworks.

---

## 📌 Project Overview & Case Study

This system manages a **Smart Healthcare System** development project for a network of 5 hospitals within a **16-week baseline timeline** and a **PKR 5,000,000 baseline budget**.

### Key Specifications:
* **Core Modules:** Patient Appointments, Lab Reports & Billing, Doctor Schedules, Online Consultations, Hospital Billing.
* **Scope Additions (CR-01):** AI-based Preliminary Diagnosis Module & Mobile Application (+PKR 800,000 Cost Impact, +3 Weeks Schedule Delay).
* **Quality Issues:** Tracking of critical defects in appointment scheduling and patient record synchronization.

---

## 🚀 System Modules & Features

### 1. 🏥 Project Initiation & Executive Dashboard
* Overview of Project Charter, Objective, Baseline Budget, and Timeline.
* Real-time warning indicators for budget overruns and unresolved critical defects.
* Editable Project Charter details with database persistence.

### 2. 🎯 Scope Management & WBS
* **Requirements Backlog:** Add, edit, prioritize, and approve/reject project requirements.
* **Change Request (CR) Management:** Log scope additions, track cost/schedule impacts, and manage approval status.
* **Hierarchical WBS:** 3-tier Work Breakdown Structure view mapping deliverables to work packages.

### 3. 📅 Schedule & Resource Management
* Task assignment across project team roles.
* Real-time **Interactive Gantt Timeline Chart** powered by Plotly.
* Task dependency mapping and duration updates.

### 4. 💰 Cost Management & Earned Value Analysis (EVM)
* Automated EVM Metrics Calculation:
  * **Planned Value (PV)**
  * **Earned Value (EV)**
  * **Actual Cost (AC)**
  * **Cost Performance Index (CPI)**
  * **Schedule Performance Index (SPI)**
* Interactive CPI Gauge and PV vs EV vs AC Bar Comparison Charts with high-contrast styling.

### 5. 🛡️ Quality QA & Risk Management
* **Defect Log:** Track bug severity, assigned engineers, and resolution status.
* **Quality Checklist:** Inspect deliverable compliance against quality metrics.
* **Risk Matrix & PDPC:** Risk prioritization matrix paired with Process Decision Program Chart (PDPC) contingency plans.

---

## 🛠️ Tech Stack

* **Language:** Python 3.8+
* **Framework:** Streamlit
* **Database:** SQLite3
* **Data Visualization:** Pandas, Plotly Express, Plotly Graph Objects

---

## ⚡ Quick Start & Setup Guide

### 1. Clone the Repository
```bash
git clone [https://github.com/GhousMaqbool/Smart-Heatlth-Cae-.git](https://github.com/GhousMaqbool/Smart-Heatlth-Cae-.git)
cd Smart-Heatlth-Cae-
