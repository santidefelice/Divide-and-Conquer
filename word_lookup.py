"""
Word Lookup in a Large Dictionary
==================================
This program implements binary search (divide and conquer) for efficient word lookups
in a sorted dictionary.

Divide and Conquer Strategy:
- Divide: Compare the target word with the middle word in the dictionary
- Conquer: Recursively search in the appropriate half (left or right)
- Combine: Return the result (word found or not found)

Complexity Analysis:
- Time Complexity: O(log n) where n is the number of dictionary entries
  - At each step, we eliminate half of the remaining search space
  - Recurrence: T(n) = T(n/2) + O(1) = O(log n)
- Space Complexity: O(1) for iterative version, O(log n) for recursive version
  (due to recursion stack)
"""

import random
import string
import json
from typing import Dict, Optional, Tuple


def generate_dictionary(num_entries: int = 100000) -> Dict[str, str]:
    """
    Generate a test dictionary with a massive number of entries.
    
    Args:
        num_entries: Number of dictionary entries to generate
        
    Returns:
        Dictionary mapping words to their definitions
    """
    dictionary = {}
    
    # Generate random words
    for _ in range(num_entries):
        # Generate word of random length (3-15 characters)
        word_length = random.randint(3, 15)
        word = ''.join(random.choices(string.ascii_lowercase, k=word_length))
        
        # Ensure uniqueness
        while word in dictionary:
            word = ''.join(random.choices(string.ascii_lowercase, k=word_length))
        
        # Generate a simple definition
        definition = f"Definition of {word}: A word meaning something related to {word}."
        dictionary[word] = definition
    
    return dictionary


def save_dictionary(dictionary: Dict[str, str], filename: str = "dictionary.json"):
    """Save dictionary to a JSON file."""
    sorted_dict = dict(sorted(dictionary.items()))
    with open(filename, 'w') as f:
        json.dump(sorted_dict, f, indent=2)
    print(f"Dictionary saved to {filename} with {len(sorted_dict)} entries")


def load_dictionary(filename: str = "dictionary.json") -> Dict[str, str]:
    """Load dictionary from a JSON file."""
    with open(filename, 'r') as f:
        return json.load(f)


def binary_search_iterative(words: list, target: str) -> Optional[int]:
    """
    Iterative binary search for word lookup.
    
    Divide and Conquer approach:
    - Divide: Check middle element
    - Conquer: Search in left or right half
    - Combine: Return index if found
    
    Args:
        words: Sorted list of words
        target: Word to search for
        
    Returns:
        Index of the word if found, None otherwise
    """
    left, right = 0, len(words) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if words[mid] == target:
            return mid
        elif words[mid] < target:
            left = mid + 1  # Search in right half
        else:
            right = mid - 1  # Search in left half
    
    return None


def binary_search_recursive(words: list, target: str, left: int = 0, right: int = None) -> Optional[int]:
    """
    Recursive binary search for word lookup.
    
    Divide and Conquer approach:
    - Divide: Check middle element
    - Conquer: Recursively search in appropriate half
    - Combine: Return index if found
    
    Args:
        words: Sorted list of words
        target: Word to search for
        left: Left boundary of search space
        right: Right boundary of search space
        
    Returns:
        Index of the word if found, None otherwise
    """
    if right is None:
        right = len(words) - 1
    
    # Base case: search space exhausted
    if left > right:
        return None
    
    # Divide: find middle
    mid = (left + right) // 2
    
    # Conquer: check middle and recurse
    if words[mid] == target:
        return mid
    elif words[mid] < target:
        return binary_search_recursive(words, target, mid + 1, right)  # Right half
    else:
        return binary_search_recursive(words, target, left, mid - 1)  # Left half


def lookup_word(dictionary: Dict[str, str], word: str) -> Tuple[bool, Optional[str]]:
    """
    Look up a word in the dictionary using binary search.
    
    Args:
        dictionary: Dictionary mapping words to definitions
        word: Word to look up
        
    Returns:
        Tuple of (found: bool, definition: Optional[str])
    """
    words = sorted(list(dictionary.keys()))
    
    # Use iterative binary search
    index = binary_search_iterative(words, word)
    
    if index is not None:
        return True, dictionary[words[index]]
    else:
        return False, None


def demonstrate_divide_conquer():
    """
    Demonstrate how Divide and Conquer works with a toy example.
    """
    print("=" * 60)
    print("Divide and Conquer Demonstration - Binary Search")
    print("=" * 60)
    
    # Toy example
    toy_dict = {
        'apple': 'A red fruit',
        'banana': 'A yellow fruit',
        'cherry': 'A red berry',
        'date': 'A sweet fruit',
        'elderberry': 'A dark berry',
        'fig': 'A sweet fruit',
        'grape': 'A small fruit'
    }
    
    words = sorted(list(toy_dict.keys()))
    target = 'date'
    
    print(f"\nSorted dictionary: {words}")
    print(f"Target word: '{target}'")
    print("\nBinary Search Steps (Divide and Conquer):")
    print("-" * 60)
    
    left, right = 0, len(words) - 1
    step = 1
    
    while left <= right:
        mid = (left + right) // 2
        print(f"Step {step}: Check middle element at index {mid} = '{words[mid]}'")
        
        if words[mid] == target:
            print(f"  ✓ Found '{target}' at index {mid}!")
            print(f"  Definition: {toy_dict[words[mid]]}")
            break
        elif words[mid] < target:
            print(f"  '{words[mid]}' < '{target}' → Search in RIGHT half (indices {mid+1} to {right})")
            left = mid + 1
        else:
            print(f"  '{words[mid]}' > '{target}' → Search in LEFT half (indices {left} to {mid-1})")
            right = mid - 1
        
        step += 1
    
    print("\n" + "=" * 60)


def main():
    """
    Main function with use cases to verify the algorithm.
    """
    print("Word Lookup in a Large Dictionary - Binary Search")
    print("=" * 60)
    
    # Demonstrate Divide and Conquer with toy example
    demonstrate_divide_conquer()
    
    # Generate or load dictionary
    print("\n" + "=" * 60)
    print("Generating test dictionary...")
    dictionary = generate_dictionary(num_entries=100000)
    
    # Save dictionary
    save_dictionary(dictionary, "dictionary.json")
    
    # Sort dictionary keys for binary search
    sorted_words = sorted(list(dictionary.keys()))
    print(f"Dictionary sorted. Total entries: {len(sorted_words)}")
    
    # Test Case 1: Search for existing word (middle of dictionary)
    print("\n" + "=" * 60)
    print("Test Case 1: Search for existing word (middle)")
    print("-" * 60)
    test_word1 = sorted_words[len(sorted_words) // 2]
    found1, definition1 = lookup_word(dictionary, test_word1)
    print(f"Searching for: '{test_word1}'")
    print(f"Result: {'✓ FOUND' if found1 else '✗ NOT FOUND'}")
    if found1:
        print(f"Definition: {definition1}")
    
    # Test Case 2: Search for existing word (beginning)
    print("\n" + "=" * 60)
    print("Test Case 2: Search for existing word (beginning)")
    print("-" * 60)
    test_word2 = sorted_words[0]
    found2, definition2 = lookup_word(dictionary, test_word2)
    print(f"Searching for: '{test_word2}'")
    print(f"Result: {'✓ FOUND' if found2 else '✗ NOT FOUND'}")
    if found2:
        print(f"Definition: {definition2}")
    
    # Test Case 3: Search for existing word (end)
    print("\n" + "=" * 60)
    print("Test Case 3: Search for existing word (end)")
    print("-" * 60)
    test_word3 = sorted_words[-1]
    found3, definition3 = lookup_word(dictionary, test_word3)
    print(f"Searching for: '{test_word3}'")
    print(f"Result: {'✓ FOUND' if found3 else '✗ NOT FOUND'}")
    if found3:
        print(f"Definition: {definition3}")
    
    # Test Case 4: Search for non-existing word (edge case)
    print("\n" + "=" * 60)
    print("Test Case 4: Search for non-existing word (edge case)")
    print("-" * 60)
    test_word4 = "nonexistentwordxyz"
    found4, definition4 = lookup_word(dictionary, test_word4)
    print(f"Searching for: '{test_word4}'")
    print(f"Result: {'✓ FOUND' if found4 else '✗ NOT FOUND'}")
    if not found4:
        print("Word not found in dictionary (expected behavior)")
    
    # Test Case 5: Search for word that would be in middle alphabetically
    print("\n" + "=" * 60)
    print("Test Case 5: Search for word in middle alphabetically")
    print("-" * 60)
    test_word5 = "middleword"
    found5, definition5 = lookup_word(dictionary, test_word5)
    print(f"Searching for: '{test_word5}'")
    print(f"Result: {'✓ FOUND' if found5 else '✗ NOT FOUND'}")
    
    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("-" * 60)
    print("Time Complexity: O(log n)")
    print("  - At each step, we eliminate half of the search space")
    print("  - Recurrence: T(n) = T(n/2) + O(1)")
    print("  - Using Master Theorem: a=1, b=2, f(n)=O(1)")
    print("  - Case 2: O(n^log_b(a)) = O(1) = O(f(n)) → T(n) = O(log n)")
    print("\nSpace Complexity: O(1) for iterative, O(log n) for recursive")
    print("  - Iterative: Only uses constant extra space")
    print("  - Recursive: Uses O(log n) space for recursion stack")
    print("=" * 60)


if __name__ == "__main__":
    main()

