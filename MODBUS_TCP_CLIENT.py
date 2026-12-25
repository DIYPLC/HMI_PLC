#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""
Simple MODBUS TCP client
MODBUS Master == TCP client
MODBUS function 3  read holding registers uint16
MODBUS function 16 write multiple holding registers uint16
MODBUS function 6  write single register
MODBUS function 4  read one input register
Learn more at: http://www.modbus.org/
"""

import socket, struct, array


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_uint16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read holding register uint16 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 1
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBH", rx_adu)
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_register_uint16:
        print("[ERROR] modbus_tcp_client_read_holding_register_uint16()",
              er_modbus_tcp_client_read_holding_register_uint16)
        return int(0)


def modbus_tcp_client_write_multiple_holding_register_uint16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0) -> None:
    """ MODBUS TCP client write holding register uint16 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 9
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 1
            tx_byte_count = 2
            tx_register_value = int(register_value) & 0xFFFF  # Limit value
            tx_adu = struct.pack(
                ">HHHBBHHBH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_uint16:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_uint16()",
              er_modbus_tcp_client_write_multiple_holding_register_uint16)
    return


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_int16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read holding register int16 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 1
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBh", rx_adu)
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_register_int16:
        print("[ERROR] modbus_tcp_client_read_holding_register_int16()",
              er_modbus_tcp_client_read_holding_register_int16)
        return int(0)


def modbus_tcp_client_write_multiple_holding_register_int16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0) -> None:
    """ MODBUS TCP client write holding register int16 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 9
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 1
            tx_byte_count = 2
            tx_register_value = int(register_value)
            tx_adu = struct.pack(
                ">HHHBBHHBh",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_int16:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_int16()",
              er_modbus_tcp_client_write_multiple_holding_register_int16)
    return


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_uint32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read holding register uint32 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 2
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBI", rx_adu)
            # Option change data order.
            rx_hi, rx_lo = struct.unpack(">HH", struct.pack(">I", rx_register_value))
            (rx_register_value,) = struct.unpack(">I", struct.pack(">HH", rx_lo, rx_hi))
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_register_uint32:
        print("[ERROR] modbus_tcp_client_read_holding_register_uint32()",
              er_modbus_tcp_client_read_holding_register_uint32)
        return int(0)


def modbus_tcp_client_write_multiple_holding_register_uint32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0) -> None:
    """ MODBUS TCP client write holding register uint32 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 11
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 2
            tx_byte_count = 4
            tx_register_value = int(register_value) & 0xFFFFFFFF  # Limit value
            # Option change data order.
            tx_hi, tx_lo = struct.unpack(">HH", struct.pack(">I", tx_register_value))
            (tx_register_value,) = struct.unpack(">I", struct.pack(">HH", tx_lo, tx_hi))
            tx_adu = struct.pack(
                ">HHHBBHHBI",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_uint32:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_uint32()",
              er_modbus_tcp_client_write_multiple_holding_register_uint32)
    return


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_int32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read holding register int32 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 2
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBI", rx_adu)
            # Option change data order.
            rx_hi, rx_lo = struct.unpack(">HH", struct.pack(">I", rx_register_value))
            (rx_register_value,) = struct.unpack(">I", struct.pack(">HH", rx_lo, rx_hi))
            # uint32 to int32
            (rx_register_value,) = struct.unpack(">i", struct.pack(">I", rx_register_value))
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_register_int32:
        print("[ERROR] modbus_tcp_client_read_holding_register_int32()",
              er_modbus_tcp_client_read_holding_register_int32)
        return int(0)


def modbus_tcp_client_write_multiple_holding_register_int32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0) -> None:
    """ MODBUS TCP client write holding register int32 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 11
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 2
            tx_byte_count = 4
            # int32 to uint32
            (tx_register_value,) = struct.unpack(">I", struct.pack(">i", register_value))
            # Option change data order.
            tx_hi, tx_lo = struct.unpack(">HH", struct.pack(">I", tx_register_value))
            (tx_register_value,) = struct.unpack(">I", struct.pack(">HH", tx_lo, tx_hi))
            tx_adu = struct.pack(
                ">HHHBBHHBI",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_int32:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_int32()",
              er_modbus_tcp_client_write_multiple_holding_register_int32)
    return


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_float32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> float:
    """ MODBUS TCP client read holding register float32 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 2
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBI", rx_adu)
            # Option change data order.
            rx_hi, rx_lo = struct.unpack(">HH", struct.pack(">I", rx_register_value))
            (rx_register_value,) = struct.unpack(">I", struct.pack(">HH", rx_lo, rx_hi))
            # uint32 to float32
            (rx_register_value,) = struct.unpack(">f", struct.pack(">I", rx_register_value))
            return float(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_registers_float32:
        print("[ERROR] modbus_tcp_client_read_holding_registers_float32()",
              er_modbus_tcp_client_read_holding_registers_float32)
        return float(0.0)


def modbus_tcp_client_write_multiple_holding_register_float32(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0.0) -> None:
    """ MODBUS TCP client write holding register float32 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 11
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 2
            tx_byte_count = 4
            # float32 to uint32
            (tx_register_value,) = struct.unpack(">I", struct.pack(">f", float(register_value)))
            # Option change data order.
            tx_hi, tx_lo = struct.unpack(">HH", struct.pack(">I", tx_register_value))
            (tx_register_value,) = struct.unpack(">I", struct.pack(">HH", tx_lo, tx_hi))
            tx_adu = struct.pack(
                ">HHHBBHHBI",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_float32:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_float32()",
              er_modbus_tcp_client_write_multiple_holding_register_float32)
    return


# ----------------------------------------------------------------------------


def modbus_tcp_client_read_holding_register_float64(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> float:
    """ MODBUS TCP client read holding register float64 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 3
            tx_register_address = register_address
            tx_register_count = 4
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBQ", rx_adu)
            # Option change data order.
            w0, w1, w2, w3 = struct.unpack(">HHHH", struct.pack(">Q", rx_register_value))
            (rx_register_value,) = struct.unpack(">Q", struct.pack(">HHHH", w3, w2, w1, w0))
            # uint64 to float64
            (rx_register_value,) = struct.unpack(">d", struct.pack(">Q", rx_register_value))
            return float(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_holding_register_float64:
        print("[ERROR] modbus_tcp_client_read_holding_register_float64()",
              er_modbus_tcp_client_read_holding_register_float64)
        return float(0)


def modbus_tcp_client_write_multiple_holding_register_float64(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0,
        register_value=0.0) -> None:
    """ MODBUS TCP client write holding register float64 to PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 0
            tx_protocol_id = 0
            tx_message_length = 15
            tx_modbus_address = modbus_address
            tx_modbus_function = 16  # Write multiple holding registers
            tx_register_address = int(register_address) & 0xFFFF  # Limit address
            tx_register_count = 4
            tx_byte_count = 8
            # float64 to uint64
            (tx_register_value,) = struct.unpack(">Q", struct.pack(">d", float(register_value)))
            # Option change data order.
            w0, w1, w2, w3 = struct.unpack(">HHHH", struct.pack(">Q", tx_register_value))
            (tx_register_value,) = struct.unpack(">Q", struct.pack(">HHHH", w3, w2, w1, w0))
            tx_adu = struct.pack(
                ">HHHBBHHBQ",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count,
                tx_byte_count,
                tx_register_value)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            return
    except BaseException as er_modbus_tcp_client_write_multiple_holding_register_float64:
        print("[ERROR] modbus_tcp_client_write_multiple_holding_register_float64()",
              er_modbus_tcp_client_write_multiple_holding_register_float64)
    return


# ----------------------------------------------------------------------------

def modbus_tcp_client_read_input_register_int16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read input register int16 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 4  # read_input_register
            tx_register_address = register_address
            tx_register_count = 1
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBh", rx_adu)
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_input_register_int16:
        print("[ERROR] modbus_tcp_client_read_input_register_int16()",
              er_modbus_tcp_client_read_input_register_int16)
        return int(0)


def modbus_tcp_client_read_input_register_uint16(
        ip_address='127.0.0.1',
        tcp_port=502,
        modbus_address=1,
        register_address=0) -> int:
    """ MODBUS TCP client read input register uint16 from PLC """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            timeout_seconds = 1.0
            client_socket.settimeout(timeout_seconds)
            client_socket.connect((ip_address, tcp_port))
            tx_transaction_id = 1
            tx_protocol_id = 0
            tx_message_length = 6
            tx_modbus_address = modbus_address
            tx_modbus_function = 4  # read_input_register
            tx_register_address = register_address
            tx_register_count = 1
            tx_adu = struct.pack(
                ">HHHBBHH",
                tx_transaction_id,
                tx_protocol_id,
                tx_message_length,
                tx_modbus_address,
                tx_modbus_function,
                tx_register_address,
                tx_register_count)
            client_socket.send(tx_adu)
            rx_adu = client_socket.recv(1500)
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBH", rx_adu)
            return int(rx_register_value)
    except BaseException as er_modbus_tcp_client_read_input_register_uint16:
        print("[ERROR] modbus_tcp_client_read_input_register_uint16()",
              er_modbus_tcp_client_read_input_register_uint16)
        return int(0)


# ----------------------------------------------------------------------------


class ModbusTcpClient(object):

    def __init__(self) -> None:
        self.MW = array.array('H', [0] * 65536)  # MW[0]...MW[65535] uint16
        self.Transaction_counter = 0
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        return

    def start_tcp_client(self, ip_address='127.0.0.1', tcp_port=502) -> None:
        try:
            self.client_socket.connect((ip_address, tcp_port))
            timeout_seconds = 1.0
            self.client_socket.settimeout(timeout_seconds)
        except BaseException as er_client_socket_connect:
            print("[ERROR] client_socket.connect()", er_client_socket_connect)
        return

    def __del__(self) -> None:
        self.client_socket.close()
        del self
        return

    def get_mw(self, mw_address) -> int:
        return self.MW[(mw_address & 0xFFFF)]

    def set_mw(self, mw_address, mw_value) -> None:
        self.MW[(mw_address & 0xFFFF)] = mw_value & 0xFFFF
        return

    def read_holding_register_uint16(self, modbus_address=1, register_address=0) -> int:
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 6
        tx_modbus_address = modbus_address
        tx_modbus_function = 3  # Read holding registers
        tx_register_address = register_address
        tx_register_count = 1
        tx_adu = struct.pack(
            ">HHHBBHH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_count)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 = Ethernet MTU size
        error = (len(rx_adu) != 11)  # 11 byte OK
        if not error:
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value) = struct.unpack(">HHHBBBH", rx_adu)
            error = error or (rx_transaction_id != tx_transaction_id)
            error = error or (rx_protocol_id != tx_protocol_id)
            error = error or (rx_message_length != tx_register_count * 2 + 3)
            error = error or (rx_modbus_address != tx_modbus_address)
            error = error or (rx_modbus_function != tx_modbus_function)
            error = error or (rx_byte_count != tx_register_count * 2)
            if not error:
                register_value = rx_register_value
            else:
                print("[ERROR] read holding register")
                print(tx_adu)
                print(rx_adu)
                register_value = 0
        else:
            print("[ERROR] read holding register")
            print(tx_adu)
            print(rx_adu)
            register_value = 0
        return register_value

    def read_holding_register_float32(self, modbus_address=1, register_address=0) -> float:
        """ use Register_address and Register_address + 1 """
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 6
        tx_modbus_address = modbus_address
        tx_modbus_function = 3  # Read holding registers
        tx_register_address = register_address
        tx_register_count = 2
        tx_adu = struct.pack(
            ">HHHBBHH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_count)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 = Ethernet MTU size
        error = (len(rx_adu) != 13)  # 13 byte OK
        if not error:
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_byte_count,
             rx_register_value1,
             rx_register_value2) = struct.unpack(">HHHBBBHH", rx_adu)
            error = error or (rx_transaction_id != tx_transaction_id)
            error = error or (rx_protocol_id != tx_protocol_id)
            error = error or (rx_message_length != tx_register_count * 2 + 3)
            error = error or (rx_modbus_address != tx_modbus_address)
            error = error or (rx_modbus_function != tx_modbus_function)
            error = error or (rx_byte_count != tx_register_count * 2)
            if not error:
                decode_float32 = struct.unpack(">f",
                                               struct.pack(">HH", rx_register_value2, rx_register_value1))
                register_value = decode_float32[0]
            else:
                print("[ERROR] read holding register")
                print(tx_adu)
                print(rx_adu)
                register_value = 0.0
        else:
            print("[ERROR] read holding register")
            print(tx_adu)
            print(rx_adu)
            register_value = 0.0
        return register_value

    def write_multiple_holding_register_uint16(self, modbus_address=1, register_address=0, register_value=0) -> bool:
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 9
        tx_modbus_address = modbus_address
        tx_modbus_function = 16  # Write multiple holding registers
        tx_register_address = register_address
        tx_register_count = 1
        tx_byte_count = 2
        tx_register_value = register_value
        tx_adu = struct.pack(
            ">HHHBBHHBH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_count,
            tx_byte_count,
            tx_register_value)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 Ethernet MTU size
        error = (len(rx_adu) != 12)  # 12 byte OK
        if not error:
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            error = error or (rx_transaction_id != tx_transaction_id)
            error = error or (rx_protocol_id != tx_protocol_id)
            error = error or (rx_message_length != 6)
            error = error or (rx_modbus_address != tx_modbus_address)
            error = error or (rx_modbus_function != tx_modbus_function)
            error = error or (rx_register_count != tx_register_count)
            if error:
                print("[ERROR] write multiple holding register")
                print(tx_adu)
                print(rx_adu)
        else:
            print("[ERROR] write multiple holding register")
            print(tx_adu)
            print(rx_adu)
            error = True
        return error

    def write_multiple_holding_register_float32(self, modbus_address=1, register_address=0, register_value=0.0) -> bool:
        """ use Register_address and Register_address + 1 """
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 11
        tx_modbus_address = modbus_address
        tx_modbus_function = 16  # Write multiple holding registers
        tx_register_address = register_address
        tx_register_count = 2
        tx_byte_count = 4
        tx_register_value = register_value
        (tx_register_value2, tx_register_value1) = struct.unpack(
            ">HH", struct.pack(">f", register_value))
        tx_adu = struct.pack(
            ">HHHBBHHBHH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_count,
            tx_byte_count,
            tx_register_value1,
            tx_register_value2)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 Ethernet MTU size
        error = (len(rx_adu) != 12)  # 12 byte OK
        if not error:
            (rx_transaction_id,
             rx_protocol_id,
             rx_message_length,
             rx_modbus_address,
             rx_modbus_function,
             rx_register_address,
             rx_register_count) = struct.unpack(">HHHBBHH", rx_adu)
            error = error or (rx_transaction_id != tx_transaction_id)
            error = error or (rx_protocol_id != tx_protocol_id)
            error = error or (rx_message_length != 6)
            error = error or (rx_modbus_address != tx_modbus_address)
            error = error or (rx_modbus_function != tx_modbus_function)
            error = error or (rx_register_count != tx_register_count)
            if error:
                print("[ERROR] write multiple holding register")
                print(tx_adu)
                print(rx_adu)
        else:
            print("[ERROR] write multiple holding register")
            print(tx_adu)
            print(rx_adu)
            error = True
        return error

    def write_single_register(self, modbus_address=1, register_address=0, register_value=0) -> bool:
        """ Write single holding register uint16 """
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 6
        tx_modbus_address = modbus_address
        tx_modbus_function = 6  # write_single_register
        tx_register_address = register_address
        tx_register_value = register_value
        tx_adu = struct.pack(
            ">HHHBBHH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_value)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 Ethernet MTU size
        error = (len(rx_adu) != 12)  # 12 byte OK
        if not error:
            error = (rx_adu != tx_adu)
            if error:
                print("[ERROR] write single register 1")
                print(tx_adu)
                print(rx_adu)
        else:
            print("[ERROR] write single register 2")
            print(tx_adu)
            print(rx_adu)
            error = True
        return error

    def read_holding_registers(self, modbus_address=1, register_address=0, register_count=1) -> None:
        self.Transaction_counter = (self.Transaction_counter + 1) & 0xFFFF
        tx_transaction_id = self.Transaction_counter
        tx_protocol_id = 0
        tx_message_length = 6
        tx_modbus_address = modbus_address & 0xFF
        tx_modbus_function = 3  # Read holding registers
        tx_register_address = int(register_address) & 0xFFFF
        tx_register_count = int(register_count) & 0xFF  # 1...127 Maximum
        tx_adu = struct.pack(
            ">HHHBBHH",
            tx_transaction_id,
            tx_protocol_id,
            tx_message_length,
            tx_modbus_address,
            tx_modbus_function,
            tx_register_address,
            tx_register_count)
        self.client_socket.send(tx_adu)
        rx_adu = self.client_socket.recv(1500)  # 1500 Ethernet MTU size
        error = (len(rx_adu) != register_count * 2 + 9)  # Check len ADU
        if not error:
            rx_transaction_id = int((rx_adu[0] << 8) | rx_adu[1]) & 0xFFFF
            rx_protocol_id = int((rx_adu[2] << 8) | rx_adu[3]) & 0xFFFF
            rx_message_length = int((rx_adu[4] << 8) | rx_adu[5]) & 0xFFFF
            rx_modbus_address = int(rx_adu[6]) & 0xFF
            rx_modbus_function = int(rx_adu[7]) & 0xFF
            rx_byte_count = int(rx_adu[8]) & 0xFF
            error = error or (rx_transaction_id != tx_transaction_id)
            error = error or (rx_protocol_id != tx_protocol_id)
            error = error or (rx_message_length != tx_register_count * 2 + 3)
            error = error or (rx_modbus_address != tx_modbus_address)
            error = error or (rx_modbus_function != tx_modbus_function)
            error = error or (rx_byte_count != tx_register_count * 2)
            if not error:
                for Counter in range(tx_register_count):  # Counter = 0...Register_count
                    hi_byte = int(rx_adu[9 + Counter * 2]) & 0xFF
                    lo_byte = int(rx_adu[10 + Counter * 2]) & 0xFF
                    register_value = int((hi_byte << 8) | lo_byte) & 0xFFFF
                    reg_adr = int(Counter + register_address) & 0xFFFF
                    self.MW[reg_adr] = register_value
            else:
                print("[ERROR] read holding register")
        else:
            print("[ERROR] read holding register")
        return


def __unit_test() -> None:
    IP_ADR = '127.0.0.1'
    TCP_PORT = 502
    # ----------------------------------------------------------------------------
    mw0 = 1616
    modbus_tcp_client_write_multiple_holding_register_uint16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_uint16()")
    mw0 = modbus_tcp_client_read_holding_register_uint16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_uint16()")
    # ----------------------------------------------------------------------------
    mw0 = -1616
    modbus_tcp_client_write_multiple_holding_register_int16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_int16()")
    mw0 = modbus_tcp_client_read_holding_register_int16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_int16()")
    # ----------------------------------------------------------------------------
    mw0 = 320032
    modbus_tcp_client_write_multiple_holding_register_uint32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_uint32()")
    mw0 = modbus_tcp_client_read_holding_register_uint32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_uint32()")
    # ----------------------------------------------------------------------------
    mw0 = -320032
    modbus_tcp_client_write_multiple_holding_register_int32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_int32()")
    mw0 = modbus_tcp_client_read_holding_register_int32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_int32()")
    # ----------------------------------------------------------------------------
    mw0 = -0.5
    modbus_tcp_client_write_multiple_holding_register_float32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_float32()")
    mw0 = modbus_tcp_client_read_holding_register_float32(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_float32()")
    # ----------------------------------------------------------------------------
    mw0 = -0.25
    modbus_tcp_client_write_multiple_holding_register_float64(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0,
        register_value=mw0)
    print("[OK] write mw0 =", mw0, "modbus_tcp_client_write_multiple_holding_register_float64()")
    mw0 = modbus_tcp_client_read_holding_register_float64(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=0)
    print("[OK] read  mw0 =", mw0, "modbus_tcp_client_read_holding_register_float64()")
    # ----------------------------------------------------------------------------
    iw3 = modbus_tcp_client_read_input_register_uint16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=3)
    print("[OK] read  iw3 =", iw3, "modbus_tcp_client_read_input_register_uint16()")
    # ----------------------------------------------------------------------------
    iw3 = modbus_tcp_client_read_input_register_int16(
        ip_address=IP_ADR,
        tcp_port=TCP_PORT,
        modbus_address=1,
        register_address=3)
    print("[OK] read  iw3 =", iw3, "modbus_tcp_client_read_input_register_int16()")
    # ----------------------------------------------------------------------------
    try:
        plc1 = ModbusTcpClient()
        plc1.start_tcp_client(ip_address=IP_ADR, tcp_port=TCP_PORT)
        mw0 = 777
        plc1.write_multiple_holding_register_uint16(register_address=0, register_value=mw0)
        print("[OK] write mw0 =", mw0, "ModbusTcpClient.write_multiple_holding_register_uint16()")
        mw0 = plc1.read_holding_register_uint16(register_address=0)
        print("[OK] read  mw0 =", mw0, "ModbusTcpClient.read_holding_register_uint16()")
        # ----------------------------------------------------------------------------
        mw0 = 4321
        plc1.write_single_register(register_address=0, register_value=mw0)
        print("[OK] write mw0 =", mw0, "ModbusTcpClient.write_single_register()")
        mw0 = plc1.read_holding_register_uint16(register_address=0)
        print("[OK] read  mw0 =", mw0, "ModbusTcpClient.read_holding_register_uint16()")
        # ----------------------------------------------------------------------------
        mw0 = -555.0
        plc1.write_multiple_holding_register_float32(register_address=0, register_value=mw0)
        print("[OK] write mw0 =", mw0, "ModbusTcpClient.write_multiple_holding_register_float32()")
        mw0 = plc1.read_holding_register_float32(register_address=0)
        print("[OK] read  mw0 =", mw0, "ModbusTcpClient.read_holding_register_float32()")
        del plc1
    except BaseException as error:
        print("[ERROR] ModbusTcpClient()", error)
    input("[OK] press any key for exit...")


if __name__ == "__main__":
    __unit_test()


"""

********************************************************************************************************************

Hardware old:
+-------------------------------------+
| HMI                                 |
| +---------------------------------+ |
| | TCP client                      | |
| | +-----------------------------+ | |
| | | MODBUS Master               | | |
| | | +-------------------------+ | | |
| | | | Read holding registers  | | | |
| | | | Write holding registers | | | |
| | | | Data type uint16        | | | |
| | | | Address MW0...MW65535   | | | |
| | | +-------------------------+ | | |
| | +-----------------------------+ | |
| +---------------------------------+ |
+---+---------------------------------+
    |
    | Ethernet (MODBUS TCP)
    |
+---+--------------------------------+
| Ethernet to RS485 MODBUS convertor |
| +--------------------------------+ |
| | TCP server                     | |
| | IP address = 162.168.13.128    | |
| | TCP port = 502                 | |
| +--------------------------------+ |
+---+--------------------------------+
    |
    | RS485 (MODBUS RTU or MODBUS ASCII)
    |
+---+---------------------------+
| PLC (old)                     |
| +---------------------------+ |
| | MODBUS Slave address 1    | |
| | +-----------------------+ | |
| | | Holding registers     | | |
| | | Data type uint16      | | |
| | | Address MW0...MW65535 | | |
| | +-----------------------+ | |
| +---------------------------+ |
+-------------------------------+

Hardware new:
+-------------------------------------+
| HMI                                 |
| +---------------------------------+ |
| | TCP client                      | |
| | +-----------------------------+ | |
| | | MODBUS Master               | | |
| | | +-------------------------+ | | |
| | | | Read holding registers  | | | |
| | | | Write holding registers | | | |
| | | | Data type uint16        | | | |
| | | | Address MW0...MW65535   | | | |
| | | +-------------------------+ | | |
| | +-----------------------------+ | |
| +---------------------------------+ |
+---+---------------------------------+
    |
    | Ethernet (MODBUS TCP)
    |
+---+-------------------------------+
| PLC (new)                         |
| +-------------------------------+ |
| | TCP server                    | |
| | IP address = 162.168.13.128   | |
| | TCP port = 502                | |
| | +---------------------------+ | |
| | | MODBUS Slave address 1    | | |
| | | +-----------------------+ | | |
| | | | Holding registers     | | | |
| | | | Data type uint16      | | | |
| | | | Address MW0...MW65535 | | | |
| | | +-----------------------+ | | |
| | +---------------------------+ | |
| +-------------------------------+ |
+-----------------------------------+

********************************************************************************************************************

Read one holding register from PLC
Example MODBUS TCP request:
     |-ADU-----------------------------| (ADU = Application Data Unit)
     |-MBAP---------------|-PDU--------| (MBAP = MODBUS Application Protocol) (PDU = Protocol Data Unit)
     00 01 02 03 04 05 06 07 08 09 10 11 (Byte number   DEC)
HMI: 00 01 00 00 00 06 01 03 00 02 00 01 (Transmit byte HEX)
      |  |  |  |  |  |  |  |  |  |  |  |
      |  |  |  |  |  |  |  |  |  |  |  +-MODBUS TCP PDU Register count low byte
      |  |  |  |  |  |  |  |  |  |  +----MODBUS TCP PDU Register count high byte
      |  |  |  |  |  |  |  |  |  +-------MODBUS TCP PDU Register start address low byte
      |  |  |  |  |  |  |  |  +----------MODBUS TCP PDU Register start address high byte
      |  |  |  |  |  |  |  +-------------MODBUS TCP PDU MODBUS function code
      |  |  |  |  |  |  +----------------MODBUS TCP MBAP MODBUS slave address
      |  |  |  |  |  +-------------------MODBUS TCP MBAP Message length low byte (after this)
      |  |  |  |  +----------------------MODBUS TCP MBAP Message length high byte
      |  |  |  +-------------------------MODBUS TCP MBAP Protocol Identifier low byte (constant)
      |  |  +----------------------------MODBUS TCP MBAP Protocol Identifier high byte (constant)
      |  +-------------------------------MODBUS TCP MBAP Transaction Identifier low byte (counter)
      +----------------------------------MODBUS TCP MBAP Transaction Identifier high byte (counter)
Example MODBUS TCP response:
     |-ADU--------------------------| (ADU = Application Data Unit)
     |-MBAP---------------|-PDU-----| (MBAP = MODBUS Application Protocol) (PDU = Protocol Data Unit)
     00 01 02 03 04 05 06 07 08 09 10 (Byte number   DEC)
PLC: 00 01 00 00 00 05 01 03 02 00 FF (Receive  byte HEX)
      |  |  |  |  |  |  |  |  |  |  |
      |  |  |  |  |  |  |  |  |  |  +-MODBUS TCP PDU Register value low byte
      |  |  |  |  |  |  |  |  |  +----MODBUS TCP PDU Register value high byte
      |  |  |  |  |  |  |  |  +-------MODBUS TCP PDU Byte count (after this)
      |  |  |  |  |  |  |  +----------MODBUS TCP PDU MODBUS function code
      |  |  |  |  |  |  +-------------MODBUS TCP MBAP MODBUS slave address
      |  |  |  |  |  +----------------MODBUS TCP MBAP Message length low byte (after this)
      |  |  |  |  +-------------------MODBUS TCP MBAP Message length high byte
      |  |  |  +----------------------MODBUS TCP MBAP Protocol Identifier low byte (constant)
      |  |  +-------------------------MODBUS TCP MBAP Protocol Identifier high byte (constant)
      |  +----------------------------MODBUS TCP MBAP Transaction Identifier low byte (counter)
      +-------------------------------MODBUS TCP MBAP Transaction Identifier high byte (counter)

********************************************************************************************************************

Write one holding register from PLC
Example MODBUS TCP request:
     |-ADU--------------------------------------| (ADU = Application Data Unit)
     |-MBAP---------------|-PDU-----------------| (MBAP = MODBUS Application Protocol) (PDU = Protocol Data Unit)
     00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 (Byte number   DEC)
HMI: 00 01 00 00 00 09 01 10 00 02 00 01 02 00 FF (Transmit byte HEX)
      |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
      |  |  |  |  |  |  |  |  |  |  |  |  |  |  +-MODBUS TCP PDU Register value low byte
      |  |  |  |  |  |  |  |  |  |  |  |  |  +----MODBUS TCP PDU Register value high byte
      |  |  |  |  |  |  |  |  |  |  |  |  +-------MODBUS TCP PDU Byte count (after this)
      |  |  |  |  |  |  |  |  |  |  |  +----------MODBUS TCP PDU Register count low byte
      |  |  |  |  |  |  |  |  |  |  +-------------MODBUS TCP PDU Register count high byte
      |  |  |  |  |  |  |  |  |  +----------------MODBUS TCP PDU Register start address low byte
      |  |  |  |  |  |  |  |  +-------------------MODBUS TCP PDU Register start address high byte
      |  |  |  |  |  |  |  +----------------------MODBUS TCP PDU MODBUS function code
      |  |  |  |  |  |  +-------------------------MODBUS TCP MBAP MODBUS slave address
      |  |  |  |  |  +----------------------------MODBUS TCP MBAP Message length low byte (after this)
      |  |  |  |  +-------------------------------MODBUS TCP MBAP Message length high byte
      |  |  |  +----------------------------------MODBUS TCP MBAP Protocol Identifier low byte (constant)
      |  |  +-------------------------------------MODBUS TCP MBAP Protocol Identifier high byte (constant)
      |  +----------------------------------------MODBUS TCP MBAP Transaction Identifier low byte (counter)
      +-------------------------------------------MODBUS TCP MBAP Transaction Identifier high byte (counter)
Example MODBUS TCP response:
     |-ADU-----------------------------| (ADU = Application Data Unit)
     |-MBAP---------------|-PDU--------| (MBAP = MODBUS Application Protocol) (PDU = Protocol Data Unit)
     00 01 02 03 04 05 06 07 08 09 10 11 (Byte number   DEC)
PLC: 00 01 00 00 00 06 01 10 00 02 00 01 (Receive  byte HEX)
      |  |  |  |  |  |  |  |  |  |  |  |
      |  |  |  |  |  |  |  |  |  |  |  +-MODBUS TCP PDU Register count low byte
      |  |  |  |  |  |  |  |  |  |  +----MODBUS TCP PDU Register count high byte
      |  |  |  |  |  |  |  |  |  +-------MODBUS TCP PDU Register start address low byte
      |  |  |  |  |  |  |  |  +----------MODBUS TCP PDU Register start address high byte
      |  |  |  |  |  |  |  +-------------MODBUS TCP PDU MODBUS function code
      |  |  |  |  |  |  +----------------MODBUS TCP MBAP MODBUS slave address
      |  |  |  |  |  +-------------------MODBUS TCP MBAP Message length low byte (after this)
      |  |  |  |  +----------------------MODBUS TCP MBAP Message length high byte
      |  |  |  +-------------------------MODBUS TCP MBAP Protocol Identifier low byte (constant)
      |  |  +----------------------------MODBUS TCP MBAP Protocol Identifier high byte (constant)
      |  +-------------------------------MODBUS TCP MBAP Transaction Identifier low byte (counter)
      +----------------------------------MODBUS TCP MBAP Transaction Identifier high byte (counter)

********************************************************************************************************************
"""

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
