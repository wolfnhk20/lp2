def job_scheduling(jobs):

    jobs.sort(key=lambda x: x[2], reverse=True)

    max_deadline = max(job[1] for job in jobs)

    slots = [-1] * (max_deadline + 1)

    total_profit = 0

    print("Job execution order:")

    for job in jobs:
        job_id, deadline, profit = job

        for t in range(deadline, 0, -1):
            if slots[t] == -1:
                slots[t] = job_id
                total_profit += profit
                print(f"Scheduled Job {job_id} at time {t} (Profit: {profit})")
                break

    print("\nFinal Schedule:", slots[1:])
    print("Total Profit:", total_profit)


jobs = [
    ('J1', 2, 100),
    ('J2', 1, 19),
    ('J3', 2, 27),
    ('J4', 1, 25),
    ('J5', 3, 15)
]

job_scheduling(jobs)