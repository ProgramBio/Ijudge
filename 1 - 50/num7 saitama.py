"""Saitama Exercise Script In There"""
def saitama():
    """Saitama Exercise Script"""
    push = int(input())
    sit = int(input())
    stand = int(input())
    run = int(input())

    push_per_day = int(input())
    sit_per_day = int(input())
    run_per_day = int(input())
    stand_per_day = int(input())

    day_push = (push + push_per_day - 1) // push_per_day
    day_sit = (sit + sit_per_day - 1) // sit_per_day
    day_run = (run + run_per_day - 1) // run_per_day
    day_stand = (stand + stand_per_day - 1) // stand_per_day

    result = day_push
    if day_sit > result:
        result = day_sit
    if day_run > result:
        result = day_run
    if day_stand > result:
        result = day_stand
    print(result)

saitama()
