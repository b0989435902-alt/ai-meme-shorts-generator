# 安裝和使用指南

## 前置要求

- Python 3.8+
- FFmpeg
- 免費API密鑰

---

## 第1步: 安裝Python依賴

### Windows
```bash
pip install -r requirements.txt
```

### Mac/Linux
```bash
pip3 install -r requirements.txt
```

---

## 第2步: 安裝FFmpeg

### Windows
使用Chocolatey:
```bash
choco install ffmpeg
```

或手動下載: https://ffmpeg.org/download.html

### Mac
```bash
brew install ffmpeg
```

### Linux
```bash
sudo apt-get install ffmpeg
```

---

## 第3步: 獲取免費API密鑰

### Hugging Face (文本生成)
1. 訪問 https://huggingface.co/settings/tokens
2. 創建新token
3. 複製到 `config.json` 中的 `huggingface_api`

### Pexels (圖片下載)
1. 訪問 https://www.pexels.com/api/
2. 申請API密鑰（免費）
3. 複製到 `config.json` 中的 `pexels_api`

### Pixabay (圖片下載 - 備用)
1. 訪問 https://pixabay.com/api/
2. 申請API密鑰（免費）
3. 複製到 `config.json` 中的 `pixabay_api`

---

## 第4步: 編輯配置文件

編輯 `config.json`:
```json
{
  "api_keys": {
    "huggingface_api": "你的HF密鑰",
    "pexels_api": "你的Pexels密鑰",
    "pixabay_api": "你的Pixabay密鑰"
  },
  "settings": {
    "video_length_seconds": 30,
    "video_width": 1080,
    "video_height": 1920,
    "fps": 30
  }
}
```

---

## 第5步: 運行系統

### 生成單個視頻
```bash
python generate_single.py
```

### 啟動主菜單
```bash
python main.py
```

### 啟動日更調度器
```bash
python scheduler.py
```

---

## 輸出位置

- **視頻**: `output/videos/` (MP4格式)
- **圖片**: `output/images/` (JPG格式)
- **語音**: `output/audio/` (MP3格式)
- **臨時文件**: `output/temp/`

---

## 故障排除

### 問題1: "找不到FFmpeg"
確保FFmpeg已安裝並添加到系統PATH
```bash
ffmpeg -version  # 測試
```

### 問題2: "API密鑰無效"
檢查 `config.json` 中的密鑰是否正確

### 問題3: "圖片下載失敗"
- 檢查網路連接
- 確認API密鑰有效
- 系統會自動使用備用圖片

### 問題4: "語音生成失敗"
- 檢查Google Cloud設置
- 系統會生成無聲視頻

---

## 性能優化

- 調整 `config.json` 中的 `fps` 降低文件大小
- 減少 `video_length_seconds` 加快生成速度
- 使用 `delay_between_videos_minutes` 控制生成頻率

---

## 上傳到YouTube

1. 生成視頻後在 `output/videos/` 目錄找到MP4文件
2. 登錄YouTube Studio
3. 點擊「上傳視頻」
4. 選擇生成的MP4文件
5. 添加標題、描述（**必須註明"本視頻由AI協助生成"**）
6. 選擇「YouTube Shorts」格式
7. 發佈

---

## 免費額度限制

| 服務 | 免費額度 | 限制 |
|------|--------|------|
| Hugging Face | 無限 | API調用次數 |
| Pexels | 無限 | 並發限制 |
| Google TTS | 無限* | 每月配額 |
| Pixabay | 無限 | 5000/小時 |

*需要Google Cloud免費帳戶

---

## 下一步

1. ✅ 生成幾個測試視頻
2. ✅ 檢查視頻質量
3. ✅ 上傳到YouTube Shorts
4. ✅ 設置日更自動化
5. ✅ 監控收益

---

祝你的頻道大火! 🚀
