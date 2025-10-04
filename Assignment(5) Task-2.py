# Task 2: Demonstrate List Slicing

def list_slicing_demo():
    # Create a list of numbers from 1 to 10
    original_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # Extract the first five elements
    extracted_list = original_list[:5]

    # Reverse the extracted elements
    reversed_list = extracted_list[::-1]

    # Print all the required outputs
    print(f"Original List: {original_list}")
    print(f"Extracted first five elements: {extracted_list}")
    print(f"Reversed extracted elements: {reversed_list}")


# Run the functi_on
if __name__ == "__main__":
    list_slicing_demo()