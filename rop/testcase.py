import os, sys
from os import popen
import exploit_q2
import exploit_q3

class HiddenPrints:
    def __enter__(self):
        self._original_stdout = sys.stdout
        sys.stdout = open(os.devnull, 'w')

    def __exit__(self, exc_type, exc_val, exc_tb):
        sys.stdout.close()
        sys.stdout = self._original_stdout


exploit_q2.construct_payload(0, 'test')

fib = [0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,
 1597,2584,4181,6765,10946,17711,28657,46368,75025,
 121393,196418,317811,514229,832040,1346269,
 2178309,3524578,5702887,9227465,14930352,24157817,
 39088169,63245986,102334155, 165580141, 267914296, 433494437,
  701408733, 1134903170, 1836311903]

print("\nFibonacci test:\n")

for i in range(0, 47):
    exploit_q2.construct_payload(i, 'test')
    output = (int(popen("cat solution_Q2 | ./rops").readlines()[-1].strip()))
    if (output != fib[i]):
        print("ERROR! i:{} exp:{} out:{}".format(i, fib[i], output))
    else:
        print("{} ok, out={}".format(i, output))

print("\nFactorial test:\n")

fact = [1,1,2,6,24,120,720,5040,40320,362880,3628800,
 39916800,479001600]

for i in range(0, 13):
    exploit_q3.construct_payload(i, 'test')
    output = (int(popen("cat solution_Q3 | ./rops").readlines()[-1].strip()))
    if (output != fact[i]):
        print("ERROR! i:{} exp:{} out:{}".format(i, fib[i], output))
    else:
        print("{} ok, out={}".format(i, output))

print("Exiting...")

with HiddenPrints():
    exploit_q2.construct_payload(12)
    exploit_q3.construct_payload(5)

print("Bye!")