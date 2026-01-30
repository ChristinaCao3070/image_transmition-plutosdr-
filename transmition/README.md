# PlutoSDR 音频发射程序

## 项目概述

这是一个基于PlutoSDR的音频发射程序，使用QAM16调制方式发射音频文件。程序支持多种连接方式，可灵活配置载波频率、发射带宽和采样率。

## 项目结构

项目采用模块化设计，便于维护和在其他项目中复用：

```
plutosdr_test/
├── tx.py                    # 主程序入口
├── utils/                   # 工具模块
│   ├── __init__.py
│   ├── crc_utils.py         # CRC校验功能
│   └── param_validator.py   # 参数验证功能
├── protocol/                # 协议模块
│   ├── __init__.py
│   └── frame_protocol.py    # 帧协议处理
├── modulation/              # 调制模块
│   ├── __init__.py
│   └── qam_modulation.py    # QAM16调制功能
├── pluto/                   # PlutoSDR控制模块
│   ├── __init__.py
│   └── pluto_controller.py  # PlutoSDR设备控制
├── requirements.txt         # 依赖包列表
├── setup.py                 # 安装脚本
└── README.md                # 项目说明文档
```

## 模块说明

### utils模块

- **crc_utils.py**：提供CRC16校验功能，用于数据完整性检查
- **param_validator.py**：验证输入参数的合法性，确保参数在有效范围内

### protocol模块

- **frame_protocol.py**：实现自定义帧协议，包括：
  - 帧结构定义（同步头、帧类型、总帧数、当前帧数、数据长度、数据、CRC校验）
  - 文件分块功能
  - 帧创建和解析功能

### modulation模块

- **qam_modulation.py**：实现QAM16调制和解调功能
  - 将字节数据转换为QAM16复数符号
  - 支持将复数符号解调回字节数据（预留功能）

### pluto模块

- **pluto_controller.py**：控制PlutoSDR设备
  - 初始化设备连接（IP、USB、COM）
  - 配置发射参数（频率、带宽、采样率）
  - 发送帧数据
  - 关闭设备连接

## 安装依赖

```bash
pip install -r requirements.txt
```

## 使用方法

### 命令格式

```bash
tx.py -way=[<ip|usb|com>] -address=[<地址>] -freq=[<载波频率>] -bw=[<发射带宽>] -sample_rate=[<采样率>] -file=[<文件路径>]
```

### 参数说明

| 参数 | 说明 | 取值范围 | 示例 |
|------|------|----------|------|
| `-way` | 连接方式 | `ip`、`usb`、`com` | `-way=ip` |
| `-address` | 设备地址 | IP地址、USB地址或COM端口 | `-address=192.168.2.1` |
| `-freq` | 载波频率 | 70MHz - 6GHz | `-freq=433000000` |
| `-bw` | 发射带宽 | 2MHz - 16MHz | `-bw=5000000` |
| `-sample_rate` | 采样率 | 2MSPS - 16MSPS | `-sample_rate=4000000` |
| `-file` | 音频文件路径 | 绝对路径或相对路径 | `-file="C:\audio\test.wav"` |

### 使用示例

```bash
# IP连接方式
tx.py -way=ip -address=192.168.2.1 -freq=433000000 -bw=5000000 -sample_rate=4000000 -file="test.wav"

# USB连接方式
tx.py -way=usb -address=usb: -freq=915000000 -bw=8000000 -sample_rate=8000000 -file="audio.wav"
```

## 在其他项目中调用

### 安装为Python包

```bash
pip install -e .
```

### 导入模块示例

```python
# 导入所需模块
from utils.crc_utils import calculate_crc16
from protocol.frame_protocol import FrameProtocol
from modulation.qam_modulation import qam16_modulate
from pluto.pluto_controller import initialize_pluto, configure_pluto, send_frames, close_pluto

# 使用帧协议
frame_protocol = FrameProtocol(max_data_size=4096)
frames = frame_protocol.split_file_to_frames("audio.wav")

# 使用QAM16调制
modulated_data = qam16_modulate(frames[0])

# 控制PlutoSDR
pluto = initialize_pluto("ip", "192.168.2.1")
pluto = configure_pluto(pluto, 433000000, 5000000, 4000000)
send_frames(pluto, frames, 4000000, qam16_modulate)
close_pluto(pluto)
```

## 帧协议说明

### 帧结构

| 字段 | 长度 | 说明 |
|------|------|------|
| 同步头 | 2字节 | `0xAA 0x55` |
| 帧类型 | 1字节 | `0x01`(数据帧)、`0x02`(结束帧) |
| 总帧数 | 2字节 | 发送的总帧数 |
| 当前帧数 | 2字节 | 当前发送的帧数(从0开始) |
| 数据长度 | 2字节 | 数据字段的长度 |
| 数据 | N字节 | 实际传输的数据(最大4096字节) |
| CRC16校验 | 2字节 | 对帧头+数据的CRC-16校验 |

### 帧类型

- `0x01`：数据帧，用于传输实际的音频数据
- `0x02`：结束帧，用于标记传输结束

## 注意事项

1. **法律合规**：使用PlutoSDR发射信号时，请遵守当地的无线电管理法规
2. **参数限制**：确保参数在规定范围内，避免损坏设备
3. **连接方式**：根据实际情况选择合适的连接方式
4. **发射功率**：默认使用较低的发射增益(-5dB)，可根据需要调整

## 许可证

MIT License