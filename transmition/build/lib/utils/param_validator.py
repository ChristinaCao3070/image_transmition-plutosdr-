#!/usr/bin/env python3
"""
参数验证模块
提供输入参数的验证功能
"""

import os

def validate_parameters(args):
    """验证所有输入参数的合法性
    
    参数:
        args: 命令行参数对象
        
    返回:
        is_valid: 参数是否合法
        message: 验证结果消息
    """
    # 验证连接方式
    if ":" not in args.address:
        return False, "地址格式错误,应为ip:<ip>或usb:<id>"
    
    way, _ = args.address.split(":", 1)
    valid_ways = ['ip', 'usb']
    if way not in valid_ways:
        return False, f"连接方式必须是以下之一: {', '.join(valid_ways)}，当前值: {way}"
    
    # 验证载波频率 (70MHz - 6GHz)
    if args.freq < 70e6 or args.freq > 6e9:
        return False, f"载波频率必须在70MHz到6GHz之间，当前值: {args.freq}"
    
    # 验证发射带宽 (2MHz - 16MHz)
    if args.bw < 2e6 or args.bw > 16e6:
        return False, f"发射带宽必须在2MHz到16MHz之间，当前值: {args.bw}"
    
    # 验证采样率 (2MSPS - 16MSPS)
    if args.sample_rate < 2e6 or args.sample_rate > 16e6:
        return False, f"采样率必须在2MSPS到16MSPS之间，当前值: {args.sample_rate}"
    
    # 验证文件是否存在
    if not os.path.exists(args.file):
        return False, f"文件不存在: {args.file}"
        
    # 验证文件类型
    file_ext = os.path.splitext(args.file)[1].lower()
    if file_ext not in ['.wav']:
        print(f"警告: 建议使用WAV格式音频文件，当前文件格式: {file_ext}")
    
    return True, "参数验证通过"

def validate_freq(freq):
    """验证载波频率
    
    参数:
        freq: 载波频率
        
    返回:
        is_valid: 频率是否合法
    """
    return 70e6 <= freq <= 6e9

def validate_bw(bw):
    """验证发射带宽
    
    参数:
        bw: 发射带宽
        
    返回:
        is_valid: 带宽是否合法
    """
    return 2e6 <= bw <= 16e6

def validate_sample_rate(sample_rate):
    """验证采样率
    
    参数:
        sample_rate: 采样率
        
    返回:
        is_valid: 采样率是否合法
    """
    return 2e6 <= sample_rate <= 16e6

def validate_file(file_path):
    """验证文件
    
    参数:
        file_path: 文件路径
        
    返回:
        is_valid: 文件是否合法
        message: 验证结果消息
    """
    if not os.path.exists(file_path):
        return False, f"文件不存在: {file_path}"
    
    if not os.path.isfile(file_path):
        return False, f"不是有效的文件: {file_path}"
    
    return True, "文件验证通过"