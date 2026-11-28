import sys

def main():
    # Read all inputs from standard input at once for speed
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    v = [int(x) for x in input_data[1:n+1]]

    # Sort the list in non-decreasing order
    v.sort()

    # Print each element on a new line
    print('\n'.join(map(str, v)))

if __name__ == '__main__':
    main()