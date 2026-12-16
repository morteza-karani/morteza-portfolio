"""Run the portfolio site: FastAPI backend + static frontend on one server.

Usage:
    python run.py                      # http://127.0.0.1:8000
    python run.py --host 0.0.0.0 --port 8080
    python run.py --reload            # development with auto-reload
"""

import argparse

import uvicorn


def main() -> None:
    parser = argparse.ArgumentParser(description="Morteza Portfolio — FastAPI server")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Port (default: 8000)")
    parser.add_argument("--reload", action="store_true", help="Auto-reload on code changes (dev)")
    args = parser.parse_args()

    uvicorn.run("app.main:app", host=args.host, port=args.port, reload=args.reload)


if __name__ == "__main__":
    main()
