import serial
import time

bar_code_ser = serial.Serial('/dev/ttyACM0', 9600)

def get_bar_code_information():
    if bar_code_ser.isOpen() == False:
        bar_code_ser.open()
    bar_code_ser.flushInput()
    bar_code_ser.flushOutput()

    accept = b''
    while accept == b'':
        accept = bar_code_ser.read_all()
        print(accept)
        time.sleep(0.5)

    return accept.decode('utf-8')

if __name__ == '__main__':
    print(get_bar_code_information())