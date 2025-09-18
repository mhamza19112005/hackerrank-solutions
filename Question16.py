# Question: Text Wrap
# link : https://www.hackerrank.com/challenges/text-wrap/problem?isFullScreen=true
#Answer:

def wrap(string, max_width):
    return textwrap.fill(string, width=max_width)
