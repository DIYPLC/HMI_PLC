#!/usr/bin/python3
# -*- coding: utf-8 -*-

import time
import os


def write_to_error_file(text: str = "text") -> None:
    # Записываем ошибки в файл; если файл слишком большой — стираем его и пишем в чистый файл.
    file_name = "Error.txt"
    max_file_size_bytes = 4096
    text = str(str(text) + ' ' + time.strftime("%d-%b-%Y %H:%M:%S"))
    try:  # Получить размер файла в байтах.
        file_size_bytes = os.path.getsize(file_name)
    except OSError:  # если нет такого файла, то размер его равен 0.
        file_size_bytes = 0
    # 'a' — дополнить текст в файл (или создать, если его нет);
    # 'w' — перезаписать файл, если он превысил лимит размера.
    if file_size_bytes < max_file_size_bytes:
        mode = 'a'  # Дописать текст в файл если нет создать.
    else:
        mode = 'w'  # Записать в пустой файл.
    with open(file_name, mode, encoding='utf-8') as f:
        print(text)
        f.write(text + '\n')


def _unit_test_():
    write_to_error_file("Unit test for error file")
    return

if __name__ == "__main__":
    _unit_test_()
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
