import subprocess
from tabulate import tabulate
import re
import io
from contextlib import redirect_stdout

def collect(log=None, return_output=False):
    """
    Collect current ports info using 'ss -tunlp'.
    Logs output if log provided.
    Returns output string if return_output=True, else prints it.
    """
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            output = subprocess.check_output(["ss", "-tunlp"], text=True)
            print("Ports snapshot:")
            print(output)
            if log:
                log.info("Ports snapshot:\n%s", output)
        except Exception as e:
            print(f"Error collecting ports: {e}")
            if log:
                log.error("Error collecting ports: %s", e)

    collected_output = f.getvalue()
    if return_output:
        return collected_output
    else:
        print(collected_output)


def show(port, time_range, log=None):
    """
    Show ports info.
    If port is empty or None, list all.
    If port is specified, show details for that port only.
    """
    try:
        out = subprocess.check_output(["ss", "-tunlp"], text=True)
    except Exception as e:
        print("Error executing ss:", e)
        return

    lines = out.strip().splitlines()
    data = []
    headers = ["Proto", "Recv-Q", "Send-Q", "Local Address:Port", "Peer Address:Port", "State", "PID/Program"]

    for ln in lines[1:]:
        parts = re.split(r"\s+", ln)
        if len(parts) < 6:
            continue
        proto, r, s, local, peer, state = parts[0:6]
        pidprog = parts[6] if len(parts) >= 7 else ""
        data.append([proto, r, s, local, peer, state, pidprog])

    if port and port.strip() != "":
        filtered = [row for row in data if row[3].endswith(":"+str(port))]
        if not filtered:
            print(f"No active service on port {port}")
        else:
            print(tabulate(filtered, headers, tablefmt="grid"))
    
