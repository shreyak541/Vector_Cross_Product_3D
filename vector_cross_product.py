def cross_product(A, B):
    return (
        A[1]*B[2] - A[2]*B[1],   # i component
        A[2]*B[0] - A[0]*B[2],   # j component
        A[0]*B[1] - A[1]*B[0]    # k component
    )

print("            Vector Cross Product (3D) Calculator            ")
print("------------------------------------------------------------")

A = list(map(int, input("Enter vector A (x y z): ").split()))
B = list(map(int, input("Enter vector B (x y z): ").split()))

if len(A) != 3 or len(B) != 3:
    raise ValueError("You must enter exactly 3 numbers for each vector (x y z).")

result = cross_product(A, B)

print("Cross Product (A × B):", result)
