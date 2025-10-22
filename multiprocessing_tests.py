
import time

from multiprocessing import Process

##################################

BIG_COUNT = 100300100

##################################

start_time = time.perf_counter()


def worker(n):
    
    print( f"Process {n} start" )
    x = 0
    for i in range(BIG_COUNT):
        x += i*i
    print( f"Process {n} finish" )

##################################

if __name__ == "__main__":
    
    p1 = Process(target=worker, args=(1,))
    p2 = Process(target=worker, args=(2,))
    p3 = Process(target=worker, args=(3,))
    p4 = Process(target=worker, args=(4,))

    p1.start()
    p2.start()
    p3.start()
    p4.start()

    p1.join()
    p2.join()
    p3.join()
    p4.join()

##################################

    # Job done    
    print('Job comleted')        
    
    end_time = time.perf_counter()
    
    overall_time = end_time - start_time
    
    print(f"Overall time of running: {overall_time:.6f} seconds")
