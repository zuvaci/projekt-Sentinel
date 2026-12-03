"""Read system and per-process resource usage."""

import time

import psutil

_previous_process_io = {}
_previous_process_time = time.monotonic()


def get_system_info(cpu_percent, disk_io_mb_s):
    """Return CPU, memory, and disk I/O throughput."""
    memory = psutil.virtual_memory()

    return {
        "cpu": cpu_percent,
        "memory": memory.percent,
        "disk_io_mb_s": disk_io_mb_s,
    }


def get_processes():
    """Return process CPU, memory, and disk I/O usage."""
    global _previous_process_io, _previous_process_time

    now = time.monotonic()
    elapsed = max(now - _previous_process_time, 0.001)
    processes = []
    current_process_io = {}

    for process in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            info = process.info
            io = process.io_counters()
            disk_io = 0.0
            if io:
                total_bytes = io.read_bytes + io.write_bytes
                previous = _previous_process_io.get(info["pid"])
                if previous is not None:
                    disk_io = max(0, total_bytes - previous) / elapsed / (1024 * 1024)
                current_process_io[info["pid"]] = total_bytes
            processes.append(
                {
                    "pid": info["pid"],
                    "name": info["name"] or "Unknown process",
                    "cpu": process.cpu_percent() / (psutil.cpu_count() or 1),
                    "memory": info["memory_percent"] or 0,
                    "disk_io": disk_io,
                }
            )
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue

    _previous_process_io = current_process_io
    _previous_process_time = now
    return sorted(processes, key=lambda item: item["name"].lower())
