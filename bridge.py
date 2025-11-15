# bridge.py
import logging

from pylgbst import get_connection_auto
from pylgbst.hub import MoveHub

# adjust serial port for your micro:bit (e.g. /dev/ttyACM0)
SERIAL_PORT = '/dev/ttyACM0'
BAUD = 115200

log = logging.getLogger("demo")


def main():
    print("Waiting for micro:bit serial commands...")
    connection = get_connection_auto(hub_name="Move Hub")
    hub = MoveHub(connection=connection)
    try:
        demo_motors_timed(hub)
        hub.connect()  # will scan & connect via BLE
        print("Connected to Move Hub")
    except Exception as e:
        print("Cannot connect to Move Hub:", e)
        return
    # ser = serial.Serial(SERIAL_PORT, BAUD, timeout=1)
    # while True:
    #     line = ser.readline().decode('utf-8').strip()
    #     if not line:
    #         time.sleep(0.05)
    #         continue
    #     print("Got:", line)
    #     if line == "start":
    #         # run built-in motors A+B (these methods depend on library version)
    #         hub.motor_A.timed(1000, 50)  # run motor A for 1s at power 50
    #         hub.motor_B.timed(1000, 50)  # run motor B for 1s at power 50
    #     elif line == "stop":
    #         hub.motor_A.stop()
    #         hub.motor_B.stop()


def demo_motors_timed(movehub):
    log.info("Motors movement demo: timed")
    # for level in range(0, 101, 10):
    #     level /= 100.0
    #     log.info("Speed level: %s%%", level * 100)
    #     movehub.motor_A.timed(0.2, level)
    #     movehub.motor_B.timed(0.2, -level)
    # movehub.motor_AB.timed(1.5, -0.2, 0.2)
    # movehub.motor_AB.timed(0.5, 1)
    # movehub.motor_AB.timed(0.5, -1)
    movehub.motor_AB.timed(2.5, 1)
    movehub.motor_AB.timed(1.5, 0.5)
    movehub.motor_AB.timed(1.5, -1)


if __name__ == "__main__":
    main()
