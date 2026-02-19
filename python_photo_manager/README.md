# Python Photo Manager (FastAPI)

이 폴더는 기존 Nuxt 프로젝트와 독립적으로 동작하는 최소 포토매니저입니다.

## 기능
- `app/static/images/uploads` 폴더 스캔
- 썸네일 생성 (`python_photo_manager/static/thumbs`)
- 메타데이터+태그 JSON 생성 (`python_photo_manager/tags.json`)
- 웹 갤러리 UI 제공

## 실행
```bash
cd /workspace/joongsim
python3 -m venv .venv
source .venv/bin/activate
pip install -r python_photo_manager/requirements.txt
uvicorn python_photo_manager.app:app --reload --host 0.0.0.0 --port 8000
```

접속: `http://localhost:8000`

## API
- `GET /api/photos`: 현재 메타데이터 조회
- `POST /api/scan`: 업로드 폴더 재스캔 + 썸네일/JSON 재생성
