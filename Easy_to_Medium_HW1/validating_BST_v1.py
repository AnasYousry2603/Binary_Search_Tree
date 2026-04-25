class Node:
    def __init__(self, val=None, right=None, left=None):
        self.val = val
        self.left = left
        self.right = right
    
    
class BinaryTree:
    def __init__(self, value):
        self.root = Node(value)
    
    def print_inorder(self):
        def inorder(current):
            if not current:
                return
            
            inorder(current.left)
            print(current.val, end=' ')
            inorder(current.right)
        inorder(self.root)
    
    def add(self, value_lst, direction_lst):
        assert len(value_lst) == len(direction_lst)
        
        current = self.root
        for i, val in enumerate(value_lst):
            if direction_lst[i] == 'L':
                if not current.left:
                    current.left = Node(value_lst[i])
                else:
                    assert current.left.val == value_lst[i]
                current = current.left

            else:
                if not current.right:
                    current.right = Node(value_lst[i])
                else:
                    assert current.right.val == value_lst[i]
                current = current.right

    def _search(self, current, value):
        if not current:
            return False
        
        if current.val == value:
            return True
        
        if value > current.val:
            return self._search(current.right, value)
        return self._search(current.left, value)
    
    def insert(self, val):
        def process(current, val):
            if current.val > val:
                if not current.left:
                    current.left = Node(val)
                else:
                    process(current.left)
            elif current.val < val:
                if not current.right:
                    current.right = Node(val)
                else:
                    process(current.right)
        
        if not isinstance(val, list):
            val = [val]
        for item in val:
            process(self.root, item)

class Solution:
    # determine if this is a valid BST or no
    # try one using the inorder
    # check if it's the same order

    # An embedded case in both of them is
    # if there're duplicates return False
    # maybe this will need a dict

    # another approach
    # is to see if each node has its greater on its right
    # and its smaller on its left
    
    def inorder(self, current):
        def process(current):
            if not current:
                return
            process(current.left)
            lst.append(current)
            process(current.right)

        lst = []
        process(current)
        return lst
    
    def isValidBST(self, current):
        lst = self.inorder(current)

        for idx in range(lst):
            if lst[idx-1] > lst[idx]:
                return False
            return True