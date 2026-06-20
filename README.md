# AI Meme Shorts Generator 🎬😂

自動生成搞笑短視頻的完整系統 - 從AI對話到視頻上傳，全自動化！

## 功能特性

✅ **AI搞笑對話生成** - 使用免費API生成隨機搞笑場景  
✅ **迷因圖片配對** - 自動從網路下載相關迷因圖片  
✅ **混合型視頻** - 文字對話 + 迷因圖片  
✅ **自動文字轉語音** - 免費TTS生成配音  
✅ **視頻合成** - 自動生成MP4短視頻  
✅ **日更自動化** - 可設置定時發佈  

## 系統架構

```
1. 生成搞笑對話 (Hugging Face API - 免費)
   ↓
2. 下載迷因圖片 (Pexels/Pixabay - 免費)
   ↓
3. 生成語音 (Google TTS - 免費)
   ↓
4. 合成視頻 (FFmpeg)
   ↓
5. 自動上傳 (YouTube Shorts/TikTok)
```

## 安裝指南

### 1. 克隆倉庫
```bash
git clone https://github.com/b0989435902-alt/ai-meme-shorts-generator.git
cd ai-meme-shorts-generator
```

### 2. 安裝依賴
```bash
pip install -r requirements.txt
```

### 3. 配置 API 密鑰
編輯 `config.json`：
```json
{
  "huggingface_api": "你的HF API密鑰(免費)",
  "pexels_api": "你的Pexels API密鑰(免費)",
  "youtube_enabled": false,
  "tiktok_enabled": false
}
```

### 4. 運行系統
```bash
python main.py
```

## 快速開始

### 一次生成一個視頻
```bash
python generate_single.py
```

### 設置日更自動化
編輯 `scheduler.py` 中的時間，然後：
```bash
python scheduler.py
```

## 免費 API 獲取

| API | 用途 | 免費額度 | 獲取方式 |
|-----|------|--------|--------|
| Hugging Face | 對話生成 | 無限 | https://huggingface.co/settings/tokens |
| Pexels | 圖片下載 | 無限 | https://www.pexels.com/api/ |
| Pixabay | 圖片下載 | 無限 | https://pixabay.com/api/ |
| Google TTS | 文字轉語音 | 無限 | 內置，無需密鑰 |

## 文件結構

```
ai-meme-shorts-generator/
├── main.py                 # 主程序入口
├── generate_single.py      # 單個視頻生成
├── scheduler.py            # 日更調度器
├── config.json             # 配置文件
├── requirements.txt        # 依賴列表
├── modules/
│   ├── dialogue_generator.py    # 對話生成
│   ├── image_downloader.py      # 圖片下載
│   ├── tts_generator.py         # 語音生成
│   ├── video_composer.py        # 視頻合成
│   └── uploader.py              # 上傳模塊
├── output/
│   ├── videos/             # 生成的視頻
│   ├── images/             # 下載的圖片
│   └── audio/              # 生成的語音
└── README.md
```

## 故障排除

**問題：缺少FFmpeg**
```bash
# Windows
choco install ffmpeg

# Mac
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

**問題：API速率限制**
- 使用免費額度時，建議間隔5分鐘生成一個視頻
- 編輯 `config.json` 的 `delay_minutes` 參數

## 預期效果

- 生成視頻時長：15-60秒
- 視頻格式：MP4 (1080x1920 竪屏)
- 文件大小：20-50MB
- 生成時間：2-5分鐘/個

## 注意事項

⚠️ **YouTube政策**
- 必須在視頻描述中註明「本視頻由AI協助生成」
- 新頻道需4000小時觀看才能獲利

⚠️ **成本**
- 系統主要使用免費API
- 建議每月檢查API用量
- 如超出免費額度，會產生費用

## 支持的平台

- ✅ YouTube Shorts（需手動上傳或用API密鑰自動化）
- ✅ TikTok（需手動上傳或用API密鑰自動化）
- ✅ Instagram Reels（可導出MP4手動上傳）

## 進階功能

- 批量生成（一次生成10+個視頻）
- 自定義對話主題
- 字幕自動生成
- 音樂背景添加

## 許可證

MIT License - 可自由使用和修改

## 社區支持

有問題？提交Issue或Discussion！

---

**開始賺錢吧！🚀**
