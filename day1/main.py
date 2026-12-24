# print("Hello world")

# with open("log.txt","w") as f:
#     print("App started", file=f)
#     print("User logged in", file=f)
    
    
    
# import time
# print("Step 1...", flush=True)
# time.sleep(1)
# print("Step 2...", flush=True)
# time.sleep(1)
# print("Done!", flush=True)



temp = int(input("Enter temp in Celsius"))
f = (temp * 9//5) + 32

print('=' * 40)
print("Temperature Converter")
print('=' * 40)
print(f"Celsius:      {temp}")
print(f"Fahrenheit:    {f}")
