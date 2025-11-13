"""
Global Phone Directory Sorting
===============================
This program implements Merge Sort and Quick Sort (divide-and-conquer) to sort
a large phone directory by name or phone number.

Divide and Conquer Strategy:
- Divide: Split the directory into smaller sub-arrays
- Conquer: Recursively sort the sub-arrays
- Combine: Merge the sorted sub-arrays (Merge Sort) or partition around pivot (Quick Sort)

Complexity Analysis:
- Both algorithms: O(n log n) average and worst case (Merge Sort), O(n log n) average (Quick Sort)
"""

import random
import json
import time
from typing import List, Dict, Tuple, Callable


class PhoneEntry:
    """Represents a phone directory entry."""
    
    def __init__(self, name: str, phone: str, country: str = "US"):
        self.name = name
        self.phone = phone
        self.country = country
    
    def __repr__(self):
        return f"PhoneEntry(name='{self.name}', phone='{self.phone}', country='{self.country}')"
    
    def __lt__(self, other):
        return self.name < other.name
    
    def __le__(self, other):
        return self.name <= other.name
    
    def __eq__(self, other):
        return self.name == other.name


def generate_phone_directory(num_entries: int = 1000000) -> List[PhoneEntry]:
    """
    Generate a test phone directory with a massive number of entries.
    
    Args:
        num_entries: Number of entries to generate
        
    Returns:
        List of PhoneEntry objects
    """
    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", 
                   "Michael", "Linda", "William", "Elizabeth", "David", "Barbara",
                   "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah",
                   "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa"]
    
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia",
                  "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez",
                  "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson",
                  "Martin", "Lee", "Thompson", "White", "Harris", "Sanchez"]
    
    countries = ["US", "UK", "CA", "AU", "DE", "FR", "IT", "ES", "JP", "CN"]
    
    directory = []
    
    for _ in range(num_entries):
        first = random.choice(first_names)
        last = random.choice(last_names)
        name = f"{first} {last}"
        
        # Generate phone number
        country_code = random.choice(countries)
        if country_code == "US":
            phone = f"+1-{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}"
        else:
            phone = f"+{random.randint(1, 99)}-{random.randint(100, 999)}-{random.randint(100000, 999999)}"
        
        directory.append(PhoneEntry(name, phone, country_code))
    
    return directory


def save_directory(directory: List[PhoneEntry], filename: str = "phone_directory.json"):
    """Save directory to JSON file."""
    data = [{"name": e.name, "phone": e.phone, "country": e.country} for e in directory]
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Directory saved to {filename} with {len(data)} entries")


def load_directory(filename: str = "phone_directory.json") -> List[PhoneEntry]:
    """Load directory from JSON file."""
    with open(filename, 'r') as f:
        data = json.load(f)
    return [PhoneEntry(e["name"], e["phone"], e["country"]) for e in data]


def merge_sort(arr: List[PhoneEntry], key_func: Callable = None) -> List[PhoneEntry]:
    """
    Merge Sort - Divide and Conquer algorithm.
    
    Divide and Conquer approach:
    - Divide: Split array into two halves
    - Conquer: Recursively sort both halves
    - Combine: Merge the two sorted halves
    
    Args:
        arr: List to sort
        key_func: Optional function to extract comparison key
        
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr
    
    # Divide: Split into two halves
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    # Conquer: Recursively sort both halves
    left = merge_sort(left, key_func)
    right = merge_sort(right, key_func)
    
    # Combine: Merge the sorted halves
    return merge(left, right, key_func)


def merge(left: List[PhoneEntry], right: List[PhoneEntry], key_func: Callable = None) -> List[PhoneEntry]:
    """Merge two sorted lists."""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if key_func:
            left_val = key_func(left[i])
            right_val = key_func(right[j])
            comparison = left_val <= right_val
        else:
            # Direct comparison using PhoneEntry's comparison methods
            comparison = left[i] <= right[j]
        
        if comparison:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: List[PhoneEntry], key_func: Callable = None) -> List[PhoneEntry]:
    """
    Quick Sort - Divide and Conquer algorithm.
    
    Divide and Conquer approach:
    - Divide: Partition array around a pivot
    - Conquer: Recursively sort left and right partitions
    - Combine: Already sorted in place (no combine step needed)
    
    Args:
        arr: List to sort
        key_func: Optional function to extract comparison key
        
    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr
    
    # Divide: Partition around pivot
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if (key_func(x) if key_func else x) < (key_func(pivot) if key_func else pivot)]
    middle = [x for x in arr if (key_func(x) if key_func else x) == (key_func(pivot) if key_func else pivot)]
    right = [x for x in arr if (key_func(x) if key_func else x) > (key_func(pivot) if key_func else pivot)]
    
    # Conquer: Recursively sort partitions
    return quick_sort(left, key_func) + middle + quick_sort(right, key_func)


def demonstrate_divide_conquer():
    """Demonstrate how Divide and Conquer works with a toy example."""
    print("=" * 60)
    print("Divide and Conquer Demonstration - Merge Sort")
    print("=" * 60)
    
    toy_directory = [
        PhoneEntry("Charlie Brown", "+1-555-1234"),
        PhoneEntry("Alice Smith", "+1-555-5678"),
        PhoneEntry("Bob Johnson", "+1-555-9012"),
        PhoneEntry("David Lee", "+1-555-3456"),
        PhoneEntry("Eve Wilson", "+1-555-7890")
    ]
    
    print("\nUnsorted directory:")
    for entry in toy_directory:
        print(f"  {entry.name}: {entry.phone}")
    
    print("\nMerge Sort Steps:")
    print("-" * 60)
    print("1. Divide: Split into smaller sub-arrays")
    print("2. Conquer: Recursively sort each sub-array")
    print("3. Combine: Merge sorted sub-arrays")
    
    sorted_dir = merge_sort(toy_directory.copy())
    
    print("\nSorted directory (by name):")
    for entry in sorted_dir:
        print(f"  {entry.name}: {entry.phone}")
    
    print("\n" + "=" * 60)


def main():
    """Main function with use cases to verify the algorithms."""
    print("Global Phone Directory Sorting - Merge Sort & Quick Sort")
    print("=" * 60)
    
    # Demonstrate Divide and Conquer
    demonstrate_divide_conquer()
    
    # Generate test directory
    print("\n" + "=" * 60)
    print("Generating test phone directory...")
    directory = generate_phone_directory(num_entries=100000)
    print(f"Generated {len(directory)} entries")
    
    # Save directory
    save_directory(directory, "phone_directory.json")
    
    # Test Case 1: Sort by name using Merge Sort
    print("\n" + "=" * 60)
    print("Test Case 1: Sort by name using Merge Sort")
    print("-" * 60)
    test_dir1 = directory[:1000].copy()  # Use subset for testing
    start = time.time()
    sorted_dir1 = merge_sort(test_dir1)
    time_merge = time.time() - start
    print(f"Sorted {len(test_dir1)} entries in {time_merge:.6f} seconds")
    print("\nFirst 5 entries:")
    for entry in sorted_dir1[:5]:
        print(f"  {entry.name}: {entry.phone}")
    print("\nLast 5 entries:")
    for entry in sorted_dir1[-5:]:
        print(f"  {entry.name}: {entry.phone}")
    
    # Verify sorted
    is_sorted = all(sorted_dir1[i].name <= sorted_dir1[i+1].name for i in range(len(sorted_dir1)-1))
    print(f"\n✓ Directory is sorted: {is_sorted}")
    
    # Test Case 2: Sort by name using Quick Sort
    print("\n" + "=" * 60)
    print("Test Case 2: Sort by name using Quick Sort")
    print("-" * 60)
    test_dir2 = directory[:1000].copy()
    start = time.time()
    sorted_dir2 = quick_sort(test_dir2)
    time_quick = time.time() - start
    print(f"Sorted {len(test_dir2)} entries in {time_quick:.6f} seconds")
    print(f"\n✓ Results match: {all(sorted_dir1[i].name == sorted_dir2[i].name for i in range(len(sorted_dir1)))}")
    
    # Test Case 3: Sort by phone number
    print("\n" + "=" * 60)
    print("Test Case 3: Sort by phone number using Merge Sort")
    print("-" * 60)
    test_dir3 = directory[:1000].copy()
    start = time.time()
    sorted_dir3 = merge_sort(test_dir3, key_func=lambda x: x.phone)
    time_phone = time.time() - start
    print(f"Sorted {len(test_dir3)} entries by phone in {time_phone:.6f} seconds")
    print("\nFirst 5 entries:")
    for entry in sorted_dir3[:5]:
        print(f"  {entry.name}: {entry.phone}")
    
    # Test Case 4: Large dataset (edge case)
    print("\n" + "=" * 60)
    print("Test Case 4: Large dataset (100,000 entries)")
    print("-" * 60)
    test_dir4 = directory.copy()
    start = time.time()
    sorted_dir4 = merge_sort(test_dir4)
    time_large = time.time() - start
    print(f"Sorted {len(test_dir4)} entries in {time_large:.6f} seconds")
    is_sorted_large = all(sorted_dir4[i].name <= sorted_dir4[i+1].name for i in range(len(sorted_dir4)-1))
    print(f"✓ Directory is sorted: {is_sorted_large}")
    
    # Complexity analysis
    print("\n" + "=" * 60)
    print("Complexity Analysis:")
    print("-" * 60)
    print("Merge Sort:")
    print("  Time Complexity: O(n log n) - worst case, average case, best case")
    print("  - Recurrence: T(n) = 2T(n/2) + O(n)")
    print("  - Using Master Theorem: a=2, b=2, f(n)=O(n)")
    print("  - n^log_b(a) = n^log₂(2) = n")
    print("  - Case 2: O(n) = O(f(n)) → T(n) = O(n log n)")
    print("  - Divide: O(1), Conquer: 2T(n/2), Combine: O(n) for merging")
    print("\nQuick Sort:")
    print("  Time Complexity: O(n log n) average case, O(n²) worst case")
    print("  - Average: T(n) = 2T(n/2) + O(n) = O(n log n)")
    print("  - Worst case (already sorted): O(n²)")
    print("  - Divide: O(n) for partitioning, Conquer: 2T(n/2) on average")
    print("\nSpace Complexity:")
    print("  Merge Sort: O(n) - needs auxiliary array for merging")
    print("  Quick Sort: O(log n) average - recursion stack depth")
    print("=" * 60)


if __name__ == "__main__":
    main()

