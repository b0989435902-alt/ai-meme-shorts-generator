#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
圖片下載模塊 - 從Pexels和Pixabay下載相關迷因圖片
"""

import requests
import os
import random
from pathlib import Path

class ImageDownloader:
    def __init__(self, pexels_key=None, pixabay_key=None):
        self.pexels_key = pexels_key
        self.pixabay_key = pixabay_key
        self.pexels_url = "https://api.pexels.com/v1/search"
        self.pixabay_url = "https://pixabay.com/api/"
        self.search_queries = [
            "funny", "meme", "laugh", "silly", "humor",
            "office", "computer", "work", "fail", "confused"
        ]
    
    def download_image(self, query=None, output_path="output/images"):
        """
        下載相關圖片
        """
        if query is None:
            query = random.choice(self.search_queries)
        
        # 建立輸出目錄
        Path(output_path).mkdir(parents=True, exist_ok=True)
        
        # 先嘗試Pexels
        if self.pexels_key:
            image_url = self._download_from_pexels(query)
        else:
            # 如果沒有密鑰，使用備用圖片或本地生成
            image_url = self._get_fallback_image()
        
        if image_url:
            return self._save_image(image_url, output_path, query)
        
        return None
    
    def _download_from_pexels(self, query):
        """
        從Pexels下載圖片
        """
        try:
            headers = {"Authorization": self.pexels_key}
            params = {
                "query": query,
                "per_page": 15,
                "page": 1
            }
            
            response = requests.get(
                self.pexels_url,
                headers=headers,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('photos'):
                    photo = random.choice(data['photos'])
                    return photo['src']['large']
        
        except Exception as e:
            print(f"Pexels下載錯誤: {e}")
        
        return None
    
    def _download_from_pixabay(self, query):
        """
        從Pixabay下載圖片（備用）
        """
        try:
            params = {
                "key": self.pixabay_key,
                "q": query,
                "per_page": 15,
                "image_type": "photo"
            }
            
            response = requests.get(
                self.pixabay_url,
                params=params,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get('hits'):
                    image = random.choice(data['hits'])
                    return image['webformatURL']
        
        except Exception as e:
            print(f"Pixabay下載錯誤: {e}")
        
        return None
    
    def _get_fallback_image(self):
        """
        備用圖片URL（來自免費來源）
        """
        fallback_images = [
            "https://images.unsplash.com/photo-1516321318423-f06f70d504f0?w=1080",
            "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=1080",
            "https://images.unsplash.com/photo-1506126613408-eca07ce68773?w=1080",
            "https://images.unsplash.com/photo-1533460639469-0ff4fbf0506d?w=1080",
            "https://images.unsplash.com/photo-1534528741775-53a8c3fbd6d0?w=1080"
        ]
        return random.choice(fallback_images)
    
    def _save_image(self, image_url, output_path, query):
        """
        保存圖片到本地
        """
        try:
            response = requests.get(image_url, timeout=10)
            if response.status_code == 200:
                filename = f"{query}_{random.randint(1000, 9999)}.jpg"
                filepath = os.path.join(output_path, filename)
                
                with open(filepath, 'wb') as f:
                    f.write(response.content)
                
                print(f"圖片已保存: {filepath}")
                return filepath
        
        except Exception as e:
            print(f"圖片保存錯誤: {e}")
        
        return None

if __name__ == "__main__":
    downloader = ImageDownloader()
    image_path = downloader.download_image()
    print(f"下載的圖片: {image_path}")
