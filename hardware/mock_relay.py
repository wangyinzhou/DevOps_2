"""模拟继电器矩阵：重启、刷机与抓包动作。"""
import time


def reboot_device(name: str) -> str:
    time.sleep(0.1)
    return f"{name}: reboot triggered"


def tftp_flash(image: str) -> str:
    time.sleep(0.1)
    return f"flash {image} done"


def start_capture(interface: str = "eth0") -> str:
    return f"tcpdump on {interface} started"
