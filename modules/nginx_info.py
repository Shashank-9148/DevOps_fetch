import os
from tabulate import tabulate
import io
from contextlib import redirect_stdout

NGINX_SITES_AVAILABLE = "/etc/nginx/sites-available"
NGINX_SITES_ENABLED = "/etc/nginx/sites-enabled"

def collect(log=None, return_output=False):
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            doms = list_domains()
            print("Nginx domains:", doms)
            if log:
                log.info("Nginx domains: %s", doms)
        except Exception as e:
            print(f"Error in nginx collect: {e}")
            if log:
                log.error("Error in nginx collect: %s", e)

    output = f.getvalue()
    if return_output:
        return output
    else:
        print(output)

def list_domains():
    doms = []
    for fname in os.listdir(NGINX_SITES_ENABLED):
        path = os.path.join(NGINX_SITES_ENABLED, fname)
        doms.append(fname)
    return doms

def show(domain, time_range, log=None):
    doms = list_domains()
    if domain and domain.strip() != "":
        if domain not in doms:
            print(f"Domain {domain} not found in enabled sites")
            return
        path = os.path.join(NGINX_SITES_AVAILABLE, domain)
        try:
            with open(path) as f:
                conf = f.read()
            print(f"--- Nginx conf for {domain} ---")
            print(conf)
        except Exception as e:
            print(f"Error reading config file: {e}")
    else:
        rows = []
        for dom in doms:
            path = os.path.join(NGINX_SITES_AVAILABLE, dom)
            port = ""
            try:
                with open(path) as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith("listen"):
                            port = line
                            break
            except:
                port = "N/A"
            rows.append([dom, port])
        print(tabulate(rows, headers=["Domain", "Listen"], tablefmt="grid"))
