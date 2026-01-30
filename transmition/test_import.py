#!/usr/bin/env python3
"""
导入测试脚本
用于验证所有模块是否可以正确导入
"""

import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("开始测试模块导入...")

# 测试导入各个模块
try:
    from utils.crc_utils import calculate_crc16
    print("✓ 成功导入 utils.crc_utils")
except Exception as e:
    print(f"✗ 导入 utils.crc_utils 失败: {str(e)}")

try:
    from utils.param_validator import validate_parameters
    print("✓ 成功导入 utils.param_validator")
except Exception as e:
    print(f"✗ 导入 utils.param_validator 失败: {str(e)}")

try:
    from protocol.frame_protocol import FrameProtocol
    print("✓ 成功导入 protocol.frame_protocol")
except Exception as e:
    print(f"✗ 导入 protocol.frame_protocol 失败: {str(e)}")

try:
    from modulation.qam_modulation import qam16_modulate
    print("✓ 成功导入 modulation.qam_modulation")
except Exception as e:
    print(f"✗ 导入 modulation.qam_modulation 失败: {str(e)}")

try:
    from pluto.pluto_controller import initialize_pluto, configure_pluto, send_frames, close_pluto
    print("✓ 成功导入 pluto.pluto_controller")
except Exception as e:
    print(f"✗ 导入 pluto.pluto_controller 失败: {str(e)}")

try:
    import argparse
    import numpy as np
    import crcmod
    import adi
    print("✓ 成功导入所有第三方依赖")
except Exception as e:
    print(f"✗ 导入第三方依赖失败: {str(e)}")

print("导入测试完成!")