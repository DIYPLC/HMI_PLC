#!/usr/bin/python3
# -*- coding: utf-8 -*-

import time
from src.RTC import Real_time_clock
from Write_to_Error_file import write_to_error_file


class Task1(object):
    
    def __init__(self) -> None:
        self.rtc = Real_time_clock()
        self.Reset = bool(True)
        self.Stop_PLC = bool(False)
        self.User_timer_1_ms = int(0)
        self.User_timer_1_s = float(0.0)
        return
    
    def setup(self) -> None:
        write_to_error_file("[OK] START Task1.py")
        self.rtc()
        return
    
    def loop(self) -> None:
        self.rtc()
        self.Reset = False
        print("[OK] uptime millisecond", self.rtc.uptime_millisecond_32_bit)
        time.sleep(0.1) # Second
        return
    
    def __enter__(self) -> None: # with
        return
    
    def __call__(self) -> None: # ()
        return
    
    def __exit__(self) -> None:
        return
    
    def __del__(self) -> None: # del
        del self
        return

def __unit_test() -> None:
    print("[OK] unit test start.")
    DbTask1 = Task1()
    DbTask1.setup()
    for i in range(99): # while True:
        DbTask1.loop()
    print("[OK] unit test stop.")
    return

if __name__ == "__main__":
    __unit_test()


# @COPYLEFT ALL WRONGS RESERVED :)
# Author: VA
# Contacts: DIY.PLC.314@gmail.com
# Date start LIB_PLC: 2014
# License: GNU GPL-2.0-or-later
# https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# https://www.youtube.com/watch?v=n1F_MfLRlX0
# https://www.youtube.com/@DIY_PLC
# https://github.com/DIYPLC/LIB_PLC
# https://oshwlab.com/diy.plc.314/PLC_HW1_SW1
# https://3dtoday.ru/3d-models/mechanical-parts/body/korpus-na-din-reiku
# https://t.me/DIY_PLC
# https://drive.google.com/drive/folders/16GDX0i07rwDrl_oPzL-lQAqMiAz3ouJV?usp=sharing
