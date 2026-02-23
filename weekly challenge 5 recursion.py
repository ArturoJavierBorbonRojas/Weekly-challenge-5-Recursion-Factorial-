# Weekly challenge 5: Recursion (Factorial)
# Author: Ing. Arturo Javier Borbon Rojas

import numpy as np

# 1. Generate a random small number (kept small to visualize the stack clearly)
n = np.random.randint(3, 8)

print("--------------------------------------------------")
print(f" 🔄 Calculating Factorial of: {n}!")
print("--------------------------------------------------")

def factorial_recursive(number, depth=0):
    # Visual indentation to represent the Call Stack
    indent = "   " * depth
    
    print(f"{indent}➡️ Calling factorial({number})...")
    
    # --- BASE CASE (The stop condition) ---
    if number == 1 or number == 0:
        print(f"{indent}🛑 Base case reached! Returning 1")
        return 1
    
    # --- RECURSIVE STEP ---
    # The function calls itself with a smaller problem
    result = number * factorial_recursive(number - 1, depth + 1)
    
    print(f"{indent}⬅️ Returning: {number} * {number-1}! = {result}")
    return result

# 2. Execute
final_result = factorial_recursive(n)

print("--------------------------------------------------")
print(f" ✅ Final Result: {n}! = {final_result}")
print("--------------------------------------------------")