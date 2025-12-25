# 实验三：存储管理
import threading, queue, random, time

TASK_LEN = 400
ALGORITHMS = ['OPT', 'FIFO', 'LFU']
BUF_CAP = 5
random.seed()

def make_task():
    return [random.randint(0, 399) // 10 for _ in range(TASK_LEN)]

def opt(task, cap):
    mem = set(); hit = 0
    future = {p: [] for p in range(40)}
    for idx, p in enumerate(task):
        future[p].append(idx)
    nxt = [0] * 40
    for i, p in enumerate(task):
        if nxt[p] + 1 < len(future[p]):
            nxt[p] += 1
        else:
            nxt[p] = float('inf')
        if p in mem:
            hit += 1
        else:
            if len(mem) < cap:
                mem.add(p)
            else:
                victim = max(mem, key=lambda x: nxt[x])
                mem.remove(victim); mem.add(p)
    return hit

def fifo(task, cap):
    from collections import deque
    mem, q, hit = set(), deque(), 0
    for p in task:
        if p in mem:
            hit += 1
        else:
            if len(mem) < cap:
                mem.add(p); q.append(p)
            else:
                victim = q.popleft()
                mem.remove(victim); mem.add(p); q.append(p)
    return hit

def lfu(task, cap):
    from collections import defaultdict
    mem, cnt, hit = set(), defaultdict(int), 0
    for p in task:
        cnt[p] += 1
        if p in mem:
            hit += 1
        else:
            if len(mem) < cap:
                mem.add(p)
            else:
                victim = min(mem, key=lambda x: cnt[x])
                mem.remove(victim); mem.add(p)
    return hit

# 线程
task_q = queue.Queue(maxsize=BUF_CAP)
FINISH = object()

def producer():
    task = make_task()
    task_q.put(task)
    task_q.put(FINISH)

def consumer():
    while True:
        item = task_q.get()
        if item is FINISH:
            break
        task = item
        for alg in ALGORITHMS:
            caps = sorted(random.sample(range(4, 41), 6))  # 6个不重复容量
            results = []
            for cap in caps:
                hit = {'OPT': opt, 'FIFO': fifo, 'LFU': lfu}[alg](task, cap)
                results.append((cap, hit))
            for cap, hit in results:
                print(f'{alg} 内存容量{cap:2d}页 命中次数{hit:3d} 命中率{hit/400:5.2%}')

threading.Thread(target=producer, daemon=True).start()
threading.Thread(target=consumer, daemon=True).start()
time.sleep(1)
