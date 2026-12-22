# Automated DevSecOps Continuous Testing & Security Pipeline

[![DevSecOps Pipeline](https://github.com/SankalpRV/devsecops-continuous-testing-pipeline/actions/workflows/devsecops-pipeline.yml/badge.svg)](https://github.com/SankalpRV/devsecops-continuous-testing-pipeline/actions)
![Python Version](https://img.shields.io/badge/python-3.10-blue.svg)
![Docker](https://img.shields.io/badge/docker-hardened-2496ED.svg)
![Trivy Scan](https://img.shields.io/badge/trivy-zero--cve-green.svg)
![Pytest](https://img.shields.io/badge/pytest-passing-success.svg)

An enterprise-grade, shift-left **DevSecOps & Continuous Testing CI/CD Pipeline** built with Python (Flask), Pytest, Flake8, Bandit SAST, Docker, and Trivy, automated via GitHub Actions.

---

## 🏗️ Pipeline Architecture

```mermaid
graph TD
    A[👨‍💻 Code Push / PR] --> B[GitHub Actions Runner]

    subgraph Job 1: Quality, SAST & Testing Gate
        B --> C[1. Flake8 Linting & PEP 8 Check]
        C -->|Pass| D[2. Bandit Static Code Security Scan SAST]
        D -->|Pass| E[3. Pytest Automated Suite with Code Coverage]
    end

    subgraph Job 2: Container Security & Supply Chain Gate
        E -->|Pass| F[4. Build Hardened Docker Image]
        F --> G[5. Trivy CVE & Vulnerability Scan]
        G -->|Zero Critical CVEs| H[🚀 Build Success / Ready for Production]
    end

    C -->|Fail| X[❌ Build Terminated]
    D -->|Fail| X
    E -->|Fail| X
    G -->|Critical CVE Detected| X
```

## 🛡️ Security & Quality Gates Enforced

* **Code Formatting & Quality (Flake8):** Enforces strict PEP 8 compliance and catches syntax errors before runtime.
* **Static Application Security Testing (Bandit):** Scans source code for security flaws (e.g. hardcoded secrets, insecure interface bindings).
* **Automated Unit & API Testing (Pytest):** Tests endpoints and edge cases with automated coverage threshold gates (>80%).
* **Container Hardening (Docker):** Runs as an unprivileged, non-root system user (`appuser`) using production WSGI Gunicorn.
* **Supply Chain & CVE Analysis (Trivy):** Scans container layers and packages, enforcing automated build termination upon discovery of critical vulnerabilities.

## 🚀 Running Locally

### 1. Run Automated Unit Tests & Coverage

```bash
pytest -v --cov=app --cov-report=term-missing
```

### 2. Run Static Security SAST Scan

```bash
bandit -r app.py -ll
```

### 3. Build & Scan Container Locally

```bash
docker build -t payment-calculator-api:local .
trivy image --severity HIGH,CRITICAL payment-calculator-api:local
```

## 📄 API Endpoints

| Method | Endpoint | Description | Sample Payload |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | Service health check | `N/A` |
| `POST` | `/api/calculate` | Calculates tax and total | `{"amount": 100, "tax_rate": 15}` |
