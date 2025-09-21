import heapq
from typing import List, Tuple


def min_merge_cost(cables: List[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Calculates the minimum total cost of connecting cables and returns the sequence of merges.

    Parameters
    ----------
    cables : List[int]
    Cable lengths (non-negative numbers).

    Returns
    -------
    total_cost : int
    Minimum total cost.
    merges : List[Tuple[int, int, int]]
    List of merge steps as tuples (cable1, cable2, merged_length), where
    cable1 and cable2 are the two smallest lengths, merged_length = cable1 + cable2 is the cost of the current merge.
    The order corresponds to sequential operations.
    """
    if not cables:
        return 0, []
    if len(cables) == 1:
        return 0, []

    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0
    merges: List[Tuple[int, int, int]] = []

    while len(heap) > 1:
        cable1 = heapq.heappop(heap)
        cable2 = heapq.heappop(heap)
        merged_length = cable1 + cable2
        total_cost += merged_length
        merges.append((cable1, cable2, merged_length))
        heapq.heappush(heap, merged_length)

    return total_cost, merges
