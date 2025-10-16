import pwd
import subprocess
from tabulate import tabulate
import io
from contextlib import redirect_stdout

def collect(log=None, return_output=False):
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            out = subprocess.check_output(["last", "-n", "10"], text=True)
            print("Recent logins:\n", out)
            if log:
                log.info("Recent logins:\n%s", out)
        except Exception as e:
            print(f"User collect error: {e}")
            if log:
                log.error("User collect error: %s", e)

    output = f.getvalue()
    if return_output:
        return output
    else:
        print(output)

def show(username, time_range, log=None):
    if username and username.strip() != "":
        # show last login of that user
        try:
            out = subprocess.check_output(["last", username], text=True)
            print(out)
        except Exception as e:
            print(f"Error retrieving login info for {username}: {e}")
    else:
        # show last entries for all users
        try:
            out = subprocess.check_output(["last", "-n", "20"], text=True)
            lines = out.strip().splitlines()
            data = []
            for ln in lines:
                parts = ln.split()
                if len(parts) >= 7:
                    user = parts[0]
                    tty = parts[1]
                    host = parts[2]
                    timeinfo = " ".join(parts[3:7])
                    data.append([user, tty, host, timeinfo])
            print(tabulate(data, headers=["User", "TTY", "Host", "Time"], tablefmt="grid"))
        except Exception as e:
            print("Error listing logins:", e)
