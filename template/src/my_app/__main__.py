"""Run the app on this computer: python -m my_app."""

import os

from waitress import serve

from my_app.app import create_app


def main() -> None:
    """Serve the app, for this computer only."""
    port = int(os.environ.get("MY_APP_PORT", "5000"))
    print(f"My App runs on http://127.0.0.1:{port}")
    serve(create_app(), host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
