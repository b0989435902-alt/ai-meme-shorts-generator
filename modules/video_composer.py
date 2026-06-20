#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
視頻合成模塊 - 整合圖片、文字和語音生成MP4視頻
"""

import os
from pathlib import Path
import subprocess
import random
from PIL import Image, ImageDraw, ImageFont

class VideoComposer:
    def __init__(self, width=1080, height=1920, fps=30):
        self.width = width
        self.height = height
        self.fps = fps
        self.temp_dir = "output/temp"
        Path(self.temp_dir).mkdir(parents=True, exist_ok=True)
    
    def compose_video(self, image_path, dialogue_text, audio_path=None, output_path="output/videos"):
        """
        合成視頻：圖片 + 文字 + 語音
        """
        Path(output_path).mkdir(parents=True, exist_ok=True)
        
        # 步驟1: 準備圖片（添加文字）
        processed_image = self._add_text_to_image(image_path, dialogue_text)
        
        # 步驟2: 使用FFmpeg創建視頻
        output_file = os.path.join(
            output_path,
            f"meme_{random.randint(100000, 999999)}.mp4"
        )
        
        # 步驟3: 組合音頻
        if audio_path and os.path.exists(audio_path):
            self._create_video_with_audio(
                processed_image,
                audio_path,
                output_file
            )
        else:
            self._create_video_without_audio(processed_image, output_file)
        
        return output_file
    
    def _add_text_to_image(self, image_path, text, output_path=None):
        """
        在圖片上添加文字
        """
        try:
            # 打開圖片
            img = Image.open(image_path)
            
            # 調整圖片大小以適應視頻尺寸
            img = img.resize((self.width, self.height), Image.Resampling.LANCZOS)
            
            # 創建繪圖對象
            draw = ImageDraw.Draw(img)
            
            # 嘗試使用自定義字體
            try:
                font_size = 40
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
            except:
                font = ImageFont.load_default()
            
            # 添加半透明背景
            background_box = (50, self.height - 250, self.width - 50, self.height - 50)
            overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
            overlay_draw = ImageDraw.Draw(overlay)
            overlay_draw.rectangle(background_box, fill=(0, 0, 0, 180))
            
            img = Image.alpha_composite(img.convert('RGBA'), overlay).convert('RGB')
            draw = ImageDraw.Draw(img)
            
            # 添加文字
            text_color = (255, 255, 255)  # 白色
            lines = text.split('\n')
            y_offset = self.height - 220
            
            for line in lines:
                draw.text((70, y_offset), line, font=font, fill=text_color)
                y_offset += 50
            
            # 保存處理後的圖片
            if output_path is None:
                output_path = os.path.join(
                    self.temp_dir,
                    f"image_with_text_{random.randint(10000, 99999)}.png"
                )
            
            img.save(output_path)
            return output_path
        
        except Exception as e:
            print(f"添加文字錯誤: {e}")
            return image_path
    
    def _create_video_without_audio(self, image_path, output_file, duration=30):
        """
        使用FFmpeg創建靜止圖片視頻（無聲）
        """
        try:
            cmd = [
                'ffmpeg',
                '-loop', '1',
                '-i', image_path,
                '-c:v', 'libx264',
                '-t', str(duration),
                '-pix_fmt', 'yuv420p',
                '-vf', f'scale={self.width}:{self.height}',
                '-y',
                output_file
            ]
            
            subprocess.run(cmd, capture_output=True, check=True)
            print(f"視頻已創建: {output_file}")
        
        except FileNotFoundError:
            print("錯誤: FFmpeg未安裝。請安裝FFmpeg: https://ffmpeg.org/download.html")
        except Exception as e:
            print(f"視頻創建錯誤: {e}")
    
    def _create_video_with_audio(self, image_path, audio_path, output_file):
        """
        使用FFmpeg創建視頻並添加音頻
        """
        try:
            cmd = [
                'ffmpeg',
                '-loop', '1',
                '-i', image_path,
                '-i', audio_path,
                '-c:v', 'libx264',
                '-c:a', 'aac',
                '-shortest',
                '-pix_fmt', 'yuv420p',
                '-vf', f'scale={self.width}:{self.height}',
                '-y',
                output_file
            ]
            
            subprocess.run(cmd, capture_output=True, check=True)
            print(f"視頻已創建（含音頻）: {output_file}")
        
        except FileNotFoundError:
            print("錯誤: FFmpeg未安裝")
            self._create_video_without_audio(image_path, output_file)
        except Exception as e:
            print(f"視頻合成錯誤: {e}")

if __name__ == "__main__":
    composer = VideoComposer()
    # 測試代碼
    print("視頻合成模塊已就緒")
