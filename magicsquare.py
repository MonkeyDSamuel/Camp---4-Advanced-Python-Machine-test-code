def generate_magic_square(n):
    if n < 3:
        raise ValueError("n must be >= 3")
    if n % 2 == 1:
        # Siamese method for odd n
        magic = [[0]*n for _ in range(n)]
        num = 1
        i, j = 0, n // 2
        while num <= n * n:
            magic[i][j] = num
            num += 1
            new_i, new_j = (i - 1) % n, (j + 1) % n
            if magic[new_i][new_j]:
                i = (i + 1) % n
            else:
                i, j = new_i, new_j
        return magic

    elif n % 4 == 0:
        # Strachey method for doubly even n (n divisible by 4)
        magic = [[(n*y)+x+1 for x in range(n)] for y in range(n)]
        for i in range(n):
            for j in range(n):
                if ((i % 4 == j % 4) or ((i + j) % 4 == 3)):
                    magic[i][j] = n*n + 1 - magic[i][j]
        return magic

    else:
        # Singly even n (n even, not divisible by 4)
        # LUX method - basic implementation
        half = n // 2
        sub_square = generate_magic_square(half)
        magic = [[0]*n for _ in range(n)]
        # Populate 4 sub-squares:
        for i in range(half):
            for j in range(half):
                magic[i][j] = sub_square[i][j]
                magic[i + half][j] = sub_square[i][j] + 2 * half * half
                magic[i][j + half] = sub_square[i][j] + 3 * half * half
                magic[i + half][j + half] = sub_square[i][j] + half * half
        # Swap columns
        k = (n - 2) // 4
        for i in range(n):
            for j in range(n):
                pass  # No action needed for initialization
        for i in range(half):
            for j in range(k):
                magic[i][j], magic[i+half][j] = magic[i+half][j], magic[i][j]
        for i in range(half):
            for j in range(n - k + 1, n):
                magic[i][j], magic[i+half][j] = magic[i+half][j], magic[i][j]
        # Central column
        j = k
        magic[k][j], magic[k+half][j] = magic[k+half][j], magic[k][j]
        return magic

def print_magic_square(square):
    n = len(square)
    for row in square:
        print(" ".join(str(x).rjust(len(str(n*n))) for x in row))

# Example usage
n = int(input("Enter n (>=3): "))
if n < 3:
    print("n must be >=3")
else:
    sq = generate_magic_square(n)
    print_magic_square(sq)
