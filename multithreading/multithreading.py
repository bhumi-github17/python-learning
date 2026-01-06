# multithreading 
import threading,time

def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Numbers:{i}")
    
def print_letters():
    for letter in "abcde":
        time.sleep(2)
        print(f"Letter:{letter}")

#create thread
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)        
                      
t = time.time()
#start thread
t1.start()
t2.start()

#wait for thread to complete
t1.join()
t2.join()

finish = time.time()-t
print(finish)

