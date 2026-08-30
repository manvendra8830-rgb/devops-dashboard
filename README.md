# 🚀 DevOps Monitoring Dashboard

A containerized Flask application deployed on AWS EC2 with a complete monitoring and alerting stack using Docker, Prometheus, Node Exporter, and Grafana.

## 📌 Project Overview

This project demonstrates an end-to-end DevOps monitoring setup for a Flask application running inside Docker on an AWS EC2 instance.

The monitoring stack collects system metrics such as CPU, RAM, disk usage, and network-related metrics. Prometheus stores the metrics, while Grafana provides dashboards and alerting.

## 🏗️ Architecture

```text
                         AWS EC2
                            │
                     Docker Compose
                            │
          ┌─────────────────┼─────────────────┐
          │                 │                 │
          ▼                 ▼                 ▼
    Flask Application   Node Exporter    Prometheus
      Port 5000          Port 9100        Port 9090
                            │                 │
                            │                 ▼
                            │              Grafana
                            │              Port 3000
                            │                 │
                            └─────────────────┤
                                              ▼
                                       Email Alerts



🛠️ Technologies Use

* AWS EC2
* Docker
* Docker Compose
* Python
* Flask
* Prometheus
* Node Exporter
* Grafana
* Linux / Ubuntu
* Git & GitHub



✨ Features

* Flask application containerization
* Docker Compose based deployment
* EC2 server monitoring
* CPU usage monitoring
* RAM usage monitoring
* Disk usage monitoring
* Network/system metrics collection
* Prometheus metrics storage
* Grafana dashboards
* Grafana alert rules
* Email notifications
* Persistent monitoring data
* Container restart and recovery support


📊 Monitoring

* Node Exporter collects system-level metrics from the EC2 instance.

* Prometheus scrapes these metrics and stores them for querying and historical analysis.

* Grafana uses Prometheus as its data source to visualize the metrics.

* Monitored Metrics
* CPU Usage
* Memory / RAM Usage
* Disk Usage
* Filesystem metrics
* Network/System metrics


🚨 Alerting

* Grafana-managed alert rules are configured for infrastructure monitoring.

- Example alerts include:

* EC2 CPU Usage
* EC2 RAM Usage
* EC2 Disk Usage

* When a configured threshold is exceeded, Grafana changes the alert state and sends an email notification through SMTP.




🐳 Docker Setup

The application and monitoring components are managed using Docker Compose.

  --Services:

* devops-dashboard
* node-exporter
* prometheus
* grafana

* Start the complete stack:

---------------------------------------------
      docker compose up -d
----------------------------------------------

* Check containers:

----------------------------------------------
      docker compose ps
---------------------------------------------

* View logs:

-------------------------------------------
      docker compose logs
-------------------------------------------

* Stop the stack:

-------------------------------------------
     docker compose down
------------------------------------------



⚙️ Configuration

* Sensitive configuration such as SMTP credentials is stored outside the Git repository using an environment file.

Example:

/home/ubuntu/grafana.env

The environment file is intentionally excluded from Git using .gitignore.

Never commit passwords, API keys, tokens, or other secrets to GitHub.



📁 Project Structure:

devops-dashboard/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
│
├── monitoring/
│   └── prometheus/
│       └── prometheus.yml
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    └── dashboard.html


🔄 Recovery & Persistence

The monitoring stack uses persistent Docker volumes for monitoring data.

This allows Prometheus and Grafana data to survive container restarts.

The complete stack was also tested by restarting the Docker Compose services and verifying that all containers returned to the running state.



🔐 Security

SMTP credentials are stored outside the Git repository.
Environment files are ignored by Git.
Secrets are not included in the source code.
Docker containers are managed through Docker Compose.


🚀 Deployment

The project is deployed on an Ubuntu-based AWS EC2 instance.

Application:

http://<EC2-PUBLIC-IP>:5000

Prometheus:

http://<EC2-PUBLIC-IP>:9090

Grafana:

http://<EC2-PUBLIC-IP>:3000


🎯 What This Project Demonstrates

This project demonstrates practical knowledge of:

* Cloud infrastructure
* Linux administration
* Docker containerization
* Docker Compose
* Monitoring and observability
* Prometheus
* Grafana
* Infrastructure alerting
* SMTP email notifications
* Git/GitHub workflow
* Persistent container data
* Basic DevOps practices


👨‍💻 Author

Manvendra Singh

GitHub: manvendra8830-rgb
