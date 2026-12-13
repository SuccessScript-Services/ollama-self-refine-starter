#!/bin/bash
# Start Jupyter Notebook on this project and open it in the default browser:
#     bash scripts/start_notebook.sh
# Leave this Terminal window open (off camera) while you work. Ctrl+C stops the server.
cd "$(dirname "$0")/.." && exec .venv/bin/jupyter notebook --ServerApp.root_dir="$PWD"
