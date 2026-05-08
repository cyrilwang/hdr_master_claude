# 技術規格書：HDR Master 影像處理管線

本文件定義了 HDR Master 專案的技術參數、數學公式與濾鏡配置。

## 1. 共用測光邏輯 (Preprocessing)
所有 RAW 檔案在顯影前必須經過物理分析階段，以決定動態範圍與曝光平移。

- **統計指標**：線性 RGB 數據的 99.9th 百分位數 ($P_{99.9}$)。
- **曝光平移公式**：
  $$ScalingFactor = \frac{TargetMax}{P_{99.9}}$$
  其中 $TargetMax = 65535$ (針對 16-bit TIFF)。
- **目標**：將最強的高光非異常值映射至 16-bit 容器頂端，確保數位截斷 (Clipping) 為零。

## 2. SDR 顯影管線 (JPG)
針對高品質社群分享優化，強調最大化高光細節與 Canon 式的通透質感。

### 色調映射 (Tonemapping)
- **演算法**：Mobius
- **峰值 (Peak)**：1.5 (為鏡面高光預留餘裕)
- **轉折點 (Knee)**：0.5 (從中高光區域開始平滑過渡)
- **去飽和 (Desat)**：0.0 (在壓縮過程中保留完整色彩濃度)

### 色彩與對比精煉 (FFmpeg `eq`)
- **飽和度 (Saturation)**：1.3 (補償線性轉檔造成的色彩乾澀)
- **Gamma**：1.1 (提升中間調，增加畫面透明感)
- **對比度 (Contrast)**：1.1 (壓實陰影，消除白霧感)
- **亮度 (Brightness)**：-0.01 (黑階微調)

### 色彩空間與抖動 (Dithering)
- **色域 (Primaries)**：BT.709
- **傳遞函數 (Transfer)**：sRGB
- **抖動演算法**：Error Diffusion (防止天空出現斷層)

## 3. HDR 顯影管線 (AVIF)
針對 10-bit HDR 顯示設備 (如 Samsung Tab S9+) 優化。

- **色彩原色 (Primaries)**：BT.2020
- **傳遞特性 (TRC)**：SMPTE ST 2084 (PQ 曲線)
- **色彩矩陣 (Matrix)**：BT.2020 Non-constant Luminance
- **像素格式**：`yuv420p10le` (10-bit)
- **編碼器**：`libaom-av1` (CRF 20)

## 4. RAW 處理配置 (`rawpy`)
- **白平衡**：`use_camera_wb=True`
- **解馬賽克**：AHD (預設)
- **輸出位元深度**：16-bit
- **Gamma 曲線**：`(1,1)` (嚴格線性)
- **高光模式**：`rawpy.HighlightMode.Blend`
