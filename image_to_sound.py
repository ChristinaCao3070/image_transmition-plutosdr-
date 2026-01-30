#!/usr/bin/env python3
"""
图像转音频命令行工具
将PNG、JPG、JPEG格式的图像转换为WAV音频文件
"""

import argparse
from PIL import Image
import wave
import struct
import os

def image_to_audio(image_path, output_path, sample_rate=44100, duration=5.0):
    """
    将图像转换为音频文件
    
    参数:
        image_path: 输入图像路径
        output_path: 输出音频路径
        sample_rate: 采样率 (默认44100 Hz)
        duration: 音频时长 (默认5秒)
    """
    # 打开并处理图像
    print(f"正在处理图像: {image_path}")
    with Image.open(image_path) as img:
        # 转换为灰度图
        img_gray = img.convert('L')
        width, height = img_gray.size
        print(f"图像尺寸: {width}x{height}")
        
        # 获取像素数据
        pixels = list(img_gray.getdata())
        
        # 计算每像素对应的音频样本数
        total_samples = int(sample_rate * duration)
        pixels_per_sample = len(pixels) / total_samples
        
        # 生成音频数据
        print(f"正在生成音频数据，采样率: {sample_rate} Hz，时长: {duration} 秒")
        audio_data = []
        for i in range(total_samples):
            # 计算当前样本对应的像素位置
            pixel_idx = int(i * pixels_per_sample)
            if pixel_idx >= len(pixels):
                pixel_idx = len(pixels) - 1
            
            # 获取像素值 (0-255)
            pixel_value = pixels[pixel_idx]
            
            # 将像素值映射到音频振幅 (-32767 到 32767)
            amplitude = int((pixel_value / 255.0 - 0.5) * 65534)
            audio_data.append(amplitude)
    
    # 写入WAV文件
    print(f"正在写入WAV文件: {output_path}")
    with wave.open(output_path, 'w') as wav_file:
        # 设置WAV文件参数
        nchannels = 1  # 单声道
        sampwidth = 2  # 2字节（16位）
        framerate = sample_rate
        nframes = total_samples
        comptype = 'NONE'
        compname = 'not compressed'
        
        wav_file.setparams((nchannels, sampwidth, framerate, nframes, comptype, compname))
        
        # 写入音频数据
        for sample in audio_data:
            wav_file.writeframes(struct.pack('h', sample))
    
    print(f"转换完成! 输出文件: {output_path}")

def main():
    parser = argparse.ArgumentParser(description='将图像转换为音频文件')
    parser.add_argument('input', help='输入图像文件路径 (支持PNG, JPG, JPEG)')
    parser.add_argument('-o', '--output', help='输出音频文件路径 (默认: 输入文件名.wav)')
    parser.add_argument('-s', '--sample-rate', type=int, default=44100, help='采样率 (默认: 44100 Hz)')
    parser.add_argument('-d', '--duration', type=float, default=5.0, help='音频时长 (默认: 5秒)')
    
    args = parser.parse_args()
    
    # 检查输入文件格式
    input_ext = os.path.splitext(args.input)[1].lower()
    if input_ext not in ['.png', '.jpg', '.jpeg']:
        print("错误: 仅支持PNG、JPG、JPEG格式的图像")
        return 1
    
    # 设置输出文件路径
    if args.output:
        output_path = args.output
    else:
        input_name = os.path.splitext(os.path.basename(args.input))[0]
        output_path = f"{input_name}.wav"
    
    # 执行转换
    try:
        image_to_audio(args.input, output_path, args.sample_rate, args.duration)
        return 0
    except Exception as e:
        print(f"转换失败: {str(e)}")
        return 1

if __name__ == "__main__":
    exit(main())