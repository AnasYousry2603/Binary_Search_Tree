class Node:
    def __init__(self, val=None, right=None, left=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, value):
        self.root = Node(value)

    def preorder(self):
        import collections
        nodes_deque = collections.deque()

        def process(current):
            if not current:
                return

            nodes_deque.append(current.val)
            process(current.left)
            process(current.right)

        process(self.root)
        return nodes_deque
    
    def insert(self, val):
        def process(current, val):
            if val < current.val:
                if not current.left:
                    current.left = Node(val)
                else:
                    process(current.left, val)
            
            elif val > current.val:
                if not current.right:
                    current.right = Node(val)
                else:
                    process(current.right, val)
            #else it already exists
        if not isinstance(val, list):
            val = [val]
        for item in val:
            process(self.root, item)
    
    def mn(self, cur):
        while cur and cur.left:
            cur = cur.left
        return cur.val
    
    def find_chain(self, val):
        # return a list of nodes on the path from the root to value
        def process(current, val):
            if not current:
                return False
            lst.append(current)

            if current.val == val:
                return True
            
            if val > current.val:
                return process(current.right, val)
            return process(current.left, val)

        lst = []
        if process(self.root, val):
            return lst
        return None
    
    def successor(self, target):#which is a value not a node
        ancestors = self.find_chain(target)

        if not ancestors:
            return None
        
        child = ancestors.pop()
        if child.right:
            return self.mn(child.right)
        if not ancestors:# root
            return None

        parent = ancestors.pop()
        while parent and parent.right == child:
            child = parent
            parent = None if not ancestors else ancestors.pop()
            
        if not parent:
            return None
        return parent.val

    def get_tree_from_preorder(self, nodes_deque):
        def process(nodes_deque, mn, mx):
            def is_between(nodes_deque, mn, mx):
                if not nodes_deque:
                    return False
                return mn < nodes_deque[0] < mx
            
            if not nodes_deque:
                return None
            node  = Node(nodes_deque.popleft())
            
            if is_between(nodes_deque, mn, node.val):
                node.left = process(nodes_deque, mn ,node.val)
            if is_between(nodes_deque, node.val, mx):
                node.right = process(nodes_deque, node.val, mx)
            
            return node
        tree = BinaryTree(None)
        tree.root = process(nodes_deque, float("-inf"), float("inf"))
        return tree
    
def test1():
    tree = BinaryTree(50)
    tree.insert([20, 70, 15, 45, 60, 73, 35])

    lst1 = tree.preorder()
    tree2 = tree.get_tree_from_preorder(lst1.copy())
    lst2 = tree2.preorder()

    assert lst1 == lst2


def test2():
    tree = BinaryTree(50)
    tree.insert([20, 60, 15, 45, 70, 35, 73, 14, 16, 36, 58])

    lst1 = tree.preorder()
    tree2 = tree.get_tree_from_preorder(lst1.copy())
    lst2 = tree2.preorder()

    assert lst1 == lst2


if __name__ == '__main__':
    test1()
    test2()
