# 🛡️ Hybrid SOC & Automated Threat Detection System

![Project Status](https://img.shields.io/badge/Status-Completed-success)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![Testing](https://img.shields.io/badge/Testing-Pytest%20%7C%20Selenium-success)
![Machine Learning](https://img.shields.io/badge/AI-Random_Forest-orange)

## 📌 Project Overview
A comprehensive Hybrid Security Operations Center (SOC) dashboard that integrates Machine Learning (AI) and Rule-based approaches to detect DoS/DDoS attacks (MITRE T1498) in real-time. Designed with an Enterprise-grade mindset, this project incorporates full Software Development Life Cycle (SDLC) practices, emphasizing Automation Testing and strict Input Validation.

## 🎯 Key Features
* **AI-Powered Detection:** Processes massive network logs (CIC-IDS-2017 dataset) utilizing Downsampling techniques and Classifiers (Random Forest, Decision Tree, KNN).
* **Live Clustering Visualization:** Dark-themed Plotly scatter plots isolating clean traffic from malicious payloads based on Packets/Second (PPS) and Packet Size.
* **Digital Forensics Automation:** Automated data cleansing, feature extraction, and MD5 Hash generation for evidence integrity.
* **Robust Exception Handling:** Prevents 100% of system crashes against zero-byte files, oversized payloads (>200MB), and invalid MIME types.

## 📂 Repository Structure
```text
Cyber-SOC-Project/
├── data/
│   ├── demo_test.csv        # Downsampled traffic for testing
├── models/
│   ├── rf_model.pkl         # Trained Random Forest Model
│   └── dt_model.pkl         # Trained Decision Tree Model
├── tests/
│   ├── test_logic.py        # Pytest scripts (White-box AI testing)
│   └── test_ui.py           # Selenium bots (E2E UI testing)
├── app.py                   # Streamlit Dashboard & Core Logic
├── requirements.txt         # Project Dependencies
└── README.md                # Project Documentation

🧪 Security Testing Strategy (QA Focus)
This project implements a multi-layered testing strategy to guarantee system reliability and data security:

Negative Testing (Boundary & Format): Implemented input constraints to reject empty files, validate required data fields (PPS, SYN, Duration, Packet_Size), and enforce size limits.

Integration Testing (PyTest): Automated white-box validation to ensure the AI logic correctly classifies anomalous high-PPS traffic without false negatives.

E2E Automation Testing (Selenium): Headed/Headless browser bot simulating user workflows (uploading files, verifying UI states, and interacting with analytical triggers).

🚀 Installation & Usage
1. Environment Setup:

Bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
2. Launch SOC Dashboard:

Bash
python -m streamlit run app.py
3. Run Automated Test Suites:

Bash
# Run Core AI Logic Test
pytest test_logic.py -v

# Run UI E2E Automation Bot
python test_ui.py
Developed & Tested by: Trường Minh
GitHub: @truongminh-tester