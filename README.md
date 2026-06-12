# Python業務レポート自動作成ツール

## 概要

このプロジェクトは、Pythonとpandasを使用して、CSV形式の業務データを自動で集計・分析し、Excelレポートとして出力するツールです。

Excelで手作業になりやすい月別集計、カテゴリ別集計、商品別売上順位、顧客別購入分析をPythonで自動化することを目的としています。

## 使用技術

- Python
- pandas
- openpyxl
- Excel
- Git / GitHub

## 主な機能

- CSVデータの読み込み
- 日付データの変換
- 月別売上集計
- 月別・カテゴリ別売上集計
- 商品別売上ランキング作成
- 顧客別購入金額・注文回数の分析
- Excelレポートの自動出力
- Excel列幅の自動調整

## ディレクトリ構成

```text
business-report-automation/
├── data/
│   └── sample_orders.csv
├── output/
│   └── business_report.xlsx
├── src/
│   └── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 実行方法

### 1. 仮想環境の作成

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. ライブラリのインストール

```bash
pip install -r requirements.txt
```

### 3. プログラムの実行

```bash
python src/main.py
```

実行後、`output/business_report.xlsx` が作成されます。

## 出力されるExcelシート

- Cleaned Data
- Monthly Sales
- Monthly Category
- Product Ranking
- Customer Analysis

## 学習・開発目的

このプロジェクトでは、Excelで行う集計作業をPythonで自動化することを目的としています。

特に、業務データの集計、売上分析、ランキング作成、レポート出力といった実務に近い処理を想定して開発しました。

## 今後の改善予定

- グラフの自動作成
- データ不備チェック機能の追加
- 複数CSVファイルの一括読み込み
- Streamlitを使用した簡易ダッシュボード化