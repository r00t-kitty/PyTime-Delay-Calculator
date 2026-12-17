import time

print('--------- Calculating the delay of the "time.sleep()" function ---------\n')

nbSeconds = input('Please enter a timer (only numbers or "info" for information) : ')

if(nbSeconds == 'info'):
    print('\n	Calculator for the delay of the "time.sleep()" function from the "time" library in Python\n	Version 1.0\n	17.12.2026\n	The level of imprecision may vary depending on the execution environments')
    input('	Press Enter to exit...')
    exit(1)

try:
    nbSeconds = int(nbSeconds)
except:
    print("Conversion Error")
    input('Press Enter to exit...')
    exit(2)

round = 1
result1 = 0
result2 = 0
result3 = 0

while(round <= 3):
    print("\n\nLoop : ", round, "/ 3\n")
    actualSecond = 1
    timeTemp = time.time()

    while(actualSecond <= nbSeconds):
        print("Seconds elapsed : ", actualSecond)
        print(time.time())                            
        time.sleep(1)
        actualSecond = actualSecond + 1

    if(round == 1):
        result1 = time.time() - timeTemp - nbSeconds
        print("\nDelay : ", result1)
    elif(round == 2):
        result2 = time.time() - timeTemp - nbSeconds    # Delay Calculs (prob can be optimized)
        print("\nDelay : ", result2)
    elif(round == 3):
        result3 = time.time() - timeTemp - nbSeconds
        print("\nDelay : ", result3)

    round = round + 1

print("\nDelay : ", result1, result2, result3)
print("Average delay on", nbSeconds, "second(s) : ", (result1 + result2 + result3) / 3, "\n")

input("Press Enter to exit...")
    
