import serial
import time
from control_conveyer import conveyer_move,conveyer_stop
from control_machine_hand import machine_hand_horizontal_wait_grab,machine_hand_put_goods_to_left,machine_hand_grab,machine hand put goods to middle,
machine_hand_put_goods_to_right
from control_scan import get_bar_code_infromation

if __name__ == '__main__':
    while True:
        machine_hand_horizontal_wait_grab()
        conveyer_move()
        bar_code_information = get_bar_code_infromation()
        time.sleep(2.7)
        conveyer_stop()
        machine_hand_grab()

    if bar_code_information[0:3] == "021":
        machine_hand_put_goods_to_left()
    elif bar_code_information[0:3] == "311" or bar_code_information[0:3] == "010" :
        machine_hand_put_goods_to_middle()
    elif bar_code_information[0:3] == "532":
        machine_hand_put_goods_to_right()