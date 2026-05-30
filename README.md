# SecureScan - AI Powered Docker Vulnerability Scanner

## Overview

SecureScan is an AI-powered DevSecOps vulnerability scanning platform that analyzes Docker container images for security vulnerabilities using Trivy.

The platform provides:

* Real-time Docker image scanning
* Vulnerability severity analysis
* Security scoring
* AI-generated security summaries
* Risk recommendations
* Interactive cybersecurity dashboard

This project helps developers identify insecure Docker images before deployment.

---

## Features

* Docker image vulnerability scanning
* Critical, High, Medium, Low vulnerability detection
* AI-based security analysis
* Security risk scoring system
* Vulnerability visualization dashboard
* Flask-based web application
* Real-time scan results
* DevSecOps automation workflow

---

## Technologies Used

* Python
* Flask
* Docker
* Trivy
* HTML
* CSS
* Git & GitHub

---

## Project Workflow

1. User enters Docker image name
2. Flask backend receives image
3. Trivy scans Docker image
4. Python parses JSON vulnerability data
5. Vulnerabilities categorized by severity
6. AI summary and security score generated
7. Results displayed on web dashboard

---

## Example Scan

Image:

```bash
python:3.9
```

Output:

* Critical Vulnerabilities
* High Vulnerabilities
* Medium Vulnerabilities
* Low Vulnerabilities
* Security Score
* AI Risk Summary

---

## How to Run the Project

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/secure-scan.git
```

### Move into Project Folder

```bash
cd secure-scan
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Flask App

```bash
python app.py
```
## Project Screenshots

### Home Page

![Home](screenshot/home.png)

### Scan Results

![Scan Results](screenshot/scan-summary.png)

### AI Security Summary

![AI Summary](screenshot/ai-summary.png)

### Open Browser

```bash
http://127.0.0.1:5000
```

---

## Future Enhancements

* Scan history dashboard
* PDF vulnerability reports
* Kubernetes security scanning
* Jenkins CI/CD integration
* CVE detailed analysis
* Authentication system
* Cloud deployment

---

## Author
Gaurav Singh Bisht 

Cybersecurity & DevSecOps Enthusiast
