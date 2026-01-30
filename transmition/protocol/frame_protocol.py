#!/usr/bin/env python3
"""
帧协议处理模块
实现自定义的帧协议，用于数据的分块发送和接收
"""
import struct
import sys
import os
# 添加项目根目录到Python路径，确保可以正确导入模块
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.crc_utils import calculate_crc16

class FrameProtocol:
    """自定义帧协议处理类
    
    帧结构定义：
    同步头 (2字节) | 帧类型 (1字节) | 总帧数 (2字节) | 当前帧数 (2字节) | 数据长度 (2字节) | 数据 (N字节) | CRC16校验 (2字节)
    """
    
    # 帧结构常量
    SYNC_HEADER = b'\xAA\x55'  # 同步头
    FRAME_TYPE_DATA = 0x01      # 数据帧类型
    FRAME_TYPE_EOF = 0x02       # 结束帧类型
    
    def __init__(self, max_data_size=4096):
        """初始化帧协议处理器
        
        参数:
            max_data_size: 每帧最大数据长度 (默认4096字节)
        """
        self.max_data_size = max_data_size
    
    def create_frame(self, data, frame_type, total_frames, current_frame):
        """创建帧数据
        
        参数:
            data: 帧数据内容 (bytes类型)
            frame_type: 帧类型 (FRAME_TYPE_DATA 或 FRAME_TYPE_EOF)
            total_frames: 总帧数
            current_frame: 当前帧索引
            
        返回:
            frame: 完整的帧数据 (bytes类型)
        """
        data_len = len(data)
        
        # 组装帧头
        header = self.SYNC_HEADER
        header += struct.pack('B', frame_type)
        header += struct.pack('H', total_frames)
        header += struct.pack('H', current_frame)
        header += struct.pack('H', data_len)
        
        # 计算CRC16校验
        crc_data = header + data
        crc = calculate_crc16(crc_data)
        
        # 完整帧 = 帧头 + 数据 + CRC校验
        frame = header + data + struct.pack('H', crc)
        
        return frame
    
    def split_file_to_frames(self, file_path):
        """将文件分割为帧
        
        参数:
            file_path: 要分割的文件路径
            
        返回:
            frames: 帧列表，每个元素是一个完整的帧数据
        """
        frames = []
        
        # 获取文件大小
        import os
        file_size = os.path.getsize(file_path)
        
        # 计算总帧数
        total_frames = (file_size + self.max_data_size - 1) // self.max_data_size
        
        # 读取文件并分块
        with open(file_path, 'rb') as f:
            current_frame = 0
            while True:
                data = f.read(self.max_data_size)
                if not data:
                    break
                
                # 创建数据帧
                frame = self.create_frame(data, self.FRAME_TYPE_DATA, total_frames, current_frame)
                frames.append(frame)
                current_frame += 1
        
        # 创建结束帧
        eof_frame = self.create_frame(b'', self.FRAME_TYPE_EOF, total_frames, current_frame)
        frames.append(eof_frame)
        
        return frames
    
    def parse_frame(self, frame_data):
        """解析帧数据（预留接收功能）
        
        参数:
            frame_data: 完整的帧数据 (bytes类型)
            
        返回:
            frame_info: 解析后的帧信息字典
        """
        # 验证同步头
        if frame_data[:2] != self.SYNC_HEADER:
            raise ValueError("同步头验证失败")
        
        # 解析帧头
        frame_type = struct.unpack('B', frame_data[2:3])[0]
        total_frames = struct.unpack('H', frame_data[3:5])[0]
        current_frame = struct.unpack('H', frame_data[5:7])[0]
        data_len = struct.unpack('H', frame_data[7:9])[0]
        
        # 提取数据
        data_start = 9
        data_end = data_start + data_len
        data = frame_data[data_start:data_end]
        
        # 验证CRC16校验
        crc_received = struct.unpack('H', frame_data[data_end:data_end+2])[0]
        crc_calculated = calculate_crc16(frame_data[:data_end])
        
        if crc_received != crc_calculated:
            raise ValueError("CRC校验失败")
        
        return {
            'frame_type': frame_type,
            'total_frames': total_frames,
            'current_frame': current_frame,
            'data_len': data_len,
            'data': data
        }