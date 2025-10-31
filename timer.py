import time


def start_timer(timer_seconds):
    while timer_seconds:
        print("{}s".format(timer_seconds))
        timer_seconds -= 1
        time.sleep(1)


start_timer(3)
