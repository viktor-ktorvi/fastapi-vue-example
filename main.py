"""Run the development server: `uv run main.py`.

This starts uvicorn (an ASGI web server) serving the FastAPI app. Open
http://127.0.0.1:8000 in your browser to see the Vue frontend, or
http://127.0.0.1:8000/docs for the interactive API docs.
"""

import uvicorn


def main() -> None:
    uvicorn.run("src.backend.main:app", host="127.0.0.1", port=8000, reload=True)


if __name__ == "__main__":
    main()
