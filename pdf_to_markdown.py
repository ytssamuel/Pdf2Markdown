#!/usr/bin/env python3
"""
PDF to Markdown Converter
將 PDF 文件轉換為 Markdown 格式
批次處理 src 資料夾中的 PDF，輸出到 output 資料夾
"""

import sys
import os
import argparse
from pathlib import Path
import glob

try:
    import fitz  # PyMuPDF
except ImportError:
    print("請先安裝 PyMuPDF: source venv/bin/activate && pip install pymupdf")
    sys.exit(1)


def pdf_to_markdown(pdf_path, output_dir, include_images=True):
    """
    將 PDF 轉換為 Markdown
    
    參數:
        pdf_path: PDF 文件路徑
        output_dir: 輸出目錄路徑
        include_images: 是否提取並包含圖片（預設為 True）
    
    返回:
        Markdown 文本內容
    """
    try:
        # 開啟 PDF 文件
        doc = fitz.open(pdf_path)
        markdown_content = []
        
        # PDF 文件資訊
        pdf_name = Path(pdf_path).stem
        markdown_content.append(f"# {pdf_name}\n\n")
        
        # 設定輸出路徑
        output_path = Path(output_dir) / f"{pdf_name}.md"
        
        # 如果需要提取圖片，在 output 目錄中創建圖片資料夾
        image_dir = None
        if include_images:
            image_dir = Path(output_dir) / f"{pdf_name}_images"
            image_dir.mkdir(exist_ok=True)
        
        # 處理每一頁
        for page_num, page in enumerate(doc, start=1):
            markdown_content.append(f"## 頁面 {page_num}\n\n")
            
            # 提取文字
            text = page.get_text()
            if text.strip():
                # 清理文字格式
                lines = text.split('\n')
                cleaned_lines = []
                for line in lines:
                    line = line.strip()
                    if line:
                        cleaned_lines.append(line)
                
                markdown_content.append('\n'.join(cleaned_lines))
                markdown_content.append('\n\n')
            
            # 提取圖片（如果啟用）
            if include_images and image_dir:
                images = page.get_images()
                for img_index, img in enumerate(images):
                    xref = img[0]
                    try:
                        base_image = doc.extract_image(xref)
                        image_bytes = base_image["image"]
                        image_ext = base_image["ext"]
                        
                        # 保存圖片
                        image_filename = f"page{page_num}_img{img_index + 1}.{image_ext}"
                        image_path = image_dir / image_filename
                        
                        with open(image_path, "wb") as img_file:
                            img_file.write(image_bytes)
                        
                        # 在 Markdown 中添加圖片引用（使用相對路徑）
                        relative_path = f"{pdf_name}_images/{image_filename}"
                        markdown_content.append(f"![Image {img_index + 1}]({relative_path})\n\n")
                    except Exception as e:
                        print(f"警告: 無法提取頁面 {page_num} 的圖片 {img_index + 1}: {e}")
            
            # 頁面分隔
            markdown_content.append("---\n\n")
        
        doc.close()
        
        # 合併內容
        final_markdown = ''.join(markdown_content)
        
        # 保存到文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(final_markdown)
        print(f"✓ 轉換完成！Markdown 文件已保存到: {output_path}")
        if include_images and image_dir and image_dir.exists() and list(image_dir.iterdir()):
            print(f"✓ 圖片已保存到: {image_dir}")
        
        return final_markdown
    
    except Exception as e:
        print(f"錯誤: 無法處理 PDF 文件 - {e}")
        sys.exit(1)


def process_all_pdfs(src_dir="src", output_dir="output", include_images=True):
    """
    批次處理 src 資料夾中的所有 PDF 文件
    
    參數:
        src_dir: 源 PDF 文件資料夾
        output_dir: 輸出資料夾
        include_images: 是否提取圖片（預設為 True）
    """
    src_path = Path(src_dir)
    output_path = Path(output_dir)
    
    # 確保資料夾存在
    if not src_path.exists():
        print(f"錯誤: 找不到 '{src_dir}' 資料夾")
        print(f"請在當前目錄建立 '{src_dir}' 資料夾並放入 PDF 文件")
        sys.exit(1)
    
    output_path.mkdir(exist_ok=True)
    
    # 尋找所有 PDF 文件
    pdf_files = list(src_path.glob("*.pdf"))
    
    if not pdf_files:
        print(f"警告: 在 '{src_dir}' 資料夾中沒有找到 PDF 文件")
        print("請將 PDF 文件放入 'src' 資料夾後再執行")
        return
    
    print(f"找到 {len(pdf_files)} 個 PDF 文件")
    print(f"輸出目錄: {output_path.absolute()}\n")
    
    # 處理每個 PDF
    success_count = 0
    for pdf_file in pdf_files:
        print(f"\n處理: {pdf_file.name}")
        print("-" * 50)
        try:
            pdf_to_markdown(str(pdf_file), str(output_path), include_images)
            success_count += 1
        except Exception as e:
            print(f"✗ 轉換失敗: {e}")
    
    print(f"\n{'=' * 50}")
    print(f"完成！成功轉換 {success_count}/{len(pdf_files)} 個文件")
    print(f"輸出位置: {output_path.absolute()}")


def main():
    parser = argparse.ArgumentParser(
        description='批次將 src 資料夾中的 PDF 文件轉換為 Markdown 格式',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用範例:
  %(prog)s                                     # 處理 src 資料夾中的所有 PDF
  %(prog)s -s my_pdfs -o results              # 指定源資料夾和輸出資料夾
  %(prog)s --no-images                        # 不提取圖片
        """
    )
    
    parser.add_argument('-s', '--src', default='src', help='源 PDF 文件資料夾（預設為 src）')
    parser.add_argument('-o', '--output', default='output', help='輸出資料夾（預設為 output）')
    parser.add_argument('--no-images', action='store_true', help='不提取圖片（預設會提取）')
    
    args = parser.parse_args()
    
    # 執行批次轉換
    process_all_pdfs(args.src, args.output, not args.no_images)


if __name__ == "__main__":
    main()
