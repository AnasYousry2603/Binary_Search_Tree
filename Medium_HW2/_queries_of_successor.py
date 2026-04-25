class Node:
    def __init__(self, val=None, right=None, left=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root):
        self.root = Node(root)
    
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
    
    def successor_queries(self, deque):
        """
        return a list of tuple of each element and it's successor
        develop a function that finds all 
        and stops when it finds what it needs
        not as before to make a complete traversal 

        1) Stop as eary as possible
        2) no parent node
        3) don't retrieve a chain of ancestors

        Tip:
        we know that the inorder traversal already moves to our successor
        Why don't we catch it once it finds it?
        
        The code is an Adaptation/Modification dor our search function
        """
        traversal, answer = [], []
        def process(current):
            # we first do the inorder processing as normal
            # the left, the processing, the right
            if not current or not deque:
                return
            
            if deque[0] < current.val:
                process(current.left)

            if deque and traversal and traversal[-1] == deque[0]:
                # if the last added value is the target value
                # then we found one of the successors
                answer.append[deque[0], current.val]
                deque.popleft()
                #we here catch the inorder traversal
            
            traversal.append(current.val)

            if deque and deque[0] >= current.val:
                process(current.right)
                # Observe >= not just >: If target equal the cur data
                #and we have right, then the successor is the right
                # Trace the root (e.g. 50)
        
        process(self.root)
        return answer

        

if __name__ == '__main__':

    tree = BinaryTree(50)
    lst = [20, 70, 15, 45, 60, 73, 35]
    tree.insert(lst)

    lst.append(50)
    lst = sorted(lst)

    import collections
    nodes_queue = collections.deque()

    for val in lst:
        nodes_queue.append(val)

    print(tree.successor_queries(nodes_queue))
    # [(15, 20), (20, 35), (35, 45), (45, 50),
    # (50, 60), (60, 70), (70, 73)]