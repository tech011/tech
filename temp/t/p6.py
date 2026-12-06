# 6 – Binary Search Tree (BST)

# 1. Aim - To implement a Binary Search Tree (BST) using Python and perform insertion, deletion, searching, 
# and tree traversal operations: inorder, preorder, and postorder.



# Binary Search Tree (BST) Operations

class Node:
      def __init__(self, data):
            self.data = data
            self.left = None
            self.right = None


# Insert a node
def insert(root, value):
      if root is None:
            return Node(value)

      if value < root.data:
            root.left = insert(root.left, value)

      elif value > root.data:
            root.right = insert(root.right, value)

      else:
            print("Duplicate value not allowed.")

      return root


# Search for a node
def search(root, key):
    if root is None:
        return False

    if key == root.data:
        return True

    elif key < root.data:
        return search(root.left, key)

    else:
        return search(root.right, key)


# Find the minimum node in a subtree
def find_min(root):
    while root.left is not None:
        root = root.left
    return root


# Delete a node
def delete(root, key):
    if root is None:
        return None

    if key < root.data:
        root.left = delete(root.left, key)

    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        # Case 1: No child
        if root.left is None and root.right is None:
            return None

        # Case 2: Only right child
        elif root.left is None:
            return root.right

        # Case 2: Only left child
        elif root.right is None:
            return root.left

        # Case 3: Two children
        else:
            successor = find_min(root.right)
            root.data = successor.data
            root.right = delete(root.right, successor.data)

    return root


# Inorder: Left, Root, Right
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# Preorder: Root, Left, Right
def preorder(root):
    if root is not None:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


# Postorder: Left, Right, Root
def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


# Menu-driven program
root = None

while True:
    print("\n\n--- BINARY SEARCH TREE MENU ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Inorder Traversal")
    print("5. Preorder Traversal")
    print("6. Postorder Traversal")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        value = int(input("Enter value to insert: "))
        root = insert(root, value)

    elif choice == "2":
        value = int(input("Enter value to delete: "))

        if search(root, value):
            root = delete(root, value)
            print(value, "deleted successfully.")
        else:
            print("Value not found.")

    elif choice == "3":
        value = int(input("Enter value to search: "))

        if search(root, value):
            print(value, "found in BST.")
        else:
            print(value, "not found in BST.")

    elif choice == "4":
        if root is None:
            print("BST is empty.")
        else:
            print("Inorder Traversal:", end=" ")
            inorder(root)
            print()

    elif choice == "5":
        if root is None:
            print("BST is empty.")
        else:
            print("Preorder Traversal:", end=" ")
            preorder(root)
            print()

    elif choice == "6":
        if root is None:
            print("BST is empty.")
        else:
            print("Postorder Traversal:", end=" ")
            postorder(root)
            print()

    elif choice == "7":
        print("Program terminated.")
        break

    else:
        print("Invalid choice. Please try again.")








2. Theory
Tree is a non-linear data structure that consists of nodes connected through edges.

A Binary Tree is a tree in which each node can have at most two children:
- Left Child
- Right Child

Binary Search Tree is a binary tree in which:
- Left subtree contains values smaller than the root.
- Right subtree contains values greater than the root.
- Duplicate values are not allowed in this practical.



Algorithm 1: Insert a Node
1. Start.
2. If ROOT == None, create a new node and return it.
3. If VALUE < ROOT.data, recursively insert into the left subtree.
4. If VALUE > ROOT.data, recursively insert into the right subtree.
5. If the value already exists, display "Duplicate value not allowed."
6. Return ROOT.
7. Stop.

Algorithm 2: Search for a Node
1. Start.
2. If ROOT == None, return False.
3. If KEY == ROOT.data, return True.
4. If KEY < ROOT.data, search the left subtree.
5. Otherwise, search the right subtree.
6. Return the search result.
7. Stop.

Algorithm 3: Delete a Node
1. Start.
2. If ROOT == None, return None.
3. If KEY < ROOT.data, delete from the left subtree.
4. If KEY > ROOT.data, delete from the right subtree.
5. Otherwise, the node is found:
   - Case 1: Leaf node: Return None.
   - Case 2: One child: Return the existing child.
   - Case 3: Two children: Find the inorder successor (smallest value in the right subtree), copy its value to the current node, and delete the successor.
6. Return the updated root.
7. Stop.

Algorithm 4: Inorder Traversal
1. Start.
2. If ROOT != None:
   - Traverse the left subtree.
   - Display ROOT.data.
   - Traverse the right subtree.
3. Stop.

Algorithm 5: Preorder Traversal
1. Start.
2. If ROOT != None:
   - Display ROOT.data.
   - Traverse the left subtree.
   - Traverse the right subtree.
3. Stop.

Algorithm 6: Postorder Traversal
1. Start.
2. If ROOT != None:
   - Traverse the left subtree.
   - Traverse the right subtree.
   - Display ROOT.data.
3. Stop.