import serial
import time
conveyer_ser = serial.Serial('/dev/ttyUSB0', 115200)

def conveyer_move():
    if conveyer_ser.isOpen == False:
        conveyer_ser.open()
    conveyer_ser.flushInput()

    conveyer_ser.write(bytes.fromhex('01 06 00 00 03 02 BC 79 1B'))

def conveyer_100_move():
    if conveyer_ser.isOpen == False:
        conveyer_ser.open()
    conveyer_ser.flushInput()

    conveyer_ser.write(bytes.fromhex('01 06 00 03 00 64 78 21'))

def conveyer_50_move():
    if conveyer_ser.isOpen == False:
        conveyer_ser.open()
    conveyer_ser.flushInput()

    conveyer_ser.write(bytes.fromhex('01 06 00 03 00 32 F8 1F'))

def conveyer_22_move():
    if conveyer_ser.isOpen == False:
        conveyer_ser.open()
    conveyer_ser.flushInput()

    conveyer_ser.write(bytes.fromhex('01 06 00 03 00 16 F8 04'))

def conveyer_stop():
    if conveyer_ser.isOpen == False:
        conveyer_ser.open()
    conveyer_ser.flushInput()

    conveyer_ser.write(bytes.fromhex('01 06 00 03 00 0F 39 CE'))

if __name__ == '__main__':
    conveyer_move()
    time.sleep(3)
    conveyer_stop()