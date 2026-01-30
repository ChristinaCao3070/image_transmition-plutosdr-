# PlutoSDR 音频发射程序 - 打包指南

本文档详细说明如何将PlutoSDR音频发射程序打包为可分发的Python包。

## 项目结构

确保项目具有以下结构：

```
transmition/
├── __init__.py          # 主包初始化文件
├── tx.py                # 主程序入口
├── utils/               # 工具模块
│   ├── __init__.py
│   ├── crc_utils.py
│   └── param_validator.py
├── protocol/            # 协议模块
│   ├── __init__.py
│   └── frame_protocol.py
├── modulation/          # 调制模块
│   ├── __init__.py
│   └── qam_modulation.py
├── pluto/               # PlutoSDR控制模块
│   ├── __init__.py
│   └── pluto_controller.py
├── README.md            # 项目说明文档
├── requirements.txt     # 依赖包列表
├── setup.py             # 安装脚本
└── MANIFEST.in          # 包包含文件清单
```

## 打包准备

### 1. 安装打包工具

确保已安装必要的打包工具：

```bash
pip install setuptools wheel twine
```

### 2. 检查setup.py配置

确保`setup.py`文件配置正确：

```python
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="plutosdr_tx",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="PlutoSDR音频发射程序，支持QAM16调制",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/plutosdr_tx",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[
        "numpy>=1.20.0",
        "pyadi-iio>=0.0.15",
        "crcmod>=1.7",
    ],
    entry_points={
        'console_scripts': [
            'plutosdr_tx=transmition.tx:main',
        ],
    },
)
```

### 3. 检查MANIFEST.in文件

确保`MANIFEST.in`文件包含所有需要打包的非代码文件：

```
# 包含README文件
include README.md

# 包含依赖文件
include requirements.txt

# 不包含测试文件
prune test_*.py

# 不包含日志文件
prune *.log

# 不包含Python缓存文件
prune __pycache__/

# 不包含音频和图像文件
prune *.mp3
prune *.wav
prune *.png
```

## 生成分发包

### 1. 生成源分发包

执行以下命令生成源分发包（.tar.gz格式）：

```bash
cd h:\Plutosdr_test\transmition
python setup.py sdist
```

### 2. 生成二进制分发包

执行以下命令生成二进制分发包（.whl格式）：

```bash
cd h:\Plutosdr_test\transmition
python setup.py bdist_wheel
```

### 3. 生成的包文件

生成的分发包将位于以下目录：
- 源分发包：`dist/plutosdr_tx-0.1.0.tar.gz`
- 二进制分发包：`dist/plutosdr_tx-0.1.0-py3-none-any.whl`

## 安装分发包

### 1. 从本地安装

使用pip从本地安装分发包：

```bash
# 安装源分发包
pip install dist/plutosdr_tx-0.1.0.tar.gz

# 或安装二进制分发包
pip install dist/plutosdr_tx-0.1.0-py3-none-any.whl
```

### 2. 从PyPI安装（可选）

如果您将包发布到PyPI，可以通过以下命令安装：

```bash
pip install plutosdr_tx
```

## 使用安装后的包

### 1. 作为命令行工具使用

安装后，可以直接使用命令行工具：

```bash
plutosdr_tx -address='ip:192.168.2.2' -freq=433000000 -bw=5000000 -sample_rate=4000000 -file='img.wav'
```

### 2. 在Python代码中使用

可以在Python代码中导入和使用包中的功能：

```python
import transmition
from transmition import FrameProtocol, qam16_modulate, initialize_pluto

# 使用示例
frame_protocol = FrameProtocol(max_data_size=4096)
frames = frame_protocol.split_file_to_frames("audio.wav")
modulated_data = qam16_modulate(frames[0])
```

## 发布到PyPI（可选）

### 1. 注册PyPI账号

如果您还没有PyPI账号，可以在[PyPI官网](https://pypi.org/)注册。

### 2. 上传包到PyPI

使用twine工具上传包到PyPI：

```bash
pip install twine
python -m twine upload dist/*
```

输入您的PyPI账号和密码，等待上传完成。

## 更新版本

当需要更新包版本时，执行以下步骤：

1. 修改`setup.py`中的`version`参数
2. 修改`__init__.py`中的`__version__`变量
3. 重新生成分发包
4. 上传新版本到PyPI

## 注意事项

1. **依赖版本**：确保`setup.py`中的`install_requires`列出了所有必要的依赖及其版本范围
2. **兼容性**：确保包兼容不同的Python版本
3. **文档**：保持`README.md`和其他文档的更新
4. **测试**：在发布前进行充分的测试

## 故障排除

### 1. 导入错误

如果安装后出现导入错误，确保：
- 包已正确安装
- Python路径配置正确
- 所有依赖已安装

### 2. 命令行工具不可用

如果安装后无法使用命令行工具，确保：
- `setup.py`中的`entry_points`配置正确
- 安装时没有出现错误
- 命令行工具所在目录已添加到系统路径

### 3. 包未包含所有文件

如果包未包含所有必要的文件，检查：
- `MANIFEST.in`文件配置正确
- 所有必要的文件都存在于项目目录中

## 总结

通过以上步骤，您可以将PlutoSDR音频发射程序打包为可分发的Python包，方便在其他项目中使用或分享给他人。
