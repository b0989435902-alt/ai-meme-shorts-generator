#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
對話生成模塊 - 使用Hugging Face API生成搞笑對話
"""

import requests
import random
import json

class DialogueGenerator:
    def __init__(self, api_key):
        self.api_key = api_key
        self.model_url = "https://api-inference.huggingface.co/models/gpt2"
        self.headers = {"Authorization": f"Bearer {api_key}"}
        self.humor_prompts = [
            "一個關於職場的搞笑對話：",
            "寫一個戀愛中的尷尬時刻對話：",
            "創作一個健身房裡發生的搞笑事件：",
            "編一個技術宅的搞笑對話：",
            "寫一個餐廳服務員和客人的搞笑對話：",
            "創作一個朋友間的搞笑對話：",
            "編一個面試官和應聘者的搞笑對話：",
            "寫一個家庭成員間的搞笑對話："
        ]
    
    def generate_dialogue(self):
        """
        生成搞笑對話
        """
        try:
            prompt = random.choice(self.humor_prompts)
            
            payload = {
                "inputs": prompt,
                "parameters": {
                    "max_length": 200,
                    "temperature": 0.8,
                    "top_p": 0.95
                }
            }
            
            response = requests.post(
                self.model_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    text = result[0].get('generated_text', '')
                    dialogue = self._clean_dialogue(text)
                    return dialogue
            
            # 備用本地對話（如API失敗）
            return self._get_fallback_dialogue()
            
        except Exception as e:
            print(f"對話生成錯誤: {e}")
            return self._get_fallback_dialogue()
    
    def _clean_dialogue(self, text):
        """
        清理和格式化對話
        """
        # 移除多餘空格和特殊字符
        text = text.strip()
        if len(text) > 300:
            text = text[:300] + "..."
        return text
    
    def _get_fallback_dialogue(self):
        """
        當API失敗時，返回預設搞笑對話
        """
        fallback_dialogues = [
            "A: 你在做什麼？\nB: 我在假裝工作。\nA: 效果如何？\nB: 太好了，連我自己都信了！",
            "老闆: 為什麼又遲到了？\n員工: 我在後照鏡裡看到你的車了，所以我開得更慢。",
            "A: 你的新工作怎麼樣？\nB: 很好，每天都是不同的挑戰。\nA: 那很棒啊。\nB: 是啊，每天都在挑戰我的耐心。",
            "醫生: 你需要運動。\n患者: 好的，我昨天從沙發走到廚房又回來了。\n醫生: 那很好。\n患者: 來回走了5次。",
            "A: 你怎麼減肥的？\nB: 我用了一個新方法。\nA: 什麼方法？\nB: 把眼鏡摘下來，現在看不清食物有多油膩了。"
        ]
        return random.choice(fallback_dialogues)

if __name__ == "__main__":
    # 測試
    gen = DialogueGenerator("test_key")
    print(gen.generate_dialogue())
