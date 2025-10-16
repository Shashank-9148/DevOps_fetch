import docker
from tabulate import tabulate
import io
from contextlib import redirect_stdout

def collect(log=None, return_output=False):
    client = docker.from_env()
    f = io.StringIO()
    with redirect_stdout(f):
        try:
            imgs = client.images.list()
            conts = client.containers.list(all=True)

            if log:
                log.info("Docker images: %s", [i.tags for i in imgs])
                log.info("Docker containers: %s", [c.name for c in conts])

            # Table for images
            img_rows = []
            for img in imgs:
                tags = ",".join(img.tags)
                img_rows.append([img.id[:12], tags, img.attrs.get("Size", "")])
            print("Docker Images:")
            print(tabulate(img_rows, headers=["ID", "Tags", "Size"], tablefmt="grid"))

            # Table for containers
            cont_rows = []
            for c in conts:
                cont_rows.append([c.name, c.status, c.image.tags, c.id[:12]])
            print("\nDocker Containers:")
            print(tabulate(cont_rows, headers=["Name", "Status", "Image Tags", "ID"], tablefmt="grid"))

        except Exception as e:
            print(f"Docker collect error: {e}")

    output = f.getvalue()

    if return_output:
        return output
    else:
        print(output)
        if log:
            log.info(output)


def show(container_name, time_range, log=None):
    client = docker.from_env()
    # List images and containers
    if container_name and container_name.strip() != "":
        try:
            c = client.containers.get(container_name)
        except Exception as e:
            print(f"Cannot find container {container_name}: {e}")
            return
        # Detailed info
        info = c.attrs
        # Show selected fields:
        print("Container:", container_name)
        print("Image:", info.get("Config", {}).get("Image"))
        print("State:", info.get("State", {}))
        print("NetworkSettings:", info.get("NetworkSettings", {}))
    else:
        imgs = client.images.list()
        conts = client.containers.list(all=True)
        # Table for images
        img_rows = []
        for img in imgs:
            tags = ",".join(img.tags)
            img_rows.append([img.id[:12], tags, img.attrs.get("Size", "")])
        print("Docker Images:")
        print(tabulate(img_rows, headers=["ID", "Tags", "Size"], tablefmt="grid"))
        # Table for containers
        cont_rows = []
        for c in conts:
            cont_rows.append([c.name, c.status, c.image.tags, c.id[:12]])
        print("\nDocker Containers:")
        print(tabulate(cont_rows, headers=["Name", "Status", "Image Tags", "ID"], tablefmt="grid"))
