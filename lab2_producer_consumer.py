# 实验二：进程的同步与排斥（生产者-消费者）
import threading, time, random

K = 5
buf = [None]*K
in_, out = 0, 0
mutex = threading.Semaphore(1)
empty = threading.Semaphore(K)
full = threading.Semaphore(0)
stop = False

def producer(id_, name):
    global in_, stop
    for i in range(5):
        item = random.randint(1,20)
        empty.acquire()
        mutex.acquire()
        buf[in_] = item
        print(f"{name}生产商品{item}")
        print(f"{name}将第{in_+1}个物品放在了仓库{in_}")
        in_ = (in_+1)%K
        mutex.release()
        full.release()
        time.sleep(0.1)
    print(f"{name}无物品可生产，退出")

def consumer(id_, name):
    global out, stop
    cnt = 0
    while cnt < 5:
        if full.acquire(timeout=0.5):
            mutex.acquire()
            item = buf[out]
            print(f"{name}从仓库{out}取走商品{item}")
            out = (out+1)%K
            mutex.release()
            empty.release()
            cnt += 1
            time.sleep(0.1)
        else:
            break
    print(f"{name}无物品可消费，退出")

ths = []
ths.append(threading.Thread(target=producer, args=(1,'生产者')))
ths.append(threading.Thread(target=consumer, args=(1,'消费者')))
for t in ths: t.start()
for t in ths: t.join()
