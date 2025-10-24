import heapq

def calculateOptimalBandwidth(capacity, connectionCount):
    """
    Calculate the maximum total bandwidth by selecting optimal pairs of data centers.
    
    Args:
        capacity: List of bandwidth capacities for each data center
        connectionCount: Number of data streams to route
    
    Returns:
        Maximum total bandwidth achievable
    """
    # Handle trivial cases
    n = len(capacity)
    if n == 0 or connectionCount <= 0:
        return 0

    # Sort descending to make largest sums come from small indices
    A = sorted(capacity, reverse=True)

    # Use a max-heap implemented via negatives for Python's heapq
    # Store (-sum, i, j) where sum = A[i] + A[j]
    visited = set()
    heap = []
    heapq.heappush(heap, (-(A[0] + A[0]), 0, 0))
    visited.add((0, 0))

    total = 0
    count = 0
    # Cap connectionCount to n*n if desired (problem constraints)
    max_pairs = min(connectionCount, n * n)

    while heap and count < max_pairs:
        negsum, i, j = heapq.heappop(heap)
        total += -negsum
        count += 1

        # Push (i+1, j) if valid and not visited
        if i + 1 < n and (i + 1, j) not in visited:
            visited.add((i + 1, j))
            heapq.heappush(heap, (-(A[i + 1] + A[j]), i + 1, j))
        
        # Push (i, j+1) if valid and not visited
        if j + 1 < n and (i, j + 1) not in visited:
            visited.add((i, j + 1))
            heapq.heappush(heap, (-(A[i] + A[j + 1]), i, j + 1))

    return total


def findNumRetailers(retailers, requests):
    """
    Find the number of retailers that can deliver to each requested location.
    
    A retailer at (xi, yi) can deliver to point (a, b) if:
    0 <= a <= xi and 0 <= b <= yi
    
    Args:
        retailers: List of [x, y] coordinates for each retailer
        requests: List of [a, b] coordinates for each query point
    
    Returns:
        List of integers representing the count of retailers that can deliver to each request
    """
    result = []
    
    for request_x, request_y in requests:
        count = 0
        for retailer_x, retailer_y in retailers:
            # Check if the request point is within the retailer's delivery rectangle
            if 0 <= request_x <= retailer_x and 0 <= request_y <= retailer_y:
                count += 1
        result.append(count)
    
    return result


# Test functions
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
    """Test the findNumRetailers function with provided examples"""
    print("\nTesting findNumRetailers:")
    
    # Test case 1: From problem description
    retailers1 = [[1, 2], [2, 3], [1, 5]]
    requests1 = [[1, 1], [1, 4]]
    result1 = findNumRetailers(retailers1, requests1)
    print(f"Test 1: retailers={retailers1}, requests={requests1}")
    print(f"Expected: [3, 1], Got: {result1}")
    
    # Test case 2: From sample input
    retailers2 = [[1, 4], [2, 4], [1, 5]]
    requests2 = [[2, 6], [1, 4]]
    result2 = findNumRetailers(retailers2, requests2)
    print(f"Test 2: retailers={retailers2}, requests={requests2}")
    print(f"Expected: [0, 3], Got: {result2}")


if __name__ == "__main__":
    test_bandwidth()
    test_retailers()