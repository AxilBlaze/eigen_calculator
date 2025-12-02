import numpy as np
import sys

def get_eigen_properties(matrix_input):
    """
    Calculates eigenvalues and eigenvectors for a given matrix.
    
    Args:
        matrix_input (list of lists or np.array): The input matrix.
        
    Returns:
        dict: A dictionary containing 'eigenvalues', 'eigenvectors', 
              and 'status' (success/error).
    """
    result = {
        "status": "success",
        "eigenvalues": None,
        "eigenvectors": None,
        "message": ""
    }

    try:
        # 1. Convert input to a NumPy array for efficient processing
        # This handles list of lists, tuples, etc.
        if matrix_input is None:
            raise ValueError("Input cannot be None.")
            
        A = np.array(matrix_input)

        # 2. Check if the array is empty
        if A.size == 0:
            raise ValueError("Input matrix is empty.")

        # 3. Check Dimensions
        # Eigenvalues only exist for square matrices (N x N)
        if A.ndim != 2:
             raise ValueError(f"Input must be 2-dimensional. Current dimensions: {A.ndim}")
             
        rows, cols = A.shape
        if rows != cols:
            raise ValueError(f"Matrix must be square. Received dimensions: {rows}x{cols}")

        # 4. Check for Non-Numeric entries
        # NumPy usually handles this on creation, but we ensure the type is valid
        if not np.issubdtype(A.dtype, np.number):
            raise TypeError("Matrix must contain only numeric values.")

        # 5. Calculation
        # np.linalg.eig returns:
        # w: The eigenvalues
        # v: The normalized (unit "length") eigenvectors
        vals, vecs = np.linalg.eig(A)

        result["eigenvalues"] = vals
        result["eigenvectors"] = vecs
        result["message"] = "Calculation successful."

    except np.linalg.LinAlgError as e:
        result["status"] = "error"
        result["message"] = f"Linear Algebra Error: {e}"
    except ValueError as e:
        result["status"] = "error"
        result["message"] = f"Value Error: {e}"
    except TypeError as e:
        result["status"] = "error"
        result["message"] = f"Type Error: {e}"
    except Exception as e:
        result["status"] = "error"
        result["message"] = f"Unexpected Error: {e}"

    return result

def print_results(test_name, result):
    """Helper function to print results cleanly."""
    print(f"--- Test Case: {test_name} ---")
    if result["status"] == "success":
        print("Status: Success")
        print("Eigenvalues:")
        # We round for display clarity, though actual values retain precision
        print(np.round(result["eigenvalues"], 4)) 
        print("\nEigenvectors (column-wise):")
        print(np.round(result["eigenvectors"], 4))
    else:
        print(f"Status: Failed")
        print(f"Reason: {result['message']}")
    print("\n")


# TEST CASES
if __name__ == "__main__":
    
    # 1. Standard Real Symmetric Matrix
    # It should result in real eigenvalues
    mat_standard = [[2, 0,3], [0, 3,0], [3,0,2]]
    print_results("Standard 2x2 Diagonal", get_eigen_properties(mat_standard))

    # 2. Matrix with Complex Eigenvalues (Rotation Matrix 90 degrees)
    # It should result in complex eigenvalues
    mat_complex = [[0, -1], [1, 0]]
    print_results("Rotation Matrix (Complex Roots)", get_eigen_properties(mat_complex))

    # 3. Singular Matrix
    # It should have at least one 0 eigenvalue
    mat_singular = [[1, 1], [1, 1]]
    print_results("Singular Matrix", get_eigen_properties(mat_singular))

    # 4. Identity Matrix
    # It should have repeated eigenvalues (Degenerate)
    mat_identity = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    print_results("Identity Matrix 3x3", get_eigen_properties(mat_identity))

    # 5. Exception Test: Non-Square Matrix
    mat_rect = [[1, 2, 3], [4, 5, 6]]
    print_results("Non-Square Matrix", get_eigen_properties(mat_rect))

    # 6. Exception Test: Invalid Data Types
    mat_strings = [[1, "two"], [3, 4]]
    print_results("Matrix with Strings", get_eigen_properties(mat_strings))