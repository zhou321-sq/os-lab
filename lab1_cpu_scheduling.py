# 实验一：进程调度算法
from collections import deque
from dataclasses import dataclass

@dataclass
class Process:
    name: str
    arrival_time: int
    service_time: int
    remaining_time: int = 0
    completion_time: int = 0
    
    def __post_init__(self):
        self.remaining_time = self.service_time

def calculate_metrics(processes, original_times):
    """计算周转时间和带权周转时间"""
    total_turnaround = 0
    total_weight_turnaround = 0.0
    
    print(f"\n{'进程':<5} {'到达':<5} {'服务':<5} {'完成':<5} {'周转':<5} {'带权周转':<10}")
    print("-" * 45)
    
    for name in ['A', 'B', 'C', 'D', 'E']:
        p = next(proc for proc in processes if proc.name == name)
        turnaround = p.completion_time - p.arrival_time
        weight_turnaround = turnaround / original_times[name]
        total_turnaround += turnaround
        total_weight_turnaround += weight_turnaround
        
        print(f"{p.name:<5} {p.arrival_time:<5} {original_times[p.name]:<5} "
              f"{p.completion_time:<5} {turnaround:<5} {weight_turnaround:<8.2f}")
    
    print(f"\n平均周转时间: {total_turnaround / len(processes):.2f}")
    print(f"平均带权周转时间: {total_weight_turnaround / len(processes):.2f}")

def preemptive_sjf(processes):
    """抢占式SJF调度算法"""
    ps = [Process(p.name, p.arrival_time, p.service_time) for p in processes]
    original_times = {p.name: p.service_time for p in processes}
    
    current_time = 0
    completed = 0
    
    print("=== 抢占式SJF调度 ===")
    print("执行顺序: ", end="")
    
    while completed < len(ps):
        # 选择已到达且剩余时间最短的进程
        candidates = [p for p in ps if p.arrival_time <= current_time and p.remaining_time > 0]
        
        if not candidates:
            current_time += 1
            continue
        
        shortest = min(candidates, key=lambda p: p.remaining_time)
        print(shortest.name, end=" ")
        
        # 执行1个单位时间
        shortest.remaining_time -= 1
        current_time += 1
        
        # 检查是否完成
        if shortest.remaining_time == 0:
            shortest.completion_time = current_time
            completed += 1
    
    calculate_metrics(ps, original_times)

def round_robin(processes, time_quantum=1):
    """时间片轮转调度算法"""
    ps = {p.name: Process(p.name, p.arrival_time, p.service_time) for p in processes}
    original_times = {p.name: p.service_time for p in processes}
    
    ready_queue = deque()
    current_time = 0
    arrival_index = 0
    
    # 按到达时间排序
    sorted_processes = sorted(processes, key=lambda p: p.arrival_time)
    
    print("\n=== 时间片轮转(RR)调度 ===")
    print("执行顺序: ", end="")
    
    while len([p for p in ps.values() if p.remaining_time > 0]) > 0:
        # 添加新到达的进程到队列
        while arrival_index < len(sorted_processes) and sorted_processes[arrival_index].arrival_time <= current_time:
            proc = sorted_processes[arrival_index]
            if ps[proc.name].remaining_time > 0:
                ready_queue.append(ps[proc.name])
            arrival_index += 1
        
        if ready_queue:
            current_process = ready_queue.popleft()
            
            # 执行1个时间片
            exec_time = min(time_quantum, current_process.remaining_time)
            for _ in range(exec_time):
                print(current_process.name, end=" ")
                current_process.remaining_time -= 1
                current_time += 1
                
                # 检查新到达进程
                while arrival_index < len(sorted_processes) and sorted_processes[arrival_index].arrival_time <= current_time:
                    proc = sorted_processes[arrival_index]
                    if ps[proc.name].remaining_time > 0:
                        ready_queue.append(ps[proc.name])
                    arrival_index += 1
            
            # 如果未完成，重新加入队列
            if current_process.remaining_time > 0:
                ready_queue.append(current_process)
            else:
                current_process.completion_time = current_time
        else:
            current_time += 1
    
    calculate_metrics(list(ps.values()), original_times)

# 主函数
if __name__ == "__main__":
    processes = [
        Process('A', 0, 3),
        Process('B', 2, 6),
        Process('C', 4, 4),
        Process('D', 6, 5),
        Process('E', 8, 2)
    ]
    
    preemptive_sjf(processes)
    round_robin(processes)
