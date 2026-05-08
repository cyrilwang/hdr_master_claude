# 專案入口憲法 (Project Constitution)

## 0. 核心繼承 (Inheritance)
- **強制讀取**：AI 助手在開始工作前，必須先讀取並嚴格遵守根目錄下的 `GLAUDE_CORE.md`。本文件為其補充與延伸。

## 1. 影像處理架構規範 (Image Processing Architecture)
- **雙軌分叉架構 (Dual-Path Forking)**：
    - **核心原則**：SDR (JPG) 與 HDR (AVIF) 的顯影管線必須嚴格分離。
    - **禁止行為**：禁止將 SDR 的風格化濾鏡（如色調對映、對比增強）套用到 HDR 的線性映射路徑中。
- **測光優先原則 (Metering-First)**：
    - **執行順序**：任何顯影操作前，必須先進行物理數據分析（如直方圖掃描、百分位數計算）。
    - **動態參數化**：禁止使用固定的硬編碼曝光與對比參數。所有顯影參數應基於物理分析結果動態生成。
- **決策層級規範 (Logic Hierarchy)**：
    - **核心層級**：專案功能應遵循「1. 相機意圖 (Metadata) > 2. 系統自動判斷 (Auto) > 3. 預設基準 (Default)」之決策順序。
    - **系統覆蓋權 (Override Mechanism)**：必須保留全域開關 `OVERRIDE_CAMERA_INTENT`。當開關開啟時，決策順序調整為「1. 系統自動判斷 > 2. 相機意圖 > 3. 預設基準」，以供創意探索。
    - **應用一致性**：上述邏輯應統一應用於曝光、白平衡與風格模式之決策。
- **色彩基準守護 (Color Baseline)**：
    - **基礎地基**：優先確保色彩還原的準確性（色彩矩陣、白平衡）。所有的飽和度與對比度調整必須建立在正確的色彩地基之上。

## 2. 文檔與路徑規範 (Documentation & Paths)
- **技術規格**：具體的演算法係數、FFmpeg 濾鏡參數必須固化於 `SPEC.md`。
- **輸出路徑**：預設輸出目錄為 `/mnt/c/Users/cyril/hdr_master_gemini_output`。
