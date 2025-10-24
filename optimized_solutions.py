import heapq
from collections import defaultdict

def calculateOptimalBandwidth(capacity, connectionCount):
    """
    Optimized version for calculating maximum total bandwidth.
    
    Time Complexity: O(connectionCount * log(connectionCount))
    Space Complexity: O(connectionCount)
    
    This uses a priority queue to efficiently find the top connectionCount pairs
    with the highest bandwidth sums.
    """
    n = len(capacity)
    if n == 0 or connectionCount <= 0:
        return 0

    # Sort in descending order for optimal pair generation
    A = sorted(capacity, reverse=True)
    
    # Use max-heap (implemented with negatives in Python's min-heap)
    heap = []
    visited = set()
    
    # Start with the maximum possible pair
    heapq.heappush(heap, (-(A[0] + A[0]), 0, 0))
    visited.add((0, 0))
    
    total = 0
    count = 0
    max_pairs = min(connectionCount, n * n)
    
    while heap and count < max_pairs:
        neg_sum, i, j = heapq.heappop(heap)
        total += -neg_sum
        count += 1
        
        # Add adjacent pairs to explore
        candidates = [(i + 1, j), (i, j + 1)]
        for ni, nj in candidates:
            if ni < n and nj < n and (ni, nj) not in visited:
                visited.add((ni, nj))
                heapq.heappush(heap, (-(A[ni] + A[nj]), ni, nj))
    
    return total


def findNumRetailers(retailers, requests):
    """
    Optimized version for finding retailer counts.
    
    Given constraints:
    - n, q ≤ 7.5 × 10⁴
    - retailers[i][1] ≤ 100 (y-coordinate is small!)
    - requests[j][1] ≤ 100 (y-coordinate is small!)
    
    We can optimize by grouping retailers by y-coordinate and using
    binary search or sorting for x-coordinates.
    """
    # Group retailers by y-coordinate since y is bounded by 100
    retailers_by_y = defaultdict(list)
    for x, y in retailers:
        retailers_by_y[y].append(x)
    
    # Sort x-coordinates for each y-group for binary search
    for y in retailers_by_y:
        retailers_by_y[y].sort()
    
    result = []
    
    for req_x, req_y in requests:
        count = 0
        
        # Check all y-coordinates that can deliver to req_y
        for y in range(req_y, 101):  # y can be at most 100
            if y in retailers_by_y:
                # Count retailers at this y-level that can deliver to req_x
                # We need retailers with x >= req_x
                x_coords = retailers_by_y[y]
                
                # Binary search to find first retailer with x >= req_x
                left, right = 0, len(x_coords)
                while left < right:
                    mid = (left + right) // 2
                    if x_coords[mid] >= req_x:
                        right = mid
                    else:
                        left = mid + 1
                
                # All retailers from 'left' to end can deliver
                count += len(x_coords) - left
        
        result.append(count)
    
    return result


def findNumRetailersSimple(retailers, requests):
    """
    Simple O(n*q) solution - still efficient for given constraints.
    This might be faster in practice due to lower constant factors.
    """
    result = []
    
    for req_x, req_y in requests:
        count = 0
        for ret_x, ret_y in retailers:
            if req_x <= ret_x and req_y <= ret_y:
                count += 1
        result.append(count)
    
    return result


# Performance testing
def performance_test():
    """Test with larger inputs to verify performance"""
    import time
    import random
    
    print("Performance Testing:")
    
    # Test bandwidth calculation with larger input
    print("\n1. Bandwidth Calculation Performance:")
    large_capacity = [random.randint(1, 100000) for _ in range(1000)]
    connection_count = 5000
    
    start_time = time.time()
    result = calculateOptimalBandwidth(large_capacity, connection_count)
    end_time = time.time()
    
    print(f"   Capacity size: {len(large_capacity)}")
    print(f"   Connection count: {connection_count}")
    print(f"   Result: {result}")
    print(f"   Time taken: {end_time - start_time:.4f} seconds")
    
    # Test retailer finding with larger input
    print("\n2. Retailer Finding Performance:")
    large_retailers = [[random.randint(1, 1000000000), random.randint(1, 100)] for _ in range(10000)]
    large_requests = [[random.randint(0, 1000000000), random.randint(0, 100)] for _ in range(1000)]
    
    # Test simple version
    start_time = time.time()
    result1 = findNumRetailersSimple(large_retailers, large_requests)
    end_time = time.time()
    simple_time = end_time - start_time
    
    # Test optimized version
    start_time = time.time()
    result2 = findNumRetailers(large_retailers, large_requests)
    end_time = time.time()
    optimized_time = end_time - start_time
    
    print(f"   Retailers count: {len(large_retailers)}")
    print(f"   Requests count: {len(large_requests)}")
    print(f"   Simple version time: {simple_time:.4f} seconds")
    print(f"   Optimized version time: {optimized_time:.4f} seconds")
    print(f"   Results match: {result1 == result2}")
    print(f"   Speedup: {simple_time / optimized_time:.2f}x" if optimized_time > 0 else "N/A")


# Test functions from original file
def test_bandwidth():
    """Test the calculateOptimalBandwidth function with provided examples"""
    print("Testing calculateOptimalBandwidth:")
    
    # Test case 1: From problem description
    capacity1 = [5, 3, 6]
    connectionCount1 = 4
    result1 = calculateOptimalBandwidth(capacity1, connectionCount1)
    print(f"Test 1: capacity={capacity1}, connectionCount={connectionCount1}")
    print(f"Expected: 44, Got: {result1}")
    
    # Test case 2: From sample input
    capacity2 = [4, 3, 7, 3, 6]
    connectionCount2 = 6
    result2 = calculateOptimalBandwidth(capacity2, connectionCount2)
    print(f"Test 2: capacity={capacity2}, connectionCount={connectionCount2}")
    print(f"Expected: 74, Got: {result2}")
    
    # Edge cases
    print(f"Edge case - empty capacity: {calculateOptimalBandwidth([], 5)}")
    print(f"Edge case - zero connections: {calculateOptimalBandwidth([1, 2, 3], 0)}")
    

def test_retailers():
    """Test both retailer functions with provided examples"""
    print("\nTesting findNumRetailers:")
    
    # Test case 1: From problem description
    retailers1 = [[1, 2], [2, 3], [1, 5]]
    requests1 = [[1, 1], [1, 4]]
    
    result1_simple = findNumRetailersSimple(retailers1, requests1)
    result1_optimized = findNumRetailers(retailers1, requests1)
    
    print(f"Test 1: retailers={retailers1}, requests={requests1}")
    print(f"Expected: [3, 1], Simple: {result1_simple}, Optimized: {result1_optimized}")
    
    # Test case 2: From sample input
    retailers2 = [[1, 4], [2, 4], [1, 5]]
    requests2 = [[2, 6], [1, 4]]
    
    result2_simple = findNumRetailersSimple(retailers2, requests2)
    result2_optimized = findNumRetailers(retailers2, requests2)
    
    print(f"Test 2: retailers={retailers2}, requests={requests2}")
    print(f"Expected: [0, 3], Simple: {result2_simple}, Optimized: {result2_optimized}")


if __name__ == "__main__":
    test_bandwidth()
    test_retailers()
    performance_test()