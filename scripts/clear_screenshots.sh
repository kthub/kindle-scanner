#!/bin/sh
SCRIPT_DIR=$(cd $(dirname "$0") && pwd)
PROJECT_ROOT="$SCRIPT_DIR/.."

if [ -f "$PROJECT_ROOT/.env" ]; then
    export $(grep -v '^#' "$PROJECT_ROOT/.env" | xargs)
fi

if [ -z "$SCREENSHOTS_DIR" ]; then
    echo "Error: SCREENSHOTS_DIR is not set."
    exit 1
fi

rm -f "$SCREENSHOTS_DIR"/*.png
