#!/usr/bin/env python3
"""
CRC校验工具模块
提供CRC16校验功能
"""

import crcmod

def calculate_crc16(data):
    """计算CRC16校验码
    
    参数:
        data: 要计算校验码的数据 (bytes类型)
        
    返回:
        crc16: 计算得到的CRC16校验码
    """
    crc16_func = crcmod.predefined.mkPredefinedCrcFun('crc-16')
    return crc16_func(data)

def calculate_crc32(data):
    """计算CRC32校验码（预留功能）
    
    参数:
        data: 要计算校验码的数据 (bytes类型)
        
    返回:
        crc32: 计算得到的CRC32校验码
    """
    crc32_func = crcmod.predefined.mkPredefinedCrcFun('crc-32')
    return crc32_func(data)