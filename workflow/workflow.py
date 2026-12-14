#!/usr/bin/env python3
"""Hello-world TaskVine backpack.

Sends one TaskVine task per staged text file. Each task returns simple stats.
"""

import os
from pathlib import Path

import ndcctools.taskvine as vine


def file_stats(path):
    text = open(path).read()
    words = text.split()
    return {
        "file": path,
        "words": len(words),
        "lines": len(text.splitlines()),
        "longest": max(words, key=len),
    }


def main():
    files = sorted(Path("data/input").glob("*.txt"))
    if not files:
        raise RuntimeError("Floability did not stage any files in data/input")

    name = os.environ["VINE_MANAGER_NAME"]
    ports_text = os.environ.get("VINE_MANAGER_PORTS", "9123,9150")
    ports = [int(p) for p in ports_text.replace(":", ",").split(",")]

    manager = vine.Manager(ports, name=name)
    print(f"[manager] {name} listening on port {manager.port}")
    print(f"[manager] Found {len(files)} files")

    for path in files:
        task = vine.PythonTask(file_stats, str(path))
        task.add_input(manager.declare_file(str(path)), str(path))
        task.set_cores(1)
        manager.submit(task)

    for task in manager.as_completed(pbar=True):
        if not task.successful() or isinstance(task.output, Exception):
            raise RuntimeError(f"Task {task.id} failed: {task.result}")
        print(task.output)

    print("[manager] All tasks done")


if __name__ == "__main__":
    main()
