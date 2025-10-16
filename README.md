# DevOpsFetch

A CLI tool & monitoring agent to fetch server status: ports, Docker, Nginx, users, etc.

## Features

- List & inspect active ports  
- List & inspect Docker images/containers  
- List & inspect Nginx domain configs  
- List users & their last login  
- Time‑range filtering  
- Continuous monitoring & logging via systemd  

## Installation

```bash
git clone <repo> /opt/devopsfetch
cd /opt/devopsfetch
chmod +x install.sh
sudo ./install.sh

Usage
devopsfetch.py [OPTIONS]


Options:

-p, --port [PORT] : show all active ports or detail for a specific port

-d, --docker [CONTAINER] : list Docker images & containers, or details

-n, --nginx [DOMAIN] : show domains and ports or full config for a domain

-u, --users [USERNAME] : list users and last login, or user detail

-t, --time [RANGE] : filter logs by time range (e.g. 24h, 7d)

--monitor : run in continuous logging mode (used by systemd)

-h, --help : show help

Logging

Logs are written to logs/devopsfetch.log.
Log rotation is handled (max size, backup count) via Python logging.handlers.

Service

Service unit: devopsfetch.service.
It runs at system startup and continuously executes devopsfetch.py --monitor.

Examples
# List ports
sudo python3 devopsfetch.py -p

# Show port 80 details
sudo python3 devopsfetch.py -p 80

# List Docker
sudo python3 devopsfetch.py -d

# Inspect container "web"
sudo python3 devopsfetch.py -d web

# List Nginx domains
sudo python3 devopsfetch.py -n

# Show config for domain
sudo python3 devopsfetch.py -n example.com

# List users
sudo python3 devopsfetch.py -u

# Show user info
sudo python3 devopsfetch.py -u alice

# In continuous monitor mode (daemon)
sudo python3 devopsfetch.py --monitor

Development

You can expand modules, add error handling, add more filters, security (run as non‑root, privileges), etc.


---

## 3. `install.sh`

```bash
#!/usr/bin/env bash
set -e

BASE_DIR="/opt/devopsfetch"

echo "Installing dependencies..."
apt update
apt install -y python3 python3-pip net-tools nginx docker.io

echo "Copying files to ${BASE_DIR}..."
mkdir -p ${BASE_DIR}
cp -r . ${BASE_DIR}
cd ${BASE_DIR}

echo "Installing Python packages..."
pip3 install -r requirements.txt

echo "Setting permissions..."
chmod +x devopsfetch.py
chmod +x install.sh

echo "Setting up systemd service..."
cp devopsfetch.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable devopsfetch.service
systemctl restart devopsfetch.service

echo "Installation complete."


Make sure it's executable (chmod +x install.sh).