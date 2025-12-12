import time

count = 0
start_time = time.time()  # Start the timer

while count < 1_000_000_000:
    count += 1

end_time = time.time()  # End the timer

print("Done")
print(f"Time taken: {end_time - start_time} seconds")
