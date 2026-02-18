# 🛡️ Auto-SOC: Autonomous Security Operations Center

> **An AI Agent Swarm that detects, analyzes, and blocks cyber attacks in real-time.**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-orange)
![Gemini](https://img.shields.io/badge/Google%20Gemini-LLM-blueviolet)
![VirusTotal](https://img.shields.io/badge/VirusTotal-Intelligence-green)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)

## 📖 Overview

**Auto-SOC** is an autonomous multi-agent system designed to mimic a Tier-1 Security Operations Center (SOC) team. instead of a single AI trying to do everything, it orchestrates a swarm of specialized agents—a Dispatcher, a Hunter, and an Enforcer—to handle security incidents from detection to remediation without human intervention.

It processes raw server logs, identifies malicious patterns (SQL Injection, XSS, Brute Force), validates the threat using external intelligence (VirusTotal), and generates actionable defense commands (Firewall rules).

## 🧩 The Agent Swarm Architecture

The system is built on **LangGraph**, treating security workflows as a state machine where agents pass data to one another.

### 1. 🕵️ The Dispatcher (The Watchman)
* **Role:** Monitors raw logs in real-time.
* **Tech:** Google Gemini 2.0 Flash.
* **Function:** Uses regex and LLM reasoning to filter noise from actual threats. Extracts IP addresses and classifies attack types (e.g., "SQL Injection detected in login param").

### 2. 🦅 The Hunter (The Detective)
* **Role:** Investigates the attacker.
* **Tech:** VirusTotal API + Gemini.
* **Function:** Takes the flagged IP from the Dispatcher and queries global threat intelligence databases. It determines if the IP is a known proxy, Tor Exit Node, or botnet member.

### 3. 👮 The Enforcer (The Cop)
* **Role:** Response and Mitigation.
* **Tech:** Gemini (SysAdmin Persona).
* **Function:** Based on the Hunter's verdict, it generates the precise command to neutralize the threat (e.g., `iptables` rules, AWS WAF block commands).

---

## 🚀 Features

* **Autonomous Workflow:** Agents make decisions on routing (Safe logs end early; Threats trigger the full chain).
* **Real-Time Threat Intel:** Integrates live data from VirusTotal—no stale static rules.
* **Explainable AI:** Every decision comes with a generated "Threat Intelligence Memo" explaining *why* an IP was blocked.
* **Chat Interface:** Powered by **Chainlit** for an interactive, chat-like investigation experience.
* **Dockerized:** Ready to deploy on any cloud platform (Hugging Face Spaces, AWS, Railway).

---

## 🛠️ Installation & Setup

### Prerequisites
* Python 3.10+
* A Google Cloud API Key (Gemini)
* A VirusTotal API Key

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/auto-soc-swarm.git](https://github.com/priy0767/auto-soc-swarm.git)
cd auto-soc-swarm
