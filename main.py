#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主程序 - AI搞笑短視頻生成器
"""

import os
import json
import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, os.path.dirname(__file__))

from generate_single import generate_video

def show_menu():
    """
    顯示主菜單
    """
    print("\n" + "="*50)
    print("  🎬 AI搞笑短視頻生成器")
    print("="*50)
    print("\n選擇功能:")
    print("  1. 生成單個視頻")
    print("  2. 設置日更自動化")
    print("  3. 檢查配置")
    print("  4. 清空臨時文件")
    print("  5. 退出")
    print("\n" + "="*50)

def check_config():
    """
    檢查配置
    """
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        
        print("\n✓ 配置文件有效")
        print("\n當前設置:")
        print(f"  - 視頻長度: {config['settings']['video_length_seconds']}秒")
        print(f"  - 視頻分辨率: {config['settings']['video_width']}x{config['settings']['video_height']}")
        print(f"  - 輸出位置: {config['output_paths']['videos']}")
        print(f"  - 幽默主題: {len(config['content']['humor_topics'])}個")
        
        # 檢查API密鑰
        print("\n檢查API密鑰:")
        hf_key = config['api_keys']['huggingface_api']
        print(f"  - Hugging Face: {'✓ 已設置' if hf_key != 'YOUR_HUGGINGFACE_API_KEY' else '✗ 未設置'}")
        
        pexels_key = config['api_keys']['pexels_api']
        print(f"  - Pexels: {'✓ 已設置' if pexels_key != 'YOUR_PEXELS_API_KEY' else '✗ 未設置'}")
    
    except Exception as e:
        print(f"✗ 配置檢查失敗: {e}")

def setup_scheduler():
    """
    設置日更自動化
    """
    print("\n設置日更自動化...")
    print("\n可選選項:")
    print("  1. 每天 09:00 自動生成")
    print("  2. 每天 12:00 自動生成")
    print("  3. 每天 18:00 自動生成")
    print("  4. 每 30 分鐘生成一次")
    print("  5. 自定義時間")
    
    choice = input("\n請選擇 (1-5): ").strip()
    
    if choice == "1":
        print("\n已設置: 每天 09:00 自動生成")
        print("運行命令: python scheduler.py")
    elif choice in ["2", "3", "4"]:
        print("\n已設置自動化任務")
        print("運行命令: python scheduler.py")
    else:
        print("\n請編輯 scheduler.py 自定義時間")

def clear_temp_files():
    """
    清空臨時文件
    """
    try:
        temp_dir = "output/temp"
        if os.path.exists(temp_dir):
            for file in os.listdir(temp_dir):
                os.remove(os.path.join(temp_dir, file))
            print(f"✓ 已清空臨時文件: {temp_dir}")
        else:
            print("✗ 臨時目錄不存在")
    except Exception as e:
        print(f"✗ 清空失敗: {e}")

def main():
    """
    主程序
    """
    while True:
        show_menu()
        choice = input("\n請選擇 (1-5): ").strip()
        
        if choice == "1":
            generate_video()
        elif choice == "2":
            setup_scheduler()
        elif choice == "3":
            check_config()
        elif choice == "4":
            clear_temp_files()
        elif choice == "5":
            print("\n👋 謝謝使用! 祝你的短視頻頻道大火!")
            break
        else:
            print("\n✗ 無效選擇")
        
        input("\n按Enter鍵繼續...")

if __name__ == "__main__":
    main()
