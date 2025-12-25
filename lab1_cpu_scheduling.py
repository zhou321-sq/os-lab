# 实验一：进程调度
from collections import deque

data = [
    {'P':'A','AT':0,'BT':3},
    {'P':'B','AT':2,'BT':6},
    {'P':'C','AT':4,'BT':4},
    {'P':'D','AT':6,'BT':5},
    {'P':'E','AT':8,'BT':2}
]

def print_table(title, lst):
    print(title+'调度的调度结果为')
    header = ['进程','到达时间','服务时间','结束时间','周转时间','带权周转时间']
    print('\t'.join(header))
    for it in lst:
        print('\t'.join(map(str,[it['P'],it['AT'],it['BT'],it['CT'],it['TAT'],f"{it['WT']:.2f}"])))
    print(f"平均周转时间为：{sum(v['TAT'] for v in lst)/len(lst):.2f}")
    print(f"平均带权周转时间为：{sum(v['WT'] for v in lst)/len(lst):.2f}")
    print()

def calc_sjf():
    n,AT,BT = len(data),[d['AT'] for d in data],[d['BT'] for d in data]
    rem = BT.copy()
    CT = [0]*n
    t, done = 0, 0
    while done < n:
        idx = -1
        for i in range(n):
            if AT[i] <= t and rem[i] and (idx < 0 or rem[i] < rem[idx]):
                idx = i
        if idx < 0:
            t += 1; continue
        rem[idx] -= 1
        if rem[idx] == 0:
            CT[idx] = t + 1; done += 1
        t += 1
    out = []
    for i,d in enumerate(data):
        TAT = CT[i] - AT[i]
        WT = TAT / BT[i]
        out.append({'P':d['P'],'AT':AT[i],'BT':BT[i],'CT':CT[i],'TAT':TAT,'WT':WT})
    print_table('SJF', out)

def calc_rr():
    n,AT,BT = len(data),[d['AT'] for d in data],[d['BT'] for d in data]
    rem = BT.copy()
    CT = [0]*n
    q, t = deque(), 0
    idx = 0
    while True:
        while idx < n and data[idx]['AT'] <= t:
            q.append(idx); idx += 1
        if not q:
            if idx >= n: break
            t += 1; continue
        i = q.popleft()
        if rem[i] > 1:
            rem[i] -= 1; t += 1
            while idx < n and data[idx]['AT'] <= t:
                q.append(idx); idx += 1
            q.append(i)
        else:
            t += rem[i]; rem[i] = 0; CT[i] = t
    out = []
    for i,d in enumerate(data):
        TAT = CT[i] - AT[i]
        WT = TAT / BT[i]
        out.append({'P':d['P'],'AT':AT[i],'BT':BT[i],'CT':CT[i],'TAT':TAT,'WT':WT})
    print_table('RR', out)

if __name__ == '__main__':
    calc_sjf()
    calc_rr()
