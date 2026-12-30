#!/usr/bin/env sh
set -e
pip install -r requirements.txt
python pipeline.py
node server.js
