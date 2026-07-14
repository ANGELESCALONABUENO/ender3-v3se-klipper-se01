#!/usr/bin/env python3
"""Disabled on SE01 to match MA01 behavior (no print-start daemon sync)."""
import time

if __name__ == "__main__":
    while True:
        time.sleep(3600)
