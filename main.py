"""Start the Student GUI (default) or the HTTP API.

    python main.py        -> GUI
    python main.py api    -> HTTP API
"""

import sys

if __name__ == "__main__":
    if sys.argv[1:] == ["api"]:
        import api
        api.run()
    else:
        import gui
        gui.run()
