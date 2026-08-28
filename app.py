from flask import Flask, render_template, jsonify
from datetime import datetime
import random

app = Flask(__name__)

services = [
    {
        "name": "Frontend",
        "type": "Web Application",
        "status": "Running",
        "port": "80",
        "icon": "🌐"
    },
    {
        "name": "Backend API",
        "type": "Flask Application",
        "status": "Running",
        "port": "5000",
        "icon": "⚙️"
    },
    {
        "name": "MySQL Database",
        "type": "Database",
        "status": "Running",
        "port": "3306",
        "icon": "🗄️"
    },
    {
        "name": "Prometheus",
        "type": "Monitoring",
        "status": "Running",
        "port": "9090",
        "icon": "📊"
    },
    {
        "name": "Grafana",
        "type": "Visualization",
        "status": "Running",
        "port": "3000",
        "icon": "📈"
    }
]

deployments = [
    {
        "id": "#DEP-1024",
        "application": "Backend API",
        "branch": "main",
        "status": "Success",
        "time": "2 minutes ago"
    },
    {
        "id": "#DEP-1023",
        "application": "Frontend",
        "branch": "main",
        "status": "Success",
        "time": "18 minutes ago"
    },
    {
        "id": "#DEP-1022",
        "application": "Backend API",
        "branch": "development",
        "status": "Failed",
        "time": "1 hour ago"
    },
    {
        "id": "#DEP-1021",
        "application": "Database",
        "branch": "main",
        "status": "Success",
        "time": "3 hours ago"
    }
]

activities = [
    "Backend API deployment completed successfully",
    "Prometheus health check completed",
    "MySQL database connection verified",
    "Docker container restarted",
    "Grafana monitoring dashboard updated",
    "New deployment pipeline triggered"
]


@app.route("/")
def dashboard():
    return render_template(
        "dashboard.html",
        services=services,
        deployments=deployments
    )


@app.route("/services")
def service_page():
    return render_template("services.html", services=services)


@app.route("/deployments")
def deployment_page():
    return render_template(
        "deployments.html",
        deployments=deployments
    )


@app.route("/monitoring")
def monitoring():
    return render_template("monitoring.html")


@app.route("/activity")
def activity():
    return render_template(
        "activity.html",
        activities=activities
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Command Center",
        "timestamp": datetime.now().isoformat()
    })


@app.route("/api/metrics")
def metrics():

    return jsonify({
        "cpu": random.randint(20, 75),
        "memory": random.randint(30, 80),
        "disk": random.randint(20, 65),
        "requests": random.randint(1000, 5000),
        "uptime": "99.98%"
    })


@app.route("/api/status")
def status():

    return jsonify({
        "application": "Operational",
        "database": "Connected",
        "monitoring": "Active",
        "docker": "Running",
        "deployment": "Healthy"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )