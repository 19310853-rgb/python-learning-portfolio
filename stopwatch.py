import time

while True:
    print("Hello, do you want to start the stopwatch?")
    start_time  =  time.time()
    input("Press Enter to start timer...")
    input()
    input("You started the stopwatch!!")
    end_time = time.time()
    elapsed = end_time - start_time
    print(f"Elapsed time: {elapsed:.2f} seconds")
