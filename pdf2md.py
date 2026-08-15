from pathlib import Path
from tkinter import Tk, filedialog
import anydoc

# GUI非表示
root = Tk()
root.withdraw()

# 入力フォルダ選択
input_dir = filedialog.askdirectory(
    title="入力フォルダを選択してください"
)

if not input_dir:
    print("入力フォルダが選択されませんでした。")
    exit()

# 出力フォルダ選択
output_dir = filedialog.askdirectory(
    title="出力フォルダを選択してください"
)

if not output_dir:
    print("出力フォルダが選択されませんでした。")
    exit()

INPUT_DIR = Path(input_dir)
OUTPUT_DIR = Path(output_dir)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TARGET_EXTS = {
    ".doc",
    ".docx",
    ".docm",
    ".pdf",
    ".xls",
    ".xlsx",
    ".xlsm",
    ".ppt",
    ".pptx",
    ".pptm",
    ".rtf",
    ".odt",
    ".ods",
    ".odp",
    ".epub",
    ".csv",
}

for file in INPUT_DIR.rglob("*"):
    if file.suffix.lower() not in TARGET_EXTS:
        continue

    try:
        md = anydoc.to_markdown(str(file))

        relative = file.relative_to(INPUT_DIR)
        output_file = OUTPUT_DIR / relative.with_suffix(".md")

        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(md)

        print(f"OK : {file}")

    except Exception as e:
        print(f"NG : {file}")
        print(e)

print("完了")
input("Enterキーを押して終了...")
