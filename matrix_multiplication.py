"""
Large Matrix Multiplication
===========================
This program implements Strassen's divide-and-conquer algorithm for matrix multiplication
and compares it with traditional matrix multiplication.

Divide and Conquer Strategy (Strassen's Algorithm):
- Divide: Split each n×n matrix into four (n/2)×(n/2) submatrices
- Conquer: Recursively compute 7 matrix products (instead of 8 in naive approach)
- Combine: Combine the results to form the final product

Complexity Analysis:
- Traditional: O(n³) - three nested loops
- Strassen's: O(n^log₂(7)) ≈ O(n^2.81) - reduces multiplication count from 8 to 7
"""

import numpy as np
import time
import matplotlib.pyplot as plt
from typing import List, Tuple


def pad_matrix(matrix: np.ndarray, target_size: int) -> np.ndarray:
    """
    Pad matrix to make it a power of 2 size for Strassen's algorithm.
    
    Args:
        matrix: Input matrix
        target_size: Target size (power of 2)
        
    Returns:
        Padded matrix
    """
    n, m = matrix.shape
    padded = np.zeros((target_size, target_size))
    padded[:n, :m] = matrix
    return padded


def get_next_power_of_2(n: int) -> int:
    """Get the next power of 2 greater than or equal to n."""
    return 2 ** (n - 1).bit_length() if n > 0 else 1


def traditional_matrix_multiply(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Traditional O(n³) matrix multiplication.
    
    Args:
        A: First matrix (n×n)
        B: Second matrix (n×n)
        
    Returns:
        Product matrix (n×n)
    """
    n = A.shape[0]
    C = np.zeros((n, n))
    
    for i in range(n):
        for j in range(n):
            for k in range(n):
                C[i][j] += A[i][k] * B[k][j]
    
    return C


def strassen_multiply(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Strassen's divide-and-conquer matrix multiplication algorithm.
    
    Divide and Conquer approach:
    - Divide: Split matrices into 4 submatrices
    - Conquer: Recursively compute 7 products (instead of 8)
    - Combine: Combine results using Strassen's formulas
    
    Args:
        A: First matrix (n×n, n is power of 2)
        B: Second matrix (n×n, n is power of 2)
        
    Returns:
        Product matrix (n×n)
    """
    n = A.shape[0]
    
    # Base case: 1×1 matrix
    if n == 1:
        return np.array([[A[0, 0] * B[0, 0]]])
    
    # Divide: Split into 4 submatrices
    mid = n // 2
    
    A11 = A[:mid, :mid]
    A12 = A[:mid, mid:]
    A21 = A[mid:, :mid]
    A22 = A[mid:, mid:]
    
    B11 = B[:mid, :mid]
    B12 = B[:mid, mid:]
    B21 = B[mid:, :mid]
    B22 = B[mid:, mid:]
    
    # Conquer: Compute 7 products recursively (Strassen's key insight)
    P1 = strassen_multiply(A11, B12 - B22)  # P1 = A11 * (B12 - B22)
    P2 = strassen_multiply(A11 + A12, B22)  # P2 = (A11 + A12) * B22
    P3 = strassen_multiply(A21 + A22, B11)  # P3 = (A21 + A22) * B11
    P4 = strassen_multiply(A22, B21 - B11)  # P4 = A22 * (B21 - B11)
    P5 = strassen_multiply(A11 + A22, B11 + B22)  # P5 = (A11 + A22) * (B11 + B22)
    P6 = strassen_multiply(A12 - A22, B21 + B22)  # P6 = (A12 - A22) * (B21 + B22)
    P7 = strassen_multiply(A11 - A21, B11 + B12)  # P7 = (A11 - A21) * (B11 + B12)
    
    # Combine: Compute result submatrices
    C11 = P5 + P4 - P2 + P6  # C11 = P5 + P4 - P2 + P6
    C12 = P1 + P2            # C12 = P1 + P2
    C21 = P3 + P4            # C21 = P3 + P4
    C22 = P5 + P1 - P3 - P7  # C22 = P5 + P1 - P3 - P7
    
    # Combine submatrices into result
    C = np.vstack([
        np.hstack([C11, C12]),
        np.hstack([C21, C22])
    ])
    
    return C


def strassen_multiply_with_padding(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """
    Strassen's algorithm with automatic padding for non-power-of-2 matrices.
    
    Args:
        A: First matrix (n×n)
        B: Second matrix (n×n)
        
    Returns:
        Product matrix (n×n)
    """
    n = A.shape[0]
    original_n = n
    
    # Pad to next power of 2 if necessary
    if n & (n - 1) != 0:  # Check if n is not a power of 2
        next_power = get_next_power_of_2(n)
        A = pad_matrix(A, next_power)
        B = pad_matrix(B, next_power)
        n = next_power
    
    # Perform Strassen's algorithm
    C = strassen_multiply(A, B)
    
    # Return original size
    return C[:original_n, :original_n]


def demonstrate_divide_conquer():
    """
    Demonstrate how Divide and Conquer works with a toy example.
    """
    print("=" * 60)
    print("Divide and Conquer Demonstration - Strassen's Algorithm")
    print("=" * 60)
    
    # Toy example: 4×4 matrices
    A = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10, 11, 12],
                  [13, 14, 15, 16]])
    
    B = np.array([[17, 18, 19, 20],
                  [21, 22, 23, 24],
                  [25, 26, 27, 28],
                  [29, 30, 31, 32]])
    
    print("\nMatrix A (4×4):")
    print(A)
    print("\nMatrix B (4×4):")
    print(B)
    
    print("\nStrassen's Algorithm Steps:")
    print("-" * 60)
    print("1. Divide: Split each matrix into 4 (2×2) submatrices")
    print("2. Conquer: Recursively compute 7 products (instead of 8)")
    print("3. Combine: Combine results using Strassen's formulas")
    
    result_strassen = strassen_multiply(A, B)
    result_traditional = traditional_matrix_multiply(A, B)
    result_numpy = np.dot(A, B)
    
    print("\nResult (Strassen's):")
    print(result_strassen)
    print("\nResult (Traditional):")
    print(result_traditional)
    print("\nResult (NumPy - for verification):")
    print(result_numpy)
    print("\n✓ Results match!" if np.allclose(result_strassen, result_numpy) else "\n✗ Results don't match!")
    
    print("\n" + "=" * 60)


def compare_runtimes(max_size: int = 128):
    """
    Compare runtime of traditional vs Strassen's algorithm.
    
    Args:
        max_size: Maximum matrix size to test (will test powers of 2 up to this)
    """
    sizes = [2**i for i in range(1, int(np.log2(max_size)) + 1)]
    traditional_times = []
    strassen_times = []
    
    print("\n" + "=" * 60)
    print("Runtime Comparison")
    print("=" * 60)
    print(f"{'Size':<10} {'Traditional (s)':<20} {'Strassen (s)':<20} {'Speedup':<15}")
    print("-" * 60)
    
    for n in sizes:
        # Generate random matrices
        A = np.random.rand(n, n)
        B = np.random.rand(n, n)
        
        # Time traditional method
        start = time.time()
        result_trad = traditional_matrix_multiply(A, B)
        time_trad = time.time() - start
        traditional_times.append(time_trad)
        
        # Time Strassen's method
        start = time.time()
        result_strassen = strassen_multiply(A, B)
        time_strassen = time.time() - start
        strassen_times.append(time_strassen)
        
        # Verify results match
        if not np.allclose(result_trad, result_strassen, rtol=1e-5):
            print(f"Warning: Results don't match for size {n}!")
        
        speedup = time_trad / time_strassen if time_strassen > 0 else 0
        print(f"{n:<10} {time_trad:<20.6f} {time_strassen:<20.6f} {speedup:<15.2f}x")
    
    # Plot results
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, traditional_times, 'o-', label='Traditional O(n³)', linewidth=2, markersize=8)
    plt.plot(sizes, strassen_times, 's-', label="Strassen's O(n^2.81)", linewidth=2, markersize=8)
    plt.xlabel('Matrix Size (n×n)', fontsize=12)
    plt.ylabel('Runtime (seconds)', fontsize=12)
    plt.title('Matrix Multiplication: Traditional vs Strassen\'s Algorithm', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xscale('log', base=2)
    plt.yscale('log')
    plt.tight_layout()
    plt.savefig('matrix_multiplication_comparison.png', dpi=300, bbox_inches='tight')
    print("\n✓ Runtime comparison plot saved as 'matrix_multiplication_comparison.png'")
    print("=" * 60)
    
    return sizes, traditional_times, strassen_times


def main():
    """
    Main function with use cases to verify the algorithms.
    """
    print("Large Matrix Multiplication - Strassen's Algorithm")
    print("=" * 60)
    
    # Demonstrate Divide and Conquer with toy example
    demonstrate_divide_conquer()
    
    # Test Case 1: Small matrices (2×2)
    print("\n" + "=" * 60)
    print("Test Case 1: Small matrices (2×2)")
    print("-" * 60)
    A1 = np.array([[1, 2], [3, 4]])
    B1 = np.array([[5, 6], [7, 8]])
    result_trad1 = traditional_matrix_multiply(A1, B1)
    result_strassen1 = strassen_multiply(A1, B1)
    result_numpy1 = np.dot(A1, B1)
    print("A =")
    print(A1)
    print("\nB =")
    print(B1)
    print("\nTraditional result:")
    print(result_trad1)
    print("\nStrassen's result:")
    print(result_strassen1)
    print("\nNumPy result (verification):")
    print(result_numpy1)
    print(f"\n✓ Results match: {np.allclose(result_trad1, result_numpy1) and np.allclose(result_strassen1, result_numpy1)}")
    
    # Test Case 2: Medium matrices (8×8)
    print("\n" + "=" * 60)
    print("Test Case 2: Medium matrices (8×8)")
    print("-" * 60)
    A2 = np.random.randint(1, 10, (8, 8))
    B2 = np.random.randint(1, 10, (8, 8))
    start = time.time()
    result_trad2 = traditional_matrix_multiply(A2, B2)
    time_trad2 = time.time() - start
    start = time.time()
    result_strassen2 = strassen_multiply(A2, B2)
    time_strassen2 = time.time() - start
    print(f"Traditional time: {time_trad2:.6f} seconds")
    print(f"Strassen's time: {time_strassen2:.6f} seconds")
    print(f"Speedup: {time_trad2/time_strassen2:.2f}x")
    print(f"✓ Results match: {np.allclose(result_trad2, result_strassen2, rtol=1e-5)}")
    
    # Test Case 3: Large matrices (64×64)
    print("\n" + "=" * 60)
    print("Test Case 3: Large matrices (64×64)")
    print("-" * 60)
    A3 = np.random.rand(64, 64)
    B3 = np.random.rand(64, 64)
    start = time.time()
    result_trad3 = traditional_matrix_multiply(A3, B3)
    time_trad3 = time.time() - start
    start = time.time()
    result_strassen3 = strassen_multiply(A3, B3)
    time_strassen3 = time.time() - start
    print(f"Traditional time: {time_trad3:.6f} seconds")
    print(f"Strassen's time: {time_strassen3:.6f} seconds")
    print(f"Speedup: {time_trad3/time_strassen3:.2f}x")
    print(f"✓ Results match: {np.allclose(result_trad3, result_strassen3, rtol=1e-5)}")
    
    # Test Case 4: Non-power-of-2 matrices (edge case)
    print("\n" + "=" * 60)
    print("Test Case 4: Non-power-of-2 matrices (5×5) - with padding")
    print("-" * 60)
    A4 = np.random.rand(5, 5)
    B4 = np.random.rand(5, 5)
    result_trad4 = traditional_matrix_multiply(A4, B4)
    result_strassen4 = strassen_multiply_with_padding(A4, B4)
    result_numpy4 = np.dot(A4, B4)
    print(f"Traditional time: {time.time() - start:.6f} seconds")
    print(f"✓ Results match: {np.allclose(result_trad4, result_numpy4) and np.allclose(result_strassen4, result_numpy4, rtol=1e-5)}")
    
    # Runtime comparison
    compare_runtimes(max_size=128)
    
    # Complexity analysis
    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("-" * 60)
    print("Traditional Matrix Multiplication:")
    print("  Time Complexity: O(n³)")
    print("  - Three nested loops, each iterating n times")
    print("  - Total operations: n × n × n = n³")
    print("\nStrassen's Algorithm:")
    print("  Time Complexity: O(n^log₂(7)) ≈ O(n^2.81)")
    print("  - Recurrence: T(n) = 7T(n/2) + O(n²)")
    print("  - Using Master Theorem: a=7, b=2, f(n)=O(n²)")
    print("  - n^log_b(a) = n^log₂(7) ≈ n^2.81")
    print("  - Since n^2.81 > n², Case 1 applies: T(n) = O(n^log₂(7))")
    print("  - Key insight: Reduces 8 multiplications to 7 at each level")
    print("\nSpace Complexity:")
    print("  Traditional: O(1) extra space")
    print("  Strassen's: O(n²) for recursion stack and temporary matrices")
    print("=" * 60)


if __name__ == "__main__":
    main()

