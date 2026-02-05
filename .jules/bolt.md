## 2024-05-24 - FastAPI TestClient Incompatibility with httpx >= 0.28.0

**Learning:** `TestClient` in `fastapi<=0.104.1` (via `starlette<=0.27.0`) is incompatible with `httpx>=0.28.0` due to changes in `httpx.Client` signature (breaking change in `follow_redirects` defaults and argument handling, specifically `app` argument in constructor might be affected or wrapped incorrectly).

**Action:** When working with older FastAPI/Starlette versions, ensure `httpx<0.28.0` (e.g., `0.27.x`) is installed for testing. If `TypeError: Client.__init__() got an unexpected keyword argument 'app'` occurs, check `httpx` version.
