#!/usr/bin/python3
# -*- coding: utf-8 -*-

import time
import os


def write_to_error_file(text: str = "text") -> None:
    file_name = "Error.txt"
    max_file_size_bytes = 4096
    text = str(str(text) + ' ' + time.strftime("%d-%b-%Y %H:%M:%S"))
    try:  # Get the file size in bytes.
        file_size_bytes = os.path.getsize(file_name)
    except BaseException:
        file_size_bytes = 0
    if file_size_bytes < max_file_size_bytes:
        mode = 'a'  # Append text to the file; create it if it does not exist.
    else:
        mode = 'w'  # Write to an empty file.
    with open(file_name, mode, encoding='utf-8') as f:
        print(text)
        f.write(text + '\n')


def __unit_test():
    write_to_error_file("Unit test for error file")
    return


if __name__ == "__main__":
    __unit_test()
    input("press any key for exit...")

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
