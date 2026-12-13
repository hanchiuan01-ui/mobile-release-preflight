# mobile-release-preflight · 行動 App 發版檢查

輸入三段版本號、上次與本次整數建置號，再列出已完成項目。檢查建置號遞增，列出尚缺項目。僅檢查本機輸入，不連線或送審。

## Python 3.11+ · 離線使用

在乾淨的專案目錄執行以下示例。無須安裝套件。

```sh
python3 tool.py 1.2.0 9 10 screenshots privacy
# Missing: notes, tests
python3 -m unittest
```

歡迎提交附測試的改進。請使用虛構資料，勿提交個人資訊、客戶檔案、金鑰或實際輸出。

ISC License
