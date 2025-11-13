# Divide-and-Conquer Homework Solutions

This repository contains solutions for Homework 4 - Divide and Conquer algorithms.

## Problems Solved

1. **Word Lookup in a Large Dictionary** (`word_lookup.py`)
   - Implements binary search (divide and conquer) for efficient dictionary lookups
   - Generates test cases with massive entries
   - Complexity: O(log n)

2. **Large Matrix Multiplication** (`matrix_multiplication.py`)
   - Implements Strassen's algorithm (divide and conquer)
   - Compares with traditional O(n³) matrix multiplication
   - Generates runtime comparison plots
   - Complexity: O(n^log₂(7)) ≈ O(n^2.81)

3. **Global Phone Directory Sorting** (`phone_directory_sort.py`)
   - Implements Merge Sort and Quick Sort (divide and conquer)
   - Generates test cases with massive entries
   - Sorts by name or phone number
   - Complexity: O(n log n)

## Setup

1. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Programs

### Word Lookup
```bash
python word_lookup.py
```
- Generates a dictionary with 100,000 entries
- Saves to `dictionary.json`
- Tests various lookup scenarios including edge cases

### Matrix Multiplication
```bash
python matrix_multiplication.py
```
- Demonstrates Strassen's algorithm with toy examples
- Compares runtime with traditional method
- Generates `matrix_multiplication_comparison.png` plot

### Phone Directory Sorting
```bash
python phone_directory_sort.py
```
- Generates a phone directory with 100,000 entries
- Saves to `phone_directory.json`
- Tests sorting by name and phone number using both algorithms

## Features

- All solutions include:
  - Divide and Conquer demonstration with toy examples
  - Comprehensive test cases including edge cases
  - Detailed complexity analysis
  - Clear code comments and documentation
  - Use cases in main functions with clear output

## Requirements

- Python 3.7+
- numpy
- matplotlib
