# Weekly-challenge-5-Recursion-Factorial-
Recursion occurs when a function calls itself to solve a smaller instance of the same problem.

# 🔄 Week 5: Understanding Recursion (Factorial)

## 📖 Description
For Week 5, I am stepping into one of the most elegant concepts in computer science: **Recursion**. 

Recursion occurs when a function calls itself to solve a smaller instance of the same problem. To demonstrate this, I implemented the classic **Factorial** algorithm. Mathematically, $n! = n \times (n-1)!$, which makes it a perfect candidate for a recursive approach.

## ⚙️ How it works
A robust recursive function must always contain two parts to prevent an infinite loop (which leads to a Stack Overflow):
1. **Base Case:** The condition that stops the recursion (e.g., when $n = 1$, return 1).
2. **Recursive Step:** The logic where the function calls itself with a modified, smaller input (`n - 1`).

In the provided script, I added visual tracking to output the **Call Stack** behavior directly to the console.

## 🚀 Complexity Analysis
* **Time Complexity:** $O(n)$ - The function executes exactly $n$ times before hitting the base case.
* **Space Complexity:** $O(n)$ - Unlike an iterative loop that uses $O(1)$ space, recursion adds a new frame to the Call Stack for every call. The computer must keep $n$ calls in memory simultaneously before they start resolving.

## 💻 Code Snippet
```python
def factorial(n):
    if n == 1 or n == 0: # Base Case
        return 1      
    return n * factorial(n - 1) # Recursive Call
