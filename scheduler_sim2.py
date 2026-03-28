#!/usr/bin/env python3
"""Process scheduler — FCFS, SJF, Round Robin, Priority."""
import sys
class Process:
    def __init__(self, pid, arrival, burst, priority=0):
        self.pid=pid; self.arrival=arrival; self.burst=burst; self.priority=priority
        self.remaining=burst; self.start=-1; self.finish=0
def fcfs(procs):
    procs=sorted(procs, key=lambda p:p.arrival); t=0
    for p in procs:
        t=max(t,p.arrival); p.start=t; t+=p.burst; p.finish=t
    return procs
def sjf(procs):
    procs=sorted(procs, key=lambda p:(p.burst,p.arrival)); t=0
    for p in procs:
        t=max(t,p.arrival); p.start=t; t+=p.burst; p.finish=t
    return procs
def round_robin(procs, quantum=2):
    from collections import deque
    procs=sorted(procs, key=lambda p:p.arrival); q=deque(); t=0; idx=0
    while idx<len(procs) and procs[idx].arrival<=t: q.append(procs[idx]); idx+=1
    while q or idx<len(procs):
        if not q: t=procs[idx].arrival; q.append(procs[idx]); idx+=1; continue
        p=q.popleft()
        if p.start<0: p.start=t
        run=min(quantum, p.remaining); t+=run; p.remaining-=run
        while idx<len(procs) and procs[idx].arrival<=t: q.append(procs[idx]); idx+=1
        if p.remaining>0: q.append(p)
        else: p.finish=t
    return procs
def report(name, procs):
    print(f"  {name}:")
    total_wait=total_turn=0
    for p in sorted(procs, key=lambda p:p.pid):
        wait=p.start-p.arrival; turn=p.finish-p.arrival
        total_wait+=wait; total_turn+=turn
        print(f"    P{p.pid}: arrival={p.arrival} burst={p.burst} start={p.start} finish={p.finish} wait={wait} turn={turn}")
    n=len(procs)
    print(f"    Avg wait={total_wait/n:.1f} Avg turnaround={total_turn/n:.1f}")
def cli():
    data=[(1,0,6),(2,1,4),(3,2,2),(4,3,3)]
    for name,fn in [("FCFS",fcfs),("SJF",sjf)]:
        procs=[Process(*d) for d in data]; report(name, fn(procs))
    procs=[Process(*d) for d in data]; report("RR(q=2)", round_robin(procs, 2))
if __name__=="__main__": cli()
