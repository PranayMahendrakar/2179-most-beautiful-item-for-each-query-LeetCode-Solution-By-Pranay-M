class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        # Sort items by price, then precompute max beauty up to each price
        # Binary search for each query
        # Time: O(n log n + m log n), Space: O(n)
        
        # Sort by price
        items.sort()
        
        # Precompute maximum beauty up to each index
        max_beauty_at = []
        max_so_far = 0
        for price, beauty in items:
            max_so_far = max(max_so_far, beauty)
            max_beauty_at.append((price, max_so_far))
        
        def binary_search(query):
            # Find rightmost price <= query
            left, right = 0, len(max_beauty_at) - 1
            result = 0
            while left <= right:
                mid = (left + right) // 2
                if max_beauty_at[mid][0] <= query:
                    result = max_beauty_at[mid][1]
                    left = mid + 1
                else:
                    right = mid - 1
            return result
        
        return [binary_search(q) for q in queries]