#!/usr/bin/python3
# -*- coding: utf-8 -*-

import time
import sys


class RealTimeClock(object):
    """ Real time services for soft PLC. """

    def __init__(self) -> None:
        sys.set_int_max_str_digits(0)  # Off max limit for int numbers.
        #
        self.__time_current_nanosecond = int(time.monotonic_ns())
        self.__time_previous_nanosecond = int(self.__time_current_nanosecond)
        self.time_scan_nanosecond = int(0)  # Soft PLC time previous scan nanosecond.
        self.Ts_ns = int(0)  # Soft PLC time previous scan nanosecond.
        #
        self.__time_summing_nanosecond = int(0)  # Soft PLC time previous scan.
        self.__time_current_millisecond = int(0)  # Arduino millis()
        self.__time_previous_millisecond = int(0)
        self.time_scan_millisecond = int(0)  # Soft PLC time previous scan millisecond.
        self.Ts_ms = int(0)  # Soft PLC time previous scan millisecond.
        #
        self.time_scan_maximum_millisecond = int(0)
        #
        self.time_scan_second = float(0.0)  # Soft PLC time previous scan second.
        self.Ts = float(0.0)  # Soft PLC time previous scan second.
        #
        rtc_struct = time.localtime()
        self.Year = int(rtc_struct.tm_year)  # 20xx.
        self.Month = int(rtc_struct.tm_mon)  # 1...12.
        self.Day = int(rtc_struct.tm_mday)  # 1...31.
        self.Hour = int(rtc_struct.tm_hour)  # 0...23.
        self.Minutes = int(rtc_struct.tm_min)  # 0...59.
        self.Seconds = int(rtc_struct.tm_sec)  # 0...61?. TODO
        self.Weekday = int(rtc_struct.tm_wday)  # 0...6 пн...вс.
        self.Yearday = int(rtc_struct.tm_yday)  # 1...366.
        #
        self.rtc_label = str(time.strftime("%d-%b-%Y %H:%M:%S"))
        self.plc_start_time = str(self.rtc_label)
        #
        self.uptime_millisecond_32_bit = int(0)  # for network heartbeats
        #
        self.blink_period_1000ms = bool(False)
        self.blink_period_500ms = bool(False)
        self.__timer_blink_period_1000ms = int(0)
        self.__timer_blink_period_500ms = int(0)
        return

    def __calc_scan_time_nanosecond(self) -> None:
        """
        Call python time.monotonic_ns().
        Calc previous scan time nanosecond for soft PLC.
        """
        self.__time_current_nanosecond = time.monotonic_ns()
        self.time_scan_nanosecond = self.__time_current_nanosecond - self.__time_previous_nanosecond
        self.__time_previous_nanosecond = self.__time_current_nanosecond
        self.Ts_ns = self.time_scan_nanosecond
        # TODO calc overflow error time ?
        return

    def __calc_arduino_millis(self) -> None:
        """ Calc Arduino millis() for python. """
        self.__time_summing_nanosecond = self.__time_summing_nanosecond + self.time_scan_nanosecond
        if (self.__time_summing_nanosecond // 1000000) > 0:
            self.__time_current_millisecond = self.__time_current_millisecond + (
                    self.__time_summing_nanosecond // 1000000)
            self.__time_summing_nanosecond = self.__time_summing_nanosecond - (
                    (self.__time_summing_nanosecond // 1000000) * 1000000)
        return

    def __calc_scan_time_millisecond(self) -> None:
        """ Calc previous scan time millisecond for soft PLC. """
        self.time_scan_millisecond = self.__time_current_millisecond - self.__time_previous_millisecond
        self.__time_previous_millisecond = self.__time_current_millisecond
        self.Ts_ms = self.time_scan_millisecond
        return

    def __calc_scan_time_millisecond_maximum(self) -> None:
        """ Calc maximum scan time millisecond for soft PLC. """
        if self.time_scan_maximum_millisecond <= self.time_scan_millisecond:
            self.time_scan_maximum_millisecond = self.time_scan_millisecond
        return

    def __calc_scan_time_second(self) -> None:
        """ Calc previous scan time second for soft PLC. """
        self.time_scan_second = float(self.time_scan_millisecond) * 0.001
        self.Ts = self.time_scan_second
        return

    def __read_rtc(self) -> None:
        """ Read real time clock and time stamp. """
        rtc_struct = time.localtime()
        self.Year = int(rtc_struct.tm_year)
        self.Month = int(rtc_struct.tm_mon)
        self.Day = int(rtc_struct.tm_mday)
        self.Hour = int(rtc_struct.tm_hour)
        self.Minutes = int(rtc_struct.tm_min)
        self.Seconds = int(rtc_struct.tm_sec)
        self.Weekday = int(rtc_struct.tm_wday)
        self.Yearday = int(rtc_struct.tm_yday)
        return

    def __read_time_stamp(self) -> None:
        """ Read real time clock string time stamp. """
        self.rtc_label = str(time.strftime("%d-%b-%Y %H:%M:%S"))
        return

    def __calc_uptime(self) -> None:
        """ Calc uptime millisecond for network heartbeats. """
        self.uptime_millisecond_32_bit = (self.uptime_millisecond_32_bit + self.Ts_ms)
        if self.uptime_millisecond_32_bit >= ((2 ** 32) - 1):
            self.uptime_millisecond_32_bit = 0
        return

    def __calc_blink_period_1000ms(self) -> None:
        """ Blink period 1000 millisecond for soft PLC. """
        # Period millisecond
        if self.__timer_blink_period_1000ms <= 1000:
            self.__timer_blink_period_1000ms = self.__timer_blink_period_1000ms + self.Ts_ms
        else:
            self.__timer_blink_period_1000ms = 0
        # Pulse time millisecond
        if self.__timer_blink_period_1000ms <= 500:
            self.blink_period_1000ms = True
        else:
            self.blink_period_1000ms = False
        return

    def __calc_blink_period_500ms(self) -> None:
        """ Blink period 500 millisecond for soft PLC. """
        # Period millisecond
        if self.__timer_blink_period_500ms <= 500:
            self.__timer_blink_period_500ms = self.__timer_blink_period_500ms + self.Ts_ms
        else:
            self.__timer_blink_period_500ms = 0
        # Pulse time millisecond
        if self.__timer_blink_period_500ms <= 250:
            self.blink_period_500ms = True
        else:
            self.blink_period_500ms = False
        return

    def __call__(self) -> None:
        self.__calc_scan_time_nanosecond()
        self.__calc_arduino_millis()
        self.__calc_scan_time_millisecond()
        self.__calc_scan_time_millisecond_maximum()
        self.__calc_scan_time_second()
        self.__read_rtc()
        self.__read_time_stamp()
        self.__calc_uptime()
        self.__calc_blink_period_1000ms()
        self.__calc_blink_period_500ms()
        return

    def __del__(self) -> None:
        del self
        return


def __unit_test() -> None:
    rtc = RealTimeClock()
    print("[OK] unit test start", rtc.plc_start_time)
    timer1_ms = 0
    for i in range(99):  # while True:
        timer1_ms = timer1_ms + rtc.Ts_ms
        print("[OK] Timer millisecond", timer1_ms, "Time scan millisecond", rtc.time_scan_millisecond)
        rtc()
        time.sleep(0.1)  # second
    # help(rtc)
    print("[OK] unit test stop", rtc.rtc_label)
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
