from datetime import datetime
from hardware.mock_relay import reboot_device, tftp_flash, start_capture


def run_nightly():
    print(f"[{datetime.now()}] nightly start")
    print(start_capture())
    print(reboot_device("CPE-X1000"))
    print(tftp_flash("cpe_gateway_v1.2.3.bin"))
    print("nightly done")


if __name__ == '__main__':
    run_nightly()
