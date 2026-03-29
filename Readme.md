# 🚀 Hybrid Cloud Auto-Scaling System (Cloud Bursting)

## 📌 Project Overview

This project demonstrates a real-world implementation of **Cloud Bursting**, where an on-premise application dynamically scales into the cloud during high demand.

A local application runs inside an Ubuntu Virtual Machine. When CPU usage exceeds a defined threshold, a custom-built **Python orchestrator** automatically provisions additional infrastructure on **Google Cloud Platform (GCP)** to handle overflow traffic.

---

## 🏗️ Architecture

### 📊 System Architecture Diagram

<p align="center">
  <img src="./docs/architecture.png" width="900"/>
</p>

### 🔍 How It Works

1. **Local Environment (VMware Workstation)**

   * Flask web application generates CPU load
   * Node Exporter collects system metrics (Port 9100)
   * Prometheus stores and exposes metrics (Port 9090)

2. **Orchestrator (Python)**

   * Polls Prometheus every 5 seconds
   * Evaluates CPU usage threshold (> 75%)
   * Executes `gcloud` commands to trigger scaling

3. **Cloud Environment (Google Cloud Platform)**

   * Managed Instance Group handles auto-scaling
   * Instance Template defines VM configuration
   * New VM instances are provisioned automatically

---

## ⚙️ Tech Stack

* **Backend:** Python (Flask)
* **Monitoring:** Prometheus + Node Exporter
* **Cloud:** Google Cloud Compute Engine
* **Automation:** Python (`requests`, `subprocess`, `gcloud CLI`)
* **Virtualization:** VMware Workstation

---

## 🚀 Prerequisites

* Ubuntu Linux (VM or native)
* Python 3.x
* Google Cloud Platform account
* Google Cloud CLI (`gcloud`) installed
* Service Account with **Compute Instance Admin (v1)** role

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/Chiragkr28/hybrid-cloud-autoscaling.git
cd hybrid-cloud-autoscaling
```

---

### 2️⃣ Local Application Setup

```bash
sudo apt update
sudo apt install python3-pip -y
pip3 install -r requirements.txt
python3 app/app.py
```

🔗 App will run at: http://localhost

---

### 3️⃣ Monitoring Setup

#### Run Node Exporter

* Download Node Exporter
* Start it (default port: `9100`)

#### Run Prometheus

* Download Prometheus
* Replace default `prometheus.yml` with:

  ```
  monitoring/prometheus.yml
  ```
* Start Prometheus (default port: `9090`)

---

### 4️⃣ Google Cloud Setup

* Create firewall rule allowing `tcp:80`
* Create an **Instance Template**

  * Paste contents of:

    ```
    cloud/startup_script.sh
    ```
* Create a **Managed Instance Group**

  * Initial size: `0`
* Download Service Account key:

  ```
  key.json
  ```
* Place it in project root

---

## 💻 Usage

### 🔐 Authenticate GCP

```bash
gcloud auth activate-service-account --key-file=key.json
gcloud config set project YOUR_PROJECT_ID
```

---

### ▶️ Start Orchestrator

```bash
python3 orchestrator.py
```

---

### ⚡ Trigger Auto-Scaling

1. Open: http://localhost
2. Click **"Simulate Flash Sale"**
3. CPU usage will spike

---

## 📊 Expected Workflow

* Prometheus detects CPU usage > 75%
* Python orchestrator triggers scaling
* GCP provisions new VM instances
* Traffic is distributed across instances

---

## 📁 Project Structure

```bash
.
├── app/                  # Flask application
├── monitoring/           # Prometheus config
├── cloud/                # Startup scripts
├── docs/
│   └── architecture.png  # Architecture diagram
├── orchestrator.py       # Scaling logic
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚠️ Security Notice

🚨 **Never upload `key.json` to GitHub**

This file provides full programmatic access to your cloud resources.

✔️ Already excluded via `.gitignore`

---

## 🌟 Key Highlights

* Real-world **hybrid cloud architecture**
* Fully automated **infrastructure scaling**
* Practical use of **observability tools (Prometheus)**
* Demonstrates **DevOps + Cloud + Backend integration**

---
