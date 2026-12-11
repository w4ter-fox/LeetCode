"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: 'Node | None') -> 'Node | None':
        if node is None:
            return None

        copies = {}                              # 元のノード → コピーしたノード

        def dfs(cur: 'Node') -> 'Node':
            if cur in copies:                    # もうコピー済みなら、それを返す
                return copies[cur]

            clone = Node(cur.val)
            copies[cur] = clone                  # ★ 隣をたどる「前に」登録する

            for nb in cur.neighbors:
                clone.neighbors.append(dfs(nb))  # 隣のコピーをつなぐ
            return clone

        return dfs(node)