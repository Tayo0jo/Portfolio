from typing import List, Tuple


class FenwickTree:
    def __init__(self, size: int) -> None:
        self.size = size
        self.tree = [0] * (size + 1)

    def add(self, index_1_based: int, delta: int) -> None:
        i = index_1_based
        while i <= self.size:
            self.tree[i] += delta
            i += i & -i

    def prefix_sum(self, index_1_based: int) -> int:
        if index_1_based <= 0:
            return 0
        s = 0
        i = index_1_based
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s


def findNumRetailers(retailers: List[List[int]], requests: List[List[int]]) -> List[int]:
    """Return, for each request point (a, b), the number of retailers (xi, yi)
    such that xi >= a and yi >= b.

    Uses an offline sweep over b descending with a Fenwick tree on xi.
    Time: O((n + q) log n), Space: O(n).
    """
    n = len(retailers)
    q = len(requests)
    if q == 0:
        return []
    if n == 0:
        return [0] * q

    # Coordinate-compress xi values
    xs = sorted({x for x, _ in retailers})
    # Map xi to 1-based index for Fenwick
    def x_to_idx(x_val: int) -> int:
        # 1-based index of exact xi in xs; only retailers' xi are used here
        import bisect
        return bisect.bisect_left(xs, x_val) + 1

    # Prepare retailers sorted by yi descending
    retailers_by_y = sorted(((y, x) for x, y in retailers), reverse=True)

    # Prepare queries sorted by b descending, while keeping original indices
    indexed_requests: List[Tuple[int, int, int]] = []
    for idx, (a, b) in enumerate(requests):
        indexed_requests.append((b, a, idx))
    indexed_requests.sort(reverse=True)  # sort by b desc, then a desc (irrelevant)

    bit = FenwickTree(len(xs))
    answers = [0] * q

    import bisect

    added_retailers = 0
    r_ptr = 0
    for b, a, qi in indexed_requests:
        # Insert all retailers with y >= b
        while r_ptr < n and retailers_by_y[r_ptr][0] >= b:
            y_val, x_val = retailers_by_y[r_ptr]
            bit.add(x_to_idx(x_val), 1)
            added_retailers += 1
            r_ptr += 1

        # Count how many inserted retailers have xi >= a
        # Find number of xs strictly < a
        less_count = bit.prefix_sum(bisect.bisect_left(xs, a))
        answers[qi] = added_retailers - less_count

    return answers


def calculateOptimalBandwidth(capacity: List[int], connectionCount: int) -> int:
    """Return the maximum total bandwidth rate for selecting connectionCount
    ordered pairs (i, j) with sum capacity[i] + capacity[j].

    Approach: sort descending. Binary search a threshold t such that the number
    of pairs with sum >= t is >= K and with sum >= t + 1 is < K. Compute the sum
    for >= t+1 and top up with (K - count_{>=t+1}) * t.
    Time: O(n log M + n), where M <= 2 * max(capacity).
    """
    n = len(capacity)
    K = connectionCount
    if n == 0 or K <= 0:
        return 0

    A = sorted(capacity, reverse=True)
    prefix = [0] * n
    prefix[0] = A[0]
    for i in range(1, n):
        prefix[i] = prefix[i - 1] + A[i]

    def count_and_sum_ge(threshold: int) -> Tuple[int, int]:
        # Count ordered pairs (i, j) with A[i] + A[j] >= threshold
        # Also compute the sum of their pair sums
        total_count = 0
        total_sum = 0
        j = n - 1  # will move non-increasingly
        for i in range(n):
            # Reduce j until condition holds or j < 0
            while j >= 0 and A[i] + A[j] < threshold:
                j -= 1
            if j < 0:
                break
            count_here = j + 1
            total_count += count_here
            total_sum += count_here * A[i] + prefix[j]
        return total_count, total_sum

    lo = 0
    hi = A[0] * 2  # maximum possible pair sum
    # Find largest t with count >= K
    while lo < hi:
        mid = (lo + hi + 1) // 2
        cnt, _ = count_and_sum_ge(mid)
        if cnt >= K:
            lo = mid
        else:
            hi = mid - 1

    t = lo
    cnt_gt, sum_gt = count_and_sum_ge(t + 1)
    # Number of pairs we still need to reach exactly K
    remaining = K - cnt_gt
    # Each of the remaining pairs contributes exactly t
    return sum_gt + remaining * t


if __name__ == "__main__":
    # Problem 1 quick checks
    retailers = [[1, 2], [2, 3], [1, 5]]
    requests = [[1, 1], [1, 4]]
    print("Problem 1 example:", findNumRetailers(retailers, requests))  # [3, 1]

    # Another sample based on the prompt's sample layout
    retailers2 = [[1, 4], [2, 4], [1, 5]]
    requests2 = [[2, 6], [1, 4]]
    print("Problem 1 sample:", findNumRetailers(retailers2, requests2))  # [0, 3]

    # Problem 2 quick checks
    capacity = [5, 3, 6]
    k = 4
    print("Problem 2 example:", calculateOptimalBandwidth(capacity, k))  # 44

    capacity2 = [4, 3, 7, 3, 6]
    k2 = 6
    print("Problem 2 sample:", calculateOptimalBandwidth(capacity2, k2))  # 74
