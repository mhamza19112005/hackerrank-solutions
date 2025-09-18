# Question: Alphabet Rangoli
# link : https://www.hackerrank.com/challenges/alphabet-rangoli/problem?isFullScreen=true
#Answer:
def print_rangoli(size):
    import string
    alphabet = string.ascii_lowercase

    lines = []
    for i in range(size):
        left = alphabet[size-1:i:-1]
        center = alphabet[i]
        right = alphabet[i+1:size]
        row = '-'.join(left + center + right)
        width = 4 * size - 3  
        lines.append(row.center(width, '-'))

    full_rangoli = lines[::-1] + lines[1:]
    
    print('\n'.join(full_rangoli))
