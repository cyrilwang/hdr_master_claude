# HDR Master (影像顯影大師)

自動化 Canon CRAW (.CR3) 影像批次處理工具，旨在輸出高品質的 SDR 與 HDR 影像。

## 🌟 核心特色
- **雙軌顯影架構**：同步生成 8-bit SDR JPG 與 10-bit HDR AVIF。
- **智慧測光引擎**：基於物理數據分析（99.9th 百分位數）的自動曝光補償。
- **最大化細節保留**：採用線性 16-bit 處理管線，配合 Mobius 演算法保護極端高光。
- **Canon 風格模擬**：精細調校色彩科學，模擬 Canon 相機直出的通透感與鮮豔色彩。
- **高效能處理**：支援多核心批次處理（開發中）。

## 🛠 環境需求
- **Python 3.10+**
- **FFmpeg**：需編譯支援 `--enable-libzimg` 與 `--enable-libaom`。
- **Python 函式庫**：`rawpy`, `numpy`, `imageio`。

## 🚀 快速開始
目前入口點為 `transform.py`。
```bash
python3 transform.py
```
輸出目錄：`/mnt/c/Users/cyril/hdr_master_gemini_output`

## 📄 專案規範
本專案遵循嚴格的開發準則：
- `GEMINI_CORE.md`：全域協作與安全準則。
- `GEMINI.md`：專案特有的架構憲法。
- `SPEC.md`：技術參數與演算法規格書。
