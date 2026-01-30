#!/usr/bin/env python3
"""
PlutoSDR 音频发射程序包
用于将音频文件通过PlutoSDR发射出去，支持QAM16调制
"""

__version__ = "0.1.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"
__description__ = "PlutoSDR音频发射程序，支持QAM16调制"

# 导出主要功能
try:
    from .tx import main
    from .utils.crc_utils import calculate_crc16
    from .utils.param_validator import validate_parameters
    from .protocol.frame_protocol import FrameProtocol
    from .modulation.qam_modulation import qam16_modulate, qam16_demodulate
    from .pluto.pluto_controller import initialize_pluto, configure_pluto, send_frames, close_pluto
    
    __all__ = [
        'main',
        'calculate_crc16',
        'validate_parameters',
        'FrameProtocol',
        'qam16_modulate',
        'qam16_demodulate',
        'initialize_pluto',
        'configure_pluto',
        'send_frames',
        'close_pluto'
    ]
except ImportError:
    # 导入失败时的处理
    pass