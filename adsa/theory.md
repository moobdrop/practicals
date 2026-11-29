1. Practical 1:
    ## Procedure:
    1. Open the Python IDE and create a new file named exp1.py.
    2. Name the three rods Source (A), Auxiliary (B) and Destination (C). Initially all n disks are on rod A in decreasing order of size.
    3. Define a recursive function tower_of_hanoi(n, source, auxiliary, destination).
    4. Base case: if n = 1, move the single disk directly from source to destination and print the move.
    5. Recursive case: (a) move the top n – 1 disks from source to auxiliary using destination; (b) move disk n from source to destination; (c) move the n – 1 disks from auxiliary to destination using source.
    6. Maintain a counter that is incremented on every move.
    7. Call the function for n = 3, execute the program and verify that the total number of moves equals 2³ – 1 = 7.
    8. Note that the recurrence T(n) = 2T(n – 1) + 1 gives a time complexity of O(2ⁿ).

    ## Time Complexity
    1. Tower of Hanoi: O(2ⁿ) as each disk must be moved at least once.

2. Practical 2:
    ## Procedure:
    1. Open Python IDE and create a file named exp2.py.
    2. Create a Node class with key, left, right, and height.
    3. Implement BST insertion by placing smaller keys on the left and larger keys on the right.
    4. Implement AVL insertion like BST insertion, then update node heights.
    5. Calculate the balance factor using:
    6. Balance Factor = Height(left) – Height(right)
        Balance the AVL tree using four rotations:
        LL – Right rotation
        RR – Left rotation
        LR – Left rotation followed by right rotation
        RL – Right rotation followed by left rotation
    7. Insert the keys 10, 20, 30, 40, 50, 25 into both trees.
    8. Display inorder, preorder, root, and height of both trees.
    9. Compare the results.

    ## Time Complexity
    1. BST: O(h), worst case O(n) for a skewed tree.
    2. AVL: O(log n) because the tree remains balanced.

3. Practical 3:
    ## Procedure:
    1. Open Python IDE and create a file named exp3.py.
    2. Represent the heap using a list. For index i, left child is 2i + 1 and right child is 2i + 2.
    3. Define heapify(arr, n, i) to compare a node with its children and swap it with the largest child if needed.
    4. Build a Max Heap by calling heapify() from the last non-leaf node to the root.
    5. Swap the root (largest element) with the last element and reduce the heap size.
    6. Call heapify() again and repeat until the heap size becomes 1.
    7. Execute the program and print the heap after each extraction.
    8. Record the final sorted output.

    ## Time Complexity
    1. Heap Building: O(n)
    2. Heap Sort: O(n log n) in all cases.
    3. Space Complexity: O(1) extra space.

4. Practical 4:
    ## Procedure:
    1. Open the Python IDE and create a new file named exp4.py.
    2. Read the number of vertices (n) and the list of edges from the user.
    3. Create an n × n matrix and initialize all elements with 0.
    4. For every edge (u, v), set matrix[u][v] = 1. For an undirected graph, also set matrix[v][u] = 1.
    5. Print the adjacency matrix with row and column labels.
    6. For an undirected graph, calculate the degree of each vertex by adding the values in its row.
    7. For a directed graph:
        Out-degree: Sum of values in the row.
        In-degree: Sum of values in the column.
    8. Check whether an edge (u, v) exists by checking if matrix[u][v] == 1.
    9. Run the program for both directed and undirected graphs and observe the output.

5. Practical 5:
    ## Procedure:
    1. Open the Python IDE and create a new file named exp5.py.
    2. Represent the graph using an adjacency matrix for Prim's algorithm and a list of edges (u, v, weight) for Kruskal's algorithm.
    3. Prim's Algorithm: Start from vertex 0 with key value 0 and set all other vertex keys to infinity.
    4. Select the vertex with the minimum key that is not yet included in the MST.
    5. Add the selected vertex to the MST and update the keys and parent values of its adjacent vertices if a smaller edge is found.
    6. Kruskal's Algorithm: Sort all edges in increasing order of their weights and initialize a Disjoint Set (Union-Find) for all vertices.
    7. Select edges one by one. Add an edge to the MST only if it does not form a cycle, then combine the two sets.
    8. Repeat until the MST contains V - 1 edges.
    9. Print the selected edges and total cost for both algorithms.
    10. Compare both results and verify that their total costs are equal.

    ## Time Complexity
    1. Prim's Algorithm (Adjacency Matrix): O(V²)
    2. Kruskal's Algorithm: O(E log E)
    3. Space Complexity: O(V²) for Prim's adjacency matrix and O(V + E) for Kruskal's algorithm.

6. Practical 6:
    ## Procedure:
    1. Open the Python IDE and create a new file named exp6.py.
    2. Merge Sort – Divide: Divide the list into two halves using the middle index.
    3. Merge Sort – Conquer and Combine: Recursively sort both halves and merge them into one sorted list using the merge() function by selecting the smaller element first.
    4. Quick Sort – Partition: Select the last element as the pivot and arrange smaller or equal elements before it and larger elements after it.
    5. Quick Sort – Recursion: Recursively apply Quick Sort to the left and right parts of the pivot.
    6. Create an unsorted list and sort it using both Merge Sort and Quick Sort.
    7. Print the sorted lists and execute the program.
    8. Record the output and compare the time and space complexities of both algorithms.

    ## Time Complexity
    1. Merge Sort:
        - Best Case: O(n log n)
        - Worst Case: O(n log n)
    2. Quick Sort:
        - Best Case: O(n log n)
        - Worst Case: O(n²)

    ## Space Complexity
    1. Merge Sort: O(n) for the temporary arrays used in merging. (Requires extra space for merging.)
    2. Quick Sort: O(log n) for the recursive stack space in the average (Sorts the list in place and generally uses less extra space.)

7. Practical 7:
    ## Procedure: 
    1. Open the Python IDE and create a new file named exp7.py.
    2. Represent the chessboard using a one-dimensional list called board, where board[row] stores the column position of the queen.
    3. Define the is_safe(board, row, col) function to check whether a queen can be placed safely without attacking any previously placed queen.
    4. Define the recursive function solve(board, row, n, solutions).
    5. If row == n, store the completed solution.
    6. Otherwise, try placing a queen in every column of the current row. If the position is safe, place the queen and move to the next row.
    7. If no solution is found, remove the queen using backtracking and try the next column.
    8. Run the program for N = 4 and print all solutions as chessboards.
    9. Run the program for N = 8, print the first solution and the total number of solutions.
    10. Verify that N = 4 has 2 solutions and N = 8 has 92 solutions.

    ## Time Complexity
    1. Worst-case Time Complexity: O(N!)

    ## Space Complexity
    1. Space Complexity: O(N) for the recursion and board, excluding stored solutions.

8. Practical 8:
    ## Procedure:
    1. Open the Python IDE and create a new file named exp8.py.
    2. Naive Algorithm: Check the pattern at every possible position in the text by comparing characters one by one.
    3. If all characters match, report the starting position of the pattern in the text.
    4. KMP – Preprocessing: Create the LPS (Longest Proper Prefix which is also Suffix) array for the given pattern.
    5. KMP – Searching: Compare text and pattern characters using two indexes, i and j.
    6. If characters match, move both indexes forward. If they do not match, use the LPS array to avoid unnecessary comparisons.
    7. When the complete pattern is found, print its starting index and continue searching for other matches.
    8. Count the number of character comparisons made by both algorithms.
    9. Execute the program using a sample text and pattern and record the output.
    10. Compare the results and time complexities of both algorithms.

    ## Time Complexity
    1. Naive: O((n − m + 1) × m) 
    2. KMP: O(n + m)

    ## Space Complexity
    1. Naive: O(1)
    2. KMP: O(m) for the LPS array.
    
**Naive Algorithm: May perform repeated character comparisons.**
**KMP Algorithm: Uses the LPS array to reduce unnecessary comparisons.**
