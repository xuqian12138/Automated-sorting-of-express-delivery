import serial
import time

machine_hand_ser = serial.Serial('/dev/ttyUSB0', 115200)
machine_hand_ser.setRTS(False)
machine_hand_ser.setDTR(False)

# 每次执行命令的休眠间隔
machine_hand_wait_time = 5


def machine_hand_horizontal_wait_grab():
    if machine_hand_ser.isOpen() == False:
        machine_hand_ser.open()
    machine_hand_ser.flushInput()

    # 移动到原位 ser.write里面填的是机械臂的方向，x是x轴，y是y轴，z是z轴，t是夹爪状态：握紧为1，半关闭为0，r是关节的姿态，g是爪子的开团
    machine_hand_ser.write(("T: 1041, x: 349, y: 0, z: 217, t: 0.0, r: -3.14, g: 0.0, spd: 0.05").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 移动到抓取位
    machine_hand_ser.write(("T: 1041, x: 349, y: 0, z: -5, t: 0.45, r: 0.0, g: 0.0, spd: 0.05").encode() + b'\n')
    # machine_hand_ser.write(("T:1041, x:192,y:49,z:-62,t:1.37,r:-2.91,g:0.0,spd:0.5").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


def machine_hand_grab():
    # 抓住
    machine_hand_ser.write(
        ("T:106,cmd:2.5,spd:0,acc:0").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


def machine_hand_ungrab():
    # 松开
    machine_hand_ser.write(
        ("T:106,cmd:1.57,spd:0,acc:0").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


def machine_hand_put_goods_to_left():
    # 移动到原始位
    machine_hand_ser.write(
        ("T: 1041, x: 349, y: 0, z: 217, t: 0.0, r: 0.0, g: 3.14,spd: 0.05").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 左框高位
    machine_hand_ser.write(
        ("T:122,b:-153,s:-34,e:117,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 左框低位
    machine_hand_ser.write(
        ("T:122,b:-153,s:-33,e:117,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 松手
    machine_hand_ser.write(
        ("T:122,b:-153,s:-33,e:117,t:0,r:0,h:100,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 左框高位
    machine_hand_ser.write(
        ("T:122,b:-153,s:-34,e:117,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


def machine_hand_put_goods_to_middle():
    # 移动到原始位
    machine_hand_ser.write(
        ("T: 1041, x: 349, y: 0, z: 217, t: 0.0, r: 0.0, g: 3.14,spd: 0.05").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 中框高位
    machine_hand_ser.write(
        ("T:122,b:-143,s:-35,e:117,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 中框低位
    machine_hand_ser.write(
        ("T:122,b:-143,s:-25,e:117,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 松手
    machine_hand_ser.write(
        ("T:122,b:-143,s:-25,e:117,t:0,r:0,h:100,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 中框高位
    machine_hand_ser.write(
        ("T:122,b:-143,s:-35,e:117,t:0,r:0,h:100,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


def machine_hand_put_goods_to_right():
    # 移动到原始位
    machine_hand_ser.write(
        ("T: 1041, x: 349, y: 0, z: 217, t: 0.0, r: -3.14, g: 3.14,spd: 0.05").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 右框高位
    machine_hand_ser.write(
        ("T:122,b:-66,s:0,e:83,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 右框低位
    machine_hand_ser.write(
        ("T:122,b:-66,s:46,e:83,t:0,r:0,h:180,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 松手
    machine_hand_ser.write(
        ("T:122,b:-66,s:46,e:83,t:0,r:0,h:100,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)
    # 右框高位
    machine_hand_ser.write(
        ("T:122,b:-66,s:0,e:83,t:0,r:0,h:100,spd:30,acc:200").encode() + b'\n')
    time.sleep(machine_hand_wait_time)


if __name__ == '__main__':
    machine_hand_horizontal_wait_grab()

    machine_hand_grab()
    machine_hand_put_goods_to_left()
    machine_hand_horizontal_wait_grab()

    machine_hand_grab()
    machine_hand_put_goods_to_middle()
    machine_hand_horizontal_wait_grab()

    machine_hand_grab()
    machine_hand_put_goods_to_right()
    machine_hand_horizontal_wait_grab()