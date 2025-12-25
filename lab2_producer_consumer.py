# 实验二：生产者消费者问题
import threading
import time
import random
from queue import Queue

class ProducerConsumerSystem:
    def __init__(self, buffer_size=5):
        self.buffer = Queue(maxsize=buffer_size)  # 自动同步的缓冲区
        self.buffer_size = buffer_size
        
        # 统计
        self.produced = 0
        self.consumed = 0
        self.lock = threading.Lock()
    
    def producer(self, producer_id):
        """生产者"""
        while True:
            item = random.randint(1, 100)
            
            # 生产产品（显示当前缓冲区占用）
            current_size = self.buffer.qsize()
            print(f"➕ 生产者 {producer_id}: 生产产品 {item} " +
                  f"(缓冲区: {current_size}/{self.buffer_size})", end="")
            
            self.buffer.put(item)  # 满了会阻塞
            
            with self.lock:
                self.produced += 1
                total = self.produced
            
            print(f" → 放入成功 [总产量: {total}]")
            time.sleep(random.uniform(0.5, 1.5))
    
    def consumer(self, consumer_id):
        """消费者"""
        while True:
            # 消费前显示缓冲区状态
            current_size = self.buffer.qsize()
            print(f"➖ 消费者 {consumer_id}: (缓冲区: {current_size}/{self.buffer_size})", end="")
            
            item = self.buffer.get()  # 空了会阻塞
            
            with self.lock:
                self.consumed += 1
                total = self.consumed
            
            print(f" 取出产品 {item} → 消费成功 [总消费: {total}]")
            time.sleep(random.uniform(1, 2.5))

def main():
    # 创建系统（缓冲区大小K=5）
    system = ProducerConsumerSystem(buffer_size=5)
    
    print("=" * 50)
    print("操作系统实验二：生产者-消费者问题")
    print("=" * 50)
    print(f"缓冲区容量: {system.buffer_size} 个产品")
    print("运行10秒自动停止...\n")
    
    # 创建2个生产者和2个消费者
    threads = []
    
    for i in range(2):
        t = threading.Thread(target=system.producer, args=(i+1,))
        t.daemon = True
        threads.append(t)
        t.start()
    
    for i in range(2):
        t = threading.Thread(target=system.consumer, args=(i+1,))
        t.daemon = True
        threads.append(t)
        t.start()
    
    # 运行10秒
    time.sleep(10)
    print("\n" + "=" * 50)
    print(f"演示结束！最终统计 - 生产: {system.produced}, 消费: {system.consumed}")
    print("=" * 50)

if __name__ == "__main__":
    main()
