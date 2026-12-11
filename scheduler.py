"""CPU Scheduling Algorithms: FCFS, SJF (non-preemptive) and Round Robin."""


def print_table(title, results):
    print(f"\n{title}")
    print(f"{'PID':<6}{'Arrival':<10}{'Burst':<8}{'Finish':<8}{'Turnaround':<12}{'Waiting':<8}")
    for r in sorted(results, key=lambda x: x["pid"]):
        print(f"{r['pid']:<6}{r['arrival']:<10}{r['burst']:<8}{r['finish']:<8}{r['tat']:<12}{r['wait']:<8}")
    n = len(results)
    print(f"Average turnaround time: {sum(r['tat'] for r in results) / n:.2f}")
    print(f"Average waiting time:    {sum(r['wait'] for r in results) / n:.2f}")


def finish(p, time):
    tat = time - p["arrival"]
    return {**p, "finish": time, "tat": tat, "wait": tat - p["burst"]}


def fcfs(processes):
    time, out = 0, []
    for p in sorted(processes, key=lambda x: x["arrival"]):
        time = max(time, p["arrival"]) + p["burst"]
        out.append(finish(p, time))
    return out


def sjf(processes):
    remaining, time, out = list(processes), 0, []
    while remaining:
        ready = [p for p in remaining if p["arrival"] <= time]
        if not ready:
            time = min(p["arrival"] for p in remaining)
            continue
        p = min(ready, key=lambda x: x["burst"])
        remaining.remove(p)
        time += p["burst"]
        out.append(finish(p, time))
    return out


def round_robin(processes, quantum):
    queue, time, out = [], 0, []
    left = {p["pid"]: p["burst"] for p in processes}
    pending = sorted(processes, key=lambda x: x["arrival"])
    while pending or queue:
        while pending and pending[0]["arrival"] <= time:
            queue.append(pending.pop(0))
        if not queue:
            time = pending[0]["arrival"]
            continue
        p = queue.pop(0)
        run = min(quantum, left[p["pid"]])
        time += run
        left[p["pid"]] -= run
        while pending and pending[0]["arrival"] <= time:
            queue.append(pending.pop(0))
        if left[p["pid"]] > 0:
            queue.append(p)
        else:
            out.append(finish(p, time))
    return out


if __name__ == "__main__":
    procs = [
        {"pid": "P1", "arrival": 0, "burst": 6},
        {"pid": "P2", "arrival": 1, "burst": 8},
        {"pid": "P3", "arrival": 2, "burst": 7},
        {"pid": "P4", "arrival": 3, "burst": 3},
    ]
    print_table("First Come First Served (FCFS)", fcfs(procs))
    print_table("Shortest Job First (non-preemptive)", sjf(procs))
    print_table("Round Robin (quantum = 4)", round_robin(procs, 4))
