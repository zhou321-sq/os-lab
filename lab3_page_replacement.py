# 实验三：页面置换算法
import random
from collections import OrderedDict, deque

TOTAL_INSTRUCTIONS = 400
TOTAL_PAGES = 40
PAGE_SIZE = 10

def generate_instruction_sequence():
    """生成随机指令序列"""
    sequence = []
    i = 0
    
    while i < TOTAL_INSTRUCTIONS:
        # 随机指令
        sequence.append(random.randint(0, TOTAL_INSTRUCTIONS - 1))
        i += 1
        
        if i >= TOTAL_INSTRUCTIONS: break
        
        # 顺序执行
        sequence.append((sequence[-1] + 1) % TOTAL_INSTRUCTIONS)
        i += 1
        
        if i >= TOTAL_INSTRUCTIONS: break
        
        # 前地址指令
        front = random.randint(0, sequence[-1])
        sequence.append(front)
        i += 1
        
        if i >= TOTAL_INSTRUCTIONS: break
        
        # 顺序执行
        sequence.append((sequence[-1] + 1) % TOTAL_INSTRUCTIONS)
        i += 1
    
    return sequence

def get_page_number(instruction):
    """指令转页号"""
    return instruction // PAGE_SIZE

def lru_algorithm(memory_pages, instruction_sequence):
    """LRU算法"""
    memory = OrderedDict()
    hit_count = 0
    
    print(f"\n{'='*60}")
    print(f"LRU算法 (内存页框={memory_pages})")
    print(f"{'='*60}")
    
    for i, instruction in enumerate(instruction_sequence):
        page_num = get_page_number(instruction)
        
        if page_num in memory:
            # 命中
            memory.move_to_end(page_num)
            hit_count += 1
            if i < 15:  # 只显示前15条
                print(f"指令{instruction:3d} (页{page_num:2d}): ✅ 命中")
        else:
            # 缺页
            evicted = None
            if len(memory) >= memory_pages:
                evicted = next(iter(memory))
                memory.pop(evicted)
            
            memory[page_num] = 1
            
            if i < 15:
                if evicted is not None:
                    print(f"指令{instruction:3d} (页{page_num:2d}): ❌ 缺页 → 淘汰{evicted:2d}, 调入{page_num:2d}")
                else:
                    print(f"指令{instruction:3d} (页{page_num:2d}): ❌ 缺页 → 调入{page_num:2d}")
    
    hit_rate = hit_count / len(instruction_sequence) * 100
    print(f"\nLRU命中率: {hit_count}/{len(instruction_sequence)} = {hit_rate:.2f}%")
    return hit_rate

def improved_clock_algorithm(memory_pages, instruction_sequence):
    """改进Clock算法"""
    # [页号, 访问位, 修改位]
    memory = [[-1, 0, 0] for _ in range(memory_pages)]
    hand = 0
    hit_count = 0
    
    print(f"\n{'='*60}")
    print(f"改进Clock算法 (内存页框={memory_pages})")
    print(f"{'='*60}")
    
    for i, instruction in enumerate(instruction_sequence):
        page_num = get_page_number(instruction)
        
        # 查找是否命中
        found = -1
        for j in range(memory_pages):
            if memory[j][0] == page_num:
                found = j
                hit_count += 1
                memory[j][1] = 1
                if i < 15:
                    print(f"指令{instruction:3d} (页{page_num:2d}): ✅ 命中 (A=1)")
                break
        
        if found == -1:
            # 缺页
            replaced = False
            while not replaced:
                if memory[hand][0] == -1:
                    # 空页框
                    memory[hand] = [page_num, 1, 0]
                    if i < 15:
                        print(f"指令{instruction:3d} (页{page_num:2d}): ❌ 缺页 → 调入空页框{hand}")
                    hand = (hand + 1) % memory_pages
                    replaced = True
                elif memory[hand][1] == 0:
                    # (0,0)或(0,1)：淘汰
                    old_page = memory[hand][0]
                    memory[hand] = [page_num, 1, 0]
                    if i < 15:
                        print(f"指令{instruction:3d} (页{page_num:2d}): ❌ 缺页 → 淘汰{old_page:2d}, 调入{page_num:2d} (页框{hand})")
                    hand = (hand + 1) % memory_pages
                    replaced = True
                else:
                    # (1,0)或(1,1)：访问位清零
                    memory[hand][1] = 0
                    if i < 15:
                        print(f"扫描页框{hand}: 页{memory[hand][0]}访问位清零")
                    hand = (hand + 1) % memory_pages
    
    hit_rate = hit_count / len(instruction_sequence) * 100
    print(f"\nClock命中率: {hit_count}/{len(instruction_sequence)} = {hit_rate:.2f}%")
    return hit_rate

def main():
    print("操作系统实验三：页面置换算法")
    print(f"指令总数: {TOTAL_INSTRUCTIONS}, 页面大小: {PAGE_SIZE}条指令")
    print("=" * 60)
    
    # 生成指令序列
    instructions = generate_instruction_sequence()
    
    print("生成的指令序列（前20条）:")
    print(" ".join([f"{x:3d}" for x in instructions[:20]]))
    print("...\n")
    
    # 测试不同内存容量
    results = []
    for pages in range(4, 41, 4):
        print(f"\n{'#'*60}")
        print(f"# 内存容量: {pages} 页")
        print(f"{'#'*60}")
        
        hit_lru = lru_algorithm(pages, instructions)
        hit_clock = improved_clock_algorithm(pages, instructions)
        results.append((pages, hit_lru, hit_clock))
    
    # 汇总表格
    print("\n\n" + "="*60)
    print("📊 命中率汇总表格")
    print("="*60)
    print(f"{'内存页数':<10} {'LRU算法':<15} {'Clock算法':<15}")
    print("-" * 40)
    for pages, hit_lru, hit_clock in results:
        print(f"{pages:<10} {hit_lru:<15.2f} {hit_clock:<15.2f}")

if __name__ == "__main__":
    main()
