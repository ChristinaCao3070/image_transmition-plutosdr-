#!/usr/bin/env python3
"""
PlutoSDR控制模块
负责PlutoSDR设备的连接、配置和数据发送
"""

import adi
import time
import numpy as np

def initialize_pluto(way, address):
    """初始化PlutoSDR连接
    
    参数:
        way: 连接方式 (ip, usb)
        address: 设备地址
        
    返回:
        pluto: 初始化后的PlutoSDR对象
    """
    try:
        if way == 'ip':
            pluto = adi.Pluto(uri=f'ip:{address}')
        elif way == 'usb':
            # USB连接使用默认IP或指定地址
            pluto = adi.Pluto(uri=f'usb:{address}' if address else 'usb:')
        else:
            raise ValueError(f"不支持的连接方式: {way}")
        
        print(f"成功连接PlutoSDR ({way}:{address})")
        return pluto
    except Exception as e:
        print(f"连接PlutoSDR失败: {str(e)}")
        raise

def configure_pluto(pluto, freq, bw, sample_rate):
    """配置PlutoSDR参数
    
    参数:
        pluto: PlutoSDR对象
        freq: 载波频率 (Hz)
        bw: 发射带宽 (Hz)
        sample_rate: 采样率 (SPS)
        
    返回:
        pluto: 配置后的PlutoSDR对象
    """
    try:
        # 设置发射参数
        pluto.tx_rf_bandwidth = bw
        pluto.tx_lo = freq
        pluto.tx_hardwaregain_chan0 = -5  # 设置发射增益（根据需要调整）
        pluto.sample_rate = sample_rate
        
        # 启用发射通道
        pluto.tx_enabled_channels = [0]
        
        print(f"PlutoSDR配置完成:")
        print(f"  载波频率: {freq} Hz")
        print(f"  发射带宽: {bw} Hz")
        print(f"  采样率: {sample_rate} SPS")
        print(f"  发射增益: {pluto.tx_hardwaregain_chan0} dB")
        
        return pluto
    except Exception as e:
        print(f"配置PlutoSDR失败: {str(e)}")
        raise

def send_frames(pluto, frames, sample_rate, modulation_func):
    """发送帧数据
    
    参数:
        pluto: PlutoSDR对象
        frames: 帧列表
        sample_rate: 采样率 (SPS)
        modulation_func: 调制函数
    """
    try:
        # 发送所有帧
        total_frames = len(frames)
        print(f"开始发送数据，共 {total_frames} 帧")
        
        for i, frame in enumerate(frames):
            # 调制帧数据
            modulated_data = modulation_func(frame)
            
            # 获取调制后的数据长度
            data_len = len(modulated_data)
            
            # 对于每帧数据，创建一个新的匹配大小的缓冲区
            try:
                # 销毁旧缓冲区
                pluto.tx_destroy_buffer()
                
                # 设置新的缓冲区大小，确保与数据长度匹配
                pluto.tx_buffer_size = data_len
                
                # 发送数据
                pluto.tx(modulated_data)
                
            except Exception as e:
                # 记录具体错误信息
                print(f"发送第 {i+1}/{total_frames} 帧失败: {str(e)}")
                print(f"  帧数据长度: {len(frame)} 字节")
                print(f"  调制后数据长度: {data_len} 符号")
                print(f"  缓冲区大小: {pluto.tx_buffer_size} 符号")
                raise
            
            # 打印进度
            if (i + 1) % 10 == 0 or (i + 1) == total_frames:
                progress = (i + 1) / total_frames * 100
                print(f"  已发送 {i + 1}/{total_frames} 帧 ({progress:.1f}%)")
            
            # 短暂延迟，避免设备过载
            time.sleep(0.05)
        
        print("所有数据发送完成")
        
    except Exception as e:
        print(f"发送数据失败: {str(e)}")
        raise

def close_pluto(pluto):
    """关闭PlutoSDR连接
    
    参数:
        pluto: PlutoSDR对象
    """
    if pluto:
        try:
            pluto.tx_destroy_buffer()
            print("已关闭PlutoSDR连接")
        except Exception as e:
            print(f"关闭PlutoSDR连接失败: {str(e)}")