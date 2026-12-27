import numpy as np

def max_with_count_1d(arr):
    # It returns (max, number_of_comparions) -> for k elements, it does (k-1) comparisons
    m = arr[0]
    ops = 0
    for v in arr[1:]:
        ops += 1
        if v > m:
            m = v
    return m, ops

def dilate_1d_horizontal_count(I, M):
    # Window radius: es. M=3 -> r=1, M=5 -> r=2, ...
    r = M // 2  
    I = I.astype(float, copy=False) 

    # Pad left and right by r columns with -inf so border windows do not affect maxima
    P = np.pad(I, ((0, 0), (r, r)), mode='constant', constant_values=-np.inf) 
    # Allocate output array
    out = np.empty_like(I, dtype=float) 

    # Counts the exact number of comparisons used by the max operator
    ops = 0
    H, W = I.shape
    for y in range(H):
        for x in range(W):
            # Extract the horizontal window of length M centered at (y, x)
            window = P[y, x:x+M]
            # The max over M values requires (M - 1) comparisons
            out[y, x], c = max_with_count_1d(window)
            ops += c
    return out, ops

def dilate_1d_vertical_count(I, M):
    r = M // 2
    I = I.astype(float, copy=False)

    P = np.pad(I, ((r, r), (0, 0)), mode='constant', constant_values=-np.inf)  
    out = np.empty_like(I, dtype=float)

    ops = 0
    H, W = I.shape
    for y in range(H):
        for x in range(W):
            window = P[y:y+M, x]
            out[y, x], c = max_with_count_1d(window)
            ops += c
    return out, ops

def dilate_square_direct_count(I, M):
    r = M // 2
    I = I.astype(float, copy=False)

    P = np.pad(I, ((r, r), (r, r)), mode='constant', constant_values=-np.inf)  
    out = np.empty_like(I, dtype=float)

    ops = 0
    H, W = I.shape
    for y in range(H):
        for x in range(W):
            # The max over M*M values requires (M*M - 1) comparisons
            window = P[y:y+M, x:x+M].ravel()
            out[y, x], c = max_with_count_1d(window)
            ops += c
    return out, ops

def dilate_square_separable_count(I, M):
    # Separable implementation: first a vertical Mx1 dilation, then a horizontal 1xM dilation.
    tmp, ops1 = dilate_1d_vertical_count(I, M)
    out, ops2 = dilate_1d_horizontal_count(tmp, M)
    return out, (ops1 + ops2)

if __name__ == "__main__":
    # Test parameters: N is image size (NxN), M is structuring element size 
    # odd M -> well-defined centered window
    N, M = 64, 11  

    # Create a random grayscale test image with values in [0, 255]
    # Convert to float to be compatible with -inf padding.
    I = np.random.randint(0, 256, size=(N, N)).astype(float)

    # Compute dilation in two ways and count comparisons
    A, opsA = dilate_square_direct_count(I, M)
    B, opsB = dilate_square_separable_count(I, M)

    # Verify the two outputs match
    print("Outputs equal?", np.allclose(A, B))
    print("Counted ops (direct):    ", opsA)
    print("Counted ops (separable): ", opsB)

    # Compare counted operations with the theoretical formulas
    print("Formula direct:   ", N*N*(M*M - 1))
    print("Formula separable:", N*N*(2*M - 2))
