#!/usr/bin/env python3
"""
QAM调制模块
提供QAM16调制功能
"""

import numpy as np

def qam16_modulate(data):
    """16QAM调制
    
    参数:
        data: 要调制的数据 (bytes类型)
        
    返回:
        symbols: 调制后的复数符号数组 (numpy数组)
    """
    # 16QAM星座图映射
    # 4位数据映射到一个复数符号
    qam16_map = {
        0b0000: -3-3j, 0b0001: -3-1j, 0b0010: -3+3j, 0b0011: -3+1j,
        0b0100: -1-3j, 0b0101: -1-1j, 0b0110: -1+3j, 0b0111: -1+1j,
        0b1000:  3-3j, 0b1001:  3-1j, 0b1010:  3+3j, 0b1011:  3+1j,
        0b1100:  1-3j, 0b1101:  1-1j, 0b1110:  1+3j, 0b1111:  1+1j
    }
    
    # 确保数据长度为4的倍数
    padding = (4 - len(data) % 4) % 4
    data += b'\x00' * padding
    
    symbols = []
    
    # Every 4 bits of data are modulated into one QAM16 symbol
    for i in range(0, len(data), 2):
        #Get the 2 continues bytes 
        if i + 1 < len(data):
            bytes1 = data[i]
            bytes2 = data[i + 1]

            # Combine the two bytes into a 16-bit integer
            word = (bytes1 << 8) | bytes2
            
            #Deliver to 4 blocks with 4 bits each
            for j in range(4):
                #From high to low to get the 4 bits
                bits = (word >> (12 - 4 * j)) & 0x0F

                #Transfer to QAM16 symbol
                try:
                    symbol = qam16_map[bits]
                    symbols.append(symbol)
                except KeyError:
                    raise ValueError(f"无法调制数据块: {bits}")
                    symbols.append(qam16_map[0b0000])  # 默认映射到0b0000符号
    
    return np.array(symbols, dtype=np.complex64)

def qam16_demodulate(symbols):
    """16QAM解调（预留功能）
    
    参数:
        symbols: 调制后的复数符号数组 (numpy数组)
        
    返回:
        data: 解调后的数据 (bytes类型)
    """
    # 16QAM星座图逆映射
    qam16_inv_map = {
        -3-3j: 0b0000, -3-1j: 0b0001, -3+3j: 0b0010, -3+1j: 0b0011,
        -1-3j: 0b0100, -1-1j: 0b0101, -1+3j: 0b0110, -1+1j: 0b0111,
         3-3j: 0b1000,  3-1j: 0b1001,  3+3j: 0b1010,  3+1j: 0b1011,
         1-3j: 0b1100,  1-1j: 0b1101,  1+3j: 0b1110,  1+1j: 0b1111
    }
    
    data = b''
    
    # 对每个符号进行解调
    for symbol in symbols:
        # 找到最近的星座点
        min_dist = float('inf')
        best_symbol = None
        
        for constellation_point, bits in qam16_inv_map.items():
            dist = np.abs(symbol - constellation_point)
            if dist < min_dist:
                min_dist = dist
                best_symbol = bits
        
        # 将4位数据转换为4个字节的低2位
        for j in range(4):
            byte_val = (best_symbol >> (2*(3-j))) & 0x03
            data += bytes([byte_val])
    
    return data