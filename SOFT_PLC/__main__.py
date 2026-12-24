#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""
Soft PLC
Python 3.12.2
Windows 10 Pro x64
Ubuntu 20.04.6 LTS + Python 3.8.10
13-dec-2026
"""

import gc
import importlib
import socket
import time
# import os, sys, threading


def python_reset() -> None:
    try:
        importlib.reload(socket)
        gc.collect()
        time.sleep(10)  # Second
    except BaseException as error4:
        print("[ERR] __main__.py main()" + str(error4))
    return


def main() -> None:
    # --- setup section ---
    while True:
        try:
            from write_to_error_file import write_to_error_file
            from task1 import Task1
            db_task1 = Task1()
            db_task1.setup()
            write_to_error_file("[OK] START __main__.py ")
            break;
        except BaseException as error1:
            print("[ERR] error in setup section, restart delay.")
            write_to_error_file("[ERR] __main__.py setup() " + str(error1))
            del db_task1
            python_reset()
    # --- loop section ---
    while True:
        try:
            db_task1.loop()
        except BaseException as error2:
            print("[ERR] delay")
            write_to_error_file("[ERR] __main__.py loop()" + str(error2))
            del db_task1
            python_reset()
            break;
    return


if __name__ == "__main__":
    while True:
        try:
            main()
            python_reset()
        except BaseException as error3:
            print("[ERR] __main__.py main()" + str(error3))
            python_reset()
    print("[ERR] STOP __main__ " + time.strftime("%d-%b-%Y %H:%M:%S"))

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
