
import time

from multiprocessing import Process, Queue

###################################################

DATA_DIR = r'../../beCodeHub/GNT-Arai-8/01-TheField/02-Python/02-PythonAdvanced/06-Concurrency/data/'

FILENAME_TEMPLATE = "data_part_{}.txt"

NUMBER_OF_FILES = 10

###################################################

start_time = time.perf_counter()

###################################################
###################################################

def worker(n,q):
    """
    n - number of task
    q - object Queue for results
    """

    try:
        filename = FILENAME_TEMPLATE.format(n)
        
        with open(DATA_DIR+filename, 'r') as my_file:
    
            ####################
            
            print( f'Read the file {filename}' )
            
            data = my_file.read()
            
            queue_element = (n, data)
            
            q.put(queue_element)
            
            ####################
    
    except FileNotFoundError:
        print("File not found:", DATA_DIR + filename)
    except PermissionError:
        print("Permission error:", DATA_DIR + filename)
    except OSError as e:
        print("General OS file error:", e)

        
###################################################
###################################################

if __name__ == "__main__":

    q = Queue()

    processes = []

    for i in range(1,NUMBER_OF_FILES+1):
        p = Process(target=worker, args=(i, q))
        processes.append(p)
        p.start()

    ### Here we are waiting ###
    
    for p in processes:
        p.join()

    
    queue = [q.get() for _ in range(q.qsize())]
    
###################################################
###################################################

    ### Sort queue in order to files
    
    queue.sort(key=lambda x: x[0])
    
    ### Write output file
    
    output_file_name = 'out.txt'
    
    # Clear existing file or create a new one
    f = open(output_file_name, 'w')
    f.close()
    
    # Write in order of queue
    for item in queue:
        with open(output_file_name, 'a') as output_file:
            output_file.write(item[1])
            output_file.write('\n\n')
    
    # Job done    
    print('Job comleted')        
    
    end_time = time.perf_counter()
    
    overall_time = end_time - start_time
    
    print(f"Overall time of running: {overall_time:.6f} seconds")
    
    ### 300 miliseconds !!!

