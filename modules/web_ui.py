# modules/web_ui.py

from flask import Flask, render_template_string
from modules import ports, docker_info, nginx_info, users, logger

app = Flask(__name__)
log = logger.get_logger()

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>DevOpsFetch Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f9f9f9; }
        h1 { color: #333; }
        pre { background-color: #eee; padding: 15px; border-radius: 5px; }
        nav a { margin-right: 15px; font-weight: bold; color: #0066cc; }
    </style>
</head>
<body>
    <h1>DevOpsFetch Dashboard</h1>
    <nav>
        <a href="/">Home</a>
        <a href="/ports">Ports</a>
        <a href="/docker">Docker</a>
        <a href="/nginx">Nginx</a>
        <a href="/users">Users</a>
    </nav>
    <hr>
    <div>
        {{ content|safe }}
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(TEMPLATE, content="<p>Welcome to the DevOpsFetch Web Dashboard!</p>")

@app.route('/ports')
def show_ports():
    content = ports.collect(return_output=True, log=log)
    return render_template_string(TEMPLATE, content=f"<h2>Active Ports</h2><pre>{content}</pre>")

@app.route('/docker')
def show_docker():
    content = docker_info.collect(return_output=True, log=log)
    return render_template_string(TEMPLATE, content=f"<h2>Docker Info</h2><pre>{content}</pre>")

@app.route('/nginx')
def show_nginx():
    content = nginx_info.collect(return_output=True, log=log)
    return render_template_string(TEMPLATE, content=f"<h2>Nginx Info</h2><pre>{content}</pre>")

@app.route('/users')
def show_users():
    content = users.collect(return_output=True, log=log)
    return render_template_string(TEMPLATE, content=f"<h2>Users Info</h2><pre>{content}</pre>")

def run():
    app.run(host='0.0.0.0', port=5000 , debug=True)
