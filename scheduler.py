#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日更調度器 - 自動定時生成和上傳視頻
"""

import os
import sys
import json
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler

sys.path.insert(0, os.path.dirname(__file__))

from generate_single import generate_video

def scheduled_task():
    """
    定時任務 - 生成視頻
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[{timestamp}] 開始自動生成視頻...")
    
    success = generate_video()
    
    if success:
        print(f"[{timestamp}] ✓ 視頻已生成完成")
    else:
        print(f"[{timestamp}] ✗ 視頻生成失敗")

def start_scheduler():
    """
    啟動調度器
    """
    scheduler = BackgroundScheduler()
    
    # 配置定時任務
    # 例如: 每天09:00, 12:00, 18:00各生成一次
    
    scheduler.add_job(
        scheduled_task,
        'cron',
        hour=9,
        minute=0,
        id='generate_morning'
    )
    
    scheduler.add_job(
        scheduled_task,
        'cron',
        hour=12,
        minute=0,
        id='generate_noon'
    )
    
    scheduler.add_job(
        scheduled_task,
        'cron',
        hour=18,
        minute=0,
        id='generate_evening'
    )
    
    scheduler.start()
    
    print("\n✓ 日更調度器已啟動")
    print("\n定時任務:")
    print("  - 每天 09:00 生成視頻")
    print("  - 每天 12:00 生成視頻")
    print("  - 每天 18:00 生成視頻")
    print("\n按 Ctrl+C 停止調度器...\n")
    
    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("\n\n調度器已停止")
        scheduler.shutdown()

if __name__ == "__main__":
    start_scheduler()
