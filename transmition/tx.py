#!/usr/bin/env python3
"""
PlutoSDR 音频发射程序
使用QAM16调制发射音频文件
命令格式:tx.py -address=[<ip|usb>] -freq=[<载波频率>] -bw=[<发射带宽>] -sample_rate=[<采样率>] -file='<文件路径>'
其中：
  - ip格式:ip:192.168.2.2
  - usb格式:usb:1.75.3-file=[<文件路径>]
"""
import argparse
import sys
import os
# 添加当前目录到Python路径，确保可以正确导入模块
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.param_validator import validate_parameters
from protocol.frame_protocol import FrameProtocol
from modulation.qam_modulation import qam16_modulate
from pluto.pluto_controller import initialize_pluto, configure_pluto, send_frames, close_pluto

import logging 
import traceback
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("tx.log", encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(description='PlutoSDR音频发射程序')
    parser.add_argument('-address', required=True, help='PlutoSDR地址 (ip:<ip>|usb:<id>)')
    parser.add_argument('-freq', required=True, type=int, help='载波频率 (70MHz-6GHz)')
    parser.add_argument('-bw', required=True, type=int, help='发射带宽 (2MHz-16MHz)')
    parser.add_argument('-sample_rate', required=True, type=int, help='采样率 (2MSPS-16MSPS)')
    parser.add_argument('-file', required=True, help='音频文件路径')
    
    return parser.parse_args()


def main():
    """主函数"""
    # 解析命令行参数
    args = parse_arguments()
    
    # 验证参数
    is_valid, message = validate_parameters(args)
    if not is_valid:
        print(f"参数错误: {message}")
        return 1
    
    pluto = None
    
    try:
        if ":" in args.address:
            way, address = args.address.split(":", 1)
        else:
            raise ValueError("地址格式错误,应为ip:<ip>或usb:<id>")
            return 1
        # 初始化并配置PlutoSDR
        pluto = initialize_pluto(way, address)
        configure_pluto(pluto, args.freq, args.bw, args.sample_rate)
        
        # 分割文件为帧
        frame_protocol = FrameProtocol(max_data_size=4096)
        frames = frame_protocol.split_file_to_frames(args.file)
        
        # 发送数据
        send_frames(pluto, frames, args.sample_rate, qam16_modulate)
        
        return 0
        
    except Exception as e:
        error_msg = f"程序运行失败: {str(e)}"
        print(error_msg)
        logger.error(error_msg)
        logger.error(f"错误类型: {type(e).__name__}")
        logger.error(f"堆栈信息: {traceback.format_exc()}")
        return 1
    finally:
        # 关闭PlutoSDR连接
        close_pluto(pluto)


if __name__ == "__main__":
    sys.exit(main())