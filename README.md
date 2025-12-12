# PDF to Markdown 轉換器

批次將 `src` 資料夾中的 PDF 文件轉換為 Markdown 格式，並輸出到 `output` 資料夾。

## 功能特色

- 📄 批次處理 src 資料夾中的所有 PDF 文件
- 📝 自動生成結構化的 Markdown 文件
- 🖼️ 預設啟用圖片提取功能
- 📁 所有輸出（Markdown 和圖片）統一保存在 output 資料夾
- 🔧 簡單的命令行界面

## 資料夾結構

```
study/
├── venv/                 # 虛擬環境
├── src/                  # 放置要轉換的 PDF 文件
├── output/               # 轉換結果輸出位置
│   ├── file1.md
│   ├── file1_images/     # 對應的圖片資料夾
│   ├── file2.md
│   └── file2_images/
├── pdf_to_markdown.py    # 主程式
├── requirements.txt      # 依賴套件
└── README.md
```

## 安裝

1. 啟動虛擬環境：

```bash
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows
```

2. 安裝所需的依賴套件：

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本用法

將 PDF 文件放入 `src` 資料夾，然後執行：

```bash
python pdf_to_markdown.py
```

程式會：
- 自動處理 `src` 資料夾中的所有 PDF 文件
- 將 Markdown 檔案輸出到 `output` 資料夾
- 預設提取並保存所有圖片到 `output` 資料夾中的對應圖片子資料夾

### 不提取圖片

如果不需要提取圖片：

```bash
python pdf_to_markdown.py --no-images
```

### 自訂資料夾

指定不同的源資料夾和輸出資料夾：

```bash
python pdf_to_markdown.py -s my_pdfs -o results
```

## 命令行參數

- `-s, --src`: 源 PDF 文件資料夾（預設為 `src`）
- `-o, --output`: 輸出資料夾（預設為 `output`）
- `--no-images`: 不提取圖片（預設會提取）
- `-h, --help`: 顯示幫助信息

## 輸出格式

轉換後的 Markdown 文件將包含：

- 標題（使用 PDF 文件名）
- 每頁內容分別作為二級標題
- 提取的文字內容
- 圖片引用（如果啟用 `-i` 選項）
- 頁面分隔線

## 注意事項

- 某些複雜排版的 PDF 可能無法完美保留格式
- 表格會被轉換為純文字
- 圖片提取依賴於 PDF 的嵌入方式
- 掃描版 PDF（純圖片）無法提取文字，需要 OCR 工具

## 依賴套件

- [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/): PDF 處理庫

## 授權

MIT License
