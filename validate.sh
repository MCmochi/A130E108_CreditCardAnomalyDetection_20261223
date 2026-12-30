set -eu
python make_guides.py
python export_web.py
python test_service.py
CHROME_BIN=${CHROME_BIN:-/tmp/chromium} python verify_web.py
python -m uvicorn server:app --host 127.0.0.1 --port 8061 > server23.log 2>&1 &
pid=$!
trap 'kill "$pid" 2>/dev/null || true' EXIT
for x in $(seq 1 90);do
 if curl -fsS http://127.0.0.1:8061/health 2>/dev/null; then break; fi
 sleep 1
done
echo
curl -sf -o /dev/null -w "Gradio /ui/ %{http_code}\n" http://127.0.0.1:8061/ui/
curl -fsS -X POST http://127.0.0.1:8061/predict -H 'Content-Type: application/json' -d '{"values":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,25]}'
echo
