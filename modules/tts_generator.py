#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文字轉語音模塊 - 使用Google TTS生成語音
"""

import os
import random
from pathlib import Path

class TTSGenerator:
    def __init__(self):
        try:
            from google.cloud import texttospeech
            self.client = texttospeech.TextToSpeechClient()
            self.use_google = True
        except ImportError:
            print("警告: google-cloud-texttospeech未安裝，使用備用TTS")
            self.use_google = False
    
    def generate_speech(self, text, output_path="output/audio", lang="zh-TW"):
        """
        將文字轉換為語音
        """
        Path(output_path).mkdir(parents=True, exist_ok=True)
        
        if self.use_google:
            return self._generate_with_google(text, output_path, lang)
        else:
            return self._generate_with_fallback(text, output_path)
    
    def _generate_with_google(self, text, output_path, lang):
        """
        使用Google Cloud TTS生成語音
        """
        try:
            from google.cloud import texttospeech
            
            input_text = texttospeech.SynthesisInput(text=text)
            voice = texttospeech.VoiceSelectionParams(
                language_code=lang,
                name=f"{lang}-Neural2-A"
            )
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.MP3
            )
            
            response = self.client.synthesize_speech(
                input=input_text,
                voice=voice,
                audio_config=audio_config
            )
            
            output_file = os.path.join(
                output_path,
                f"speech_{random.randint(10000, 99999)}.mp3"
            )
            
            with open(output_file, "wb") as out:
                out.write(response.audio_content)
            
            print(f"語音已生成: {output_file}")
            return output_file
        
        except Exception as e:
            print(f"Google TTS錯誤: {e}")
            return self._generate_with_fallback(text, output_path)
    
    def _generate_with_fallback(self, text, output_path):
        """
        備用TTS方案 - 使用pyttsx3
        """
        try:
            import pyttsx3
            
            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            
            output_file = os.path.join(
                output_path,
                f"speech_{random.randint(10000, 99999)}.mp3"
            )
            
            engine.save_to_file(text, output_file)
            engine.runAndWait()
            
            print(f"語音已生成（pyttsx3）: {output_file}")
            return output_file
        
        except Exception as e:
            print(f"備用TTS錯誤: {e}")
            # 返回None，視頻生成時使用無聲軌道
            return None

if __name__ == "__main__":
    gen = TTSGenerator()
    audio_file = gen.generate_speech("你好，這是一個搞笑視頻")
    print(f"生成的語音: {audio_file}")
