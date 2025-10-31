import shutil
import psutil


def check_disk_usage(disk):
    disk_space = shutil.disk_usage(disk)
    free_space_percents = disk_space.free / disk_space.total * 100
    return free_space_percents > 20


def check_cpu_usage():
    cpu_use = psutil.cpu_percent(1)
    return cpu_use < 75


if not check_disk_usage("/") or not check_cpu_usage():
    print("Warning! Check disk space or CPU usage.")
else:
    print("Everything is OK!")
