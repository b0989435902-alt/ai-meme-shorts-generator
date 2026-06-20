#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
單個視頻生成腳本 - 快速生成一個搞笑短視頻
"""

import os
import json
import sys
from pathlib import Path

# 添加模塊路徑
sys.path.insert(0, os.path.dirname(__file__))

from modules import (
    DialogueGenerator,
    ImageDownloader,
    TTSGenerator,
    VideoComposer
)

def load_config():
    """
    加載配置文件
    """
    try:
        with open('config.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("錯誤: 找不到config.json")
        return None

def generate_video():
    """
    生成單個視頻
    """
    print("🎬 開始生成搞笑短視頻...")
    
    # 加載配置
    config = load_config()
    if not config:
        return False
    
    # 建立輸出目錄
    for path in config['output_paths'].values():
        Path(path).mkdir(parents=True, exist_ok=True)
    
    print("\n📝 步驟1: 生成對話...")
    dialogue_gen = DialogueGenerator(config['api_keys']['huggingface_api'])
    dialogue = dialogue_gen.generate_dialogue()
    print(f"✓ 對話: {dialogue[:100]}...")
    
    print("\n🖼️  步驟2: 下載圖片...")
    image_downloader = ImageDownloader(
        config['api_keys']['pexels_api'],
        config['api_keys']['pixabay_api']
    )
    image_path = image_downloader.download_image()
    if not image_path:
        print("✗ 圖片下載失敗")
        return False
    print(f"✓ 圖片已下載: {image_path}")
    
    print("\n🔊 步驟3: 生成語音...")
    tts_gen = TTSGenerator()
    audio_path = tts_gen.generate_speech(dialogue)
    if audio_path:
        print(f"✓ 語音已生成: {audio_path}")
    else:
        print("⚠ 語音生成失敗，視頻將無聲")
        audio_path = None
    
    print("\n🎞️  步驟4: 合成視頻...")
    video_composer = VideoComposer(
        width=config['settings']['video_width'],
        height=config['settings']['video_height'],
        fps=config['settings']['fps']
    )
    
    video_path = video_composer.compose_video(
        image_path,
        dialogue,
        audio_path,
        config['output_paths']['videos']
    )
    
    if not video_path:
        print("✗ 視頻合成失敗")
        return False
    
    print(f"\n✅ 視頻已生成: {video_path}")
    print(f"\n📤 下一步:")
    print(f"   1. 檢查視頻: {video_path}")
    print(f"   2. 可手動上傳到YouTube Shorts或TikTok")
    print(f"   3. 設置日更: 運行 'python scheduler.py'")
    
    return True

if __name__ == "__main__":
    success = generate_video()
    sys.exit(0 if success else 1)
