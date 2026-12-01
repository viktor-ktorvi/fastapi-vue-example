# FastAPI + Vue.js example

A minimal, runnable example of how a **Vue 3** frontend talks to a **FastAPI**
backend. It's a tiny todo app: list todos, add one, delete one — every action
round-trips to the API.

There is **no build step and no Node.js required**: Vue is loaded from a CDN and
FastAPI serves the frontend as static files. That keeps the whole thing to one
command so you can focus on how the two halves connect.

## What it demonstrates

**FastAPI backend** (`src/backend/`)
- **Pydantic models** (`models.py`) for request/response validation — a separate
  `TodoCreate` (input) vs `Todo` (output), with a `Field` constraint on `title`.
- **Routes** (`api.py`) using an `APIRouter`: `GET` list, `POST` (request body),
  `DELETE` by id (path parameter). A missing id raises `HTTPException` → 404.
- Automatic **interactive API docs** at `/docs`.

**Vue frontend** (`frontend/`)
- Vue 3 **Composition API** with reactive `ref` state.
- Template directives: `v-model`, `v-for`, `@click`, `@submit`.
- Plain `fetch` calls (`app.js`) to the `/api/...` routes for list / add / delete.

## Run it

```shell
# install uv once: https://docs.astral.sh/uv/
uv sync
uv run main.py
```

Then open:
- **http://127.0.0.1:8000** — the Vue app
- **http://127.0.0.1:8000/docs** — the FastAPI interactive docs

## Test it

```shell
uv run pytest
```

The tests use FastAPI's `TestClient`, which drives the app in-process (no server
needed) and hits the same routing + validation the browser does.

## How the two halves connect

```
Browser (Vue)                     FastAPI
─────────────                     ───────
fetch('/api/todos')       ─────▶  GET    /api/todos   → list[Todo] as JSON
fetch('/api/todos', POST) ─────▶  POST   /api/todos   → validates body, returns Todo
fetch('/api/todos/3',DELETE)───▶  DELETE /api/todos/3 → 204
```

Because the frontend and API are served from the **same origin**, no CORS setup
is needed.

## Want a "real" Vue build (Vite) instead?

The CDN approach above is perfect for learning, but production apps usually use a
proper build. The pattern changes only slightly:

1. Scaffold a Vue project: `npm create vue@latest frontend/` and `npm run dev`
   (serves on `http://localhost:5173`).
2. The Vue dev server and FastAPI now run on **different origins**, so enable
   CORS in `src/backend/main.py`:

   ```python
   from fastapi.middleware.cors import CORSMiddleware

   app.add_middleware(
       CORSMiddleware,
       allow_origins=["http://localhost:5173"],
       allow_methods=["*"],
       allow_headers=["*"],
   )
   ```

3. In Vue, call the API at its full URL (e.g. `http://127.0.0.1:8000/api/todos`)
   or configure a Vite dev-server proxy.
4. For production, run `npm run build` and point FastAPI's `StaticFiles` at the
   generated `dist/` folder — exactly like this example does with `frontend/`.

The backend code in this repo does not change; only where the frontend is served
from and the CORS setting do.
