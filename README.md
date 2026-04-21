# Assignment 9: Dockerization and Deployment of Application 🐳

[![Docker](https://img.shields.io/badge/docker-v29.4.0-blue.svg)](https://www.docker.com/)
[![Python](https://img.shields.io/badge/python-3.9-green.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg)](https://fastapi.tiangolo.com/)

## 📌 Project Overview
This project demonstrates the complete process of containerizing a Web Application and deploying it to a global registry. Developed as part of the **Cloud Computing Lab** coursework at **Fr. Conceicao Rodrigues College of Engineering**, this application is a real-time System Monitor that tracks host-level hardware utilization through a Dockerized environment.

### Key Objectives
* Develop a Python-based FastAPI web application.
* Create a production-ready `Dockerfile` for multi-environment consistency.
* Build and push the container image to **Docker Hub**.
* Verify image portability through registry-pull and execution.

---

## 🛠️ Technology Stack
* **Core Framework:** FastAPI 
* **System Interface:** `psutil` & `platform` 
* **Container Engine:** Docker version 29.4.0 
* **Shell Environment:** Windows PowerShell 
* **Base Image:** `python:3.9-slim` 

---

## 🚀 Application Features
* **Resource Monitoring:** Dynamically captures `cpu_usage_percent` and `ram_usage_percent` from the host system.
* **Lightweight Footprint:** Utilizes a slim Python base to minimize image size and deployment latency.
* **Health Status:** Includes an automated health-check endpoint returning the current state of the container.
* **Standardized API:** Built-in Swagger UI documentation accessible at `/docs`.

---

## 📂 Project Structure
```text
docker_assignment/
├── app.py              # FastAPI application logic
├── requirements.txt    # Python dependencies
└── Dockerfile          # Container instructions
```

---

## 🐳 Docker Workflow

### 1. Image Creation
The image was built locally using the Docker CLI:
```bash
docker build -t your-dockerhub-username/sys-monitor:v1 .
```

### 2. Registry Deployment
The image was authenticated and pushed to the public repository:
```bash
docker login
docker push your-dockerhub-username/sys-monitor:v1
```

### 3. Portability Verification
To ensure the image is registry-independent, the local image was removed and pulled back from Docker Hub:
```bash
docker rmi your-dockerhub-username/sys-monitor:v1
docker pull your-dockerhub-username/sys-monitor:v1
```

### 4. Container Execution
Run the monitor application in detached mode mapping port 8000:
```bash
docker run -d -p 8000:8000 --name monitor-app your-dockerhub-username/sys-monitor:v1
```

---

## 📊 Sample Output
When accessed at `http://localhost:8000`, the application returns the following JSON payload:
```json
{
  "status": "Container is Healthy",
  "os": "Linux",
  "cpu_usage": "1.2%",
  "ram_usage": "15.4%",
  "message": "System Monitor is running inside Docker!"
}
```

---

## 🔗 Repository
**GitHub Repo:** [https://github.com/Soham-droid-pixel/docker-sys-monitor-api](https://github.com/Soham-droid-pixel/docker-sys-monitor-api)

---

## 👤 Author Information
* **Institution:** Father Conceicao Rodrigues College of Engineering, Mumbai
* **Class:** T.E. Computer (Semester VI)
* **Batch:** B
