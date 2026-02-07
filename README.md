# Kindle Scanner

Kindleの書籍をスクリーンショットで保存し、PDFに結合するためのツールセットです。
AppleScriptで自動ページめくり＆撮影を行い、PythonスクリプトでPDF化します。

![Overview](pics/overview.png)


## 前提条件

- **OS**: macOS
- **アプリ**: Kindle for Mac, Shottr, VSCode
- **Python環境**: `uv` がインストールされていること

## 事前準備

### 1. 環境変数の設定

プロジェクトルートにある `.env.example` をコピーして `.env` ファイルを作成し、環境変数を設定します。

```bash
cp .env.example .env
```

`.env` ファイルを開き、`SCREENSHOTS_DIR` にスクリーンショットの保存先ディレクトリを指定してください。

```ini
SCREENSHOTS_DIR="/Users/yourname/path/to/screenshots"
```

### 2. Shottr の設定

スクリーンショット撮影ツール `Shottr` の設定を確認します。

- `.env` で指定した `SCREENSHOTS_DIR` と同じディレクトリを **Screenshots folder** に設定

- `Resize retina screenshots`のチェックボックスにチェック
- `After screenshot`の`Save`のチェックボックスにチェック（それ以外はチェックを外す）

![Shottr settings](pics/shottr.png)

### 3. ライブラリのインストール

プロジェクトルートで以下のコマンドを実行し、必要なライブラリをインストールします。

```bash
uv sync
```

## 使い方

### 手順 1: スクリーンショットの撮影 (`src/main.applescript`)

1. **Kindleの準備**: Kindleアプリで対象の書籍を開き、開始ページを表示しておきます。
2. **スクリプトの設定**: VSCodeで `src/main.applescript` を開きます。
   - `set repeatCount to 20` の数値を、撮影したいページ数に合わせて変更します。
3. **実行**:
   - VSCode右上の実行ボタンを押すか、適切な方法でAppleScriptを実行します。
   - スクリプトが Kindle をアクティブにし、`Cmd + 4` (Shottrのショートカット想定) で撮影 → 左矢印キーでページめくり を繰り返します。
   - **【注意】** 実行時のマウスの位置に注意してください。Kindleアプリはウィンドウの上下部にマウスカーソルがあるとメニューを表示するためページ送りに失敗します。

実行後、Shottrの設定で指定された保存先フォルダにPNG画像が保存されます。

### 手順 2: PDFへの結合 (`scripts/merge_png.py`)

撮影した画像を1つのPDFファイルに結合します。

1. **スクリプトの実行**:
   プロジェクトルートで以下のコマンドを実行します。

   ```bash
   uv run scripts/merge_png.py
   ```

   成功すると、`SCREENSHOTS_DIR` 内のPNGファイルが作成日時順に結合され、**同ディレクトリ内**に `merged.pdf` として保存されます。

### 手順 3: (Optional) スクリーンショットの削除 (`scripts/clear_screenshots.sh`)

**【注意】** このスクリプトは `SCREENSHOTS_DIR` 内の **全ての `.png` ファイル** を削除します。実行前に削除したくないファイルが残っていないか注意してください。

```bash
sh scripts/clear_screenshots.sh
```
