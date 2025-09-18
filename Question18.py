# Question: String Formatting
# link : https://www.hackerrank.com/challenges/python-string-formatting/problem?isFullScreen=true
#Answer:
def print_formatted(number):
    width = len(bin(number)[2:])  
    for i in range(1, number + 1):
        dec = str(i).rjust(width)
        octal = oct(i)[2:].rjust(width)
        hexa = hex(i)[2:].upper().rjust(width)
        binary = bin(i)[2:].rjust(width)
        print(f"{dec} {octal} {hexa} {binary}")