#!/usr/bin/env python3
"""Compatibility entry point for the maintained shared publisher."""
from pathlib import Path
from runpy import run_path
import sys

shared = Path(__file__).resolve().parents[2] / '.nurbyte/shared'
sys.path.insert(0, str(shared))
run_path(str(shared / 'push.py'), run_name='__main__')
