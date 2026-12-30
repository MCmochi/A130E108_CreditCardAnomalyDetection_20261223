# 發布與驗證

這些指令供有權限的帳戶使用，不代表已發布。沿用 A130E108 的小寫代號。請先確認專案與帳單，Cloud Run 可能計費。不要把憑證寫入 Git。根目錄可用 Dockerfile 建置服務。請先確認登入的帳戶擁有目標專案。

## Firebase Hosting 與 Cloud Run

登入後選用已開通計費、Firebase Hosting 和 Cloud Run 的同一 Google Cloud 專案。下方範例假設該專案 ID 可用。若使用不同 ID，請替換。Cloud Run 只送出服務必要檔案，排除交易原檔。

```bash
gcloud auth login
firebase login
PROJECT=a130e108-cc-anomaly-20261223
gcloud run deploy cc-a130e108 --source . --region asia-east1 --project "$PROJECT" --allow-unauthenticated
firebase deploy --only hosting --project "$PROJECT"
curl -f "https://$PROJECT.web.app/health"
```

Firebase 先提供靜態檔案，其餘路徑由 firebase.json 轉給同區域 Python 服務。在 /ui/ 開啟 Gradio，並測試 /docs 和 /predict。若代管服務限制長連線，可直接使用 Cloud Run 網址。

## Cloudflare Pages

```bash
wrangler login
wrangler whoami
wrangler pages project create a130e108-creditcardanomalydetection-20261223 --production-branch main
wrangler pages deploy docs --project-name a130e108-creditcardanomalydetection-20261223 --branch main
```

已有專案就省略 create。在 Pages 正式環境設定 API_ORIGIN 為 Cloud Run HTTPS 根網址，重新部署後檢查 /health、/ui/ 和 /docs。未設定前，首頁仍可本地試算，後端路徑回 503。實際網址依平台輸出為準。
