#!/usr/bin/env python3

import argparse
import os
import sys
from modules import ports, docker_info, nginx_info, users, logger

def parse_args():
    parser = argparse.ArgumentParser(
        description="DevOpsFetch — server info & monitoring"
    )
    parser.add_argument("-p", "--port", nargs="?", const="", help="List active ports or detail for one")
    parser.add_argument("-d", "--docker", nargs="?", const="", help="List Docker images/containers or detail")
    parser.add_argument("-n", "--nginx", nargs="?", const="", help="List Nginx domains or detail")
    parser.add_argument("-u", "--users", nargs="?", const="", help="List users or user detail")
    parser.add_argument("-t", "--time", help="Time range filter (e.g. 24h, 7d)")
    parser.add_argument("--monitor", action="store_true", help="Run in continuous monitoring mode")
    parser.add_argument("--web", action="store_true", help="Run the web UI")

    return parser.parse_args()

def do_monitor():
    """Continuous monitoring loop"""
    log = logger.get_logger()
    log.info("Starting devopsfetch monitoring")
    # basic loop
    import time
    while True:
        try:
            # run all info collection once
            ports.collect(log=log)
            docker_info.collect(log=log)
            nginx_info.collect(log=log)
            users.collect(log=log)
        except Exception as e:
            log.exception("Error in monitoring loop: %s", e)
        time.sleep(60)  # interval, e.g. every 60 seconds

def main():
    args = parse_args()

    # If in monitor mode, run continuous
    if args.monitor:
        do_monitor()
        return

    # If web UI mode is enabled
    if args.web:
        from modules import web_ui
        web_ui.run()
        return

    # Normal mode: run based on flags (no concurrency)
    log = logger.get_logger()

    if args.port is not None:
        ports.show(args.port, args.time, log=log)
    elif args.docker is not None:
        docker_info.show(args.docker, args.time, log=log)
    elif args.nginx is not None:
        nginx_info.show(args.nginx, args.time, log=log)
    elif args.users is not None:
        users.show(args.users, args.time, log=log)
    else:
        print("No option provided. Use -h for help.")
        sys.exit(1)


if __name__ == "__main__":
    main()
