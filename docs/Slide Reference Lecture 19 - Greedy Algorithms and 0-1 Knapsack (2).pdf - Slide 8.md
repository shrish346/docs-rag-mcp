# **Slide Reference: Lecture 19 - Greedy Algorithms and 0-1 Knapsack (2).pdf - Slide 8**
Question: Which of the following statements about greedy algorithms is FALSE? Greedy algorithms…
- A. are usually easy to design.
- B. are usually easy to prove correct.
- C. are usually easy to analyze.
- D. are often used as approximation algorithms when an “optimal” solution to a problem takes too long (e.g., 2^n).
- E. All the above are false.



Answer: B. are usually easy to prove correct. (Greedy algorithms are notoriously difficult to prove correct).

---

**Slide Reference: Lecture 19 - Greedy Algorithms and 0-1 Knapsack (2).pdf - Slide 21**
Question: Based on your intuition, do you think the 0/1 Knapsack problem has optimal substructure?
- A. Absolutely
- B. Definitely not
- C. Honestly, I don’t understand optimal substructure yet



Answer: A. Absolutely

---

**Slide Reference: Lecture 19 - Greedy Algorithms and 0-1 Knapsack (2).pdf - Slide 37**
Question: Do you think we can find an approach for the 0/1 Knapsack problem that exhibits the Greedy Choice Property (GCP)?
- A. Sure. We should keep trying.
- B. Definitely not.
- C. I'm just getting optimal substructure...still clueless about this greedy choice property.



Answer: B. Definitely not.

---

**Slide Reference: Lecture 20 - Greedy Algorithms Fractional Knapsack (1).pdf - Slide 12**
Question: Does the fractional knapsack problem have optimal substructure?
- A. Indeed, it does.
- B. Nope. It does not.
- C. I'm still not there with this optimal substructure stuff.



Answer: A. Indeed, it does.

---

**Slide Reference: Lecture 20 - Greedy Algorithms Fractional Knapsack (1).pdf - Slide 20**
Question: Does our approach to the fractional knapsack problem of prioritizing an item’s true value exhibit the greedy choice property?
- A. We absolutely nailed it.
- B. I believe I can break it if I had more time.
- C. I honestly have no idea.



Answer: A. We absolutely nailed it.

---

**Slide Reference: Lecture 20 - Greedy Algorithms Fractional Knapsack (1).pdf - Slide 31**
Question: What's the running time of our greedy algorithm for fractional knapsack?
- A. Θ(n)
- B. Θ(logn)
- C. Θ(nlogn)
- D. Θ(n^2)
- E. None of the above



Answer: C. Θ(nlogn)

---

**Slide Reference: Lecture 22 - Greedy Camping cont and Huffman (1).pdf - Slide 24**
Question: What's the worst-case running time of our greedy camping algorithm?
- A. Θ(d)
- B. Θ(n)
- C. Θ(n*d)
- D. Θ(n^2)
- E. None of the above



Answer: B. Θ(n)

---

**Slide Reference: Lecture 23 - Huffman Codes (1).pdf - Slide 34**
Question: What do you think the running time is for Huffman's algorithm as described?
- A. Θ(n)
- B. Θ(logn)
- C. Θ(nlogn)
- D. Θ(n^2)
- E. None of the above



Answer: C. Θ(nlogn)

---

**Slide Reference: Lecture 24 - Divide and Conquer - Recursion Trees (1).pdf - Slide 24**
Question: Which of the following do some people not consider a divide-and-conquer algorithm?
- A. Mergesort
- B. Quicksort
- C. MinMax
- D. Any sane person would consider all the above divide-and-conquer algorithms



Answer: D. Any sane person would consider all the above divide-and-conquer algorithms (Though sometimes Binary Search is debated as decrease-and-conquer, the ones listed are widely considered D&C).

---

**Slide Reference: Lecture 27 - Selection Problem.pdf - Slide 4**
Question: What is the asymptotic running time of the following recurrence? T(1) = 1 (base case), T(n) = T(n/2) + n
- A. Θ(logn)
- B. Θ(n)
- C. Θ(nlogn)
- D. Θ(n^2)



Answer: B. Θ(n)

---

**Slide Reference: Lecture 27 - Selection Problem.pdf - Slide 13**
Question: Suppose you need to find the median of an unordered list of n elements. How fast can you do this?
- A. Θ(logn)
- B. Θ(n)
- C. Θ(nlogn)
- D. Θ(n^2)



Answer: B. Θ(n)

---

**Slide Reference: Lecture 27 - Selection Problem.pdf - Slide 17**
Question: Suppose I choose the 7th smallest element as the pivot but I’m looking for the 5th smallest element. After I partition, where should I focus my attention?
- A. To left of the pivot
- B. To the right of the pivot
- C. Both sides need to be explored.
- D. You have just found the 5th smallest.



Answer: A. To left of the pivot

---

**Slide Reference: Lecture 27 - Selection Problem.pdf - Slide 25**
Question: What do you think is the smallest percentage the pivot must eliminate on each recursive call to guarantee a Θ(nlogn) worst-case bound?
- A. 25%
- B. 35%
- C. 40%
- D. 45%



Answer: Any strict constant percentage > 0 will guarantee an O(n log n) depth for Quicksort. However, standard Median of Medians bounds guarantee eliminating at least ~30%.

---

**Slide Reference: Lecture 28 - Median of Medians.pdf - Slide 6**
Question: Let’s consider an unsorted list of 5 elements. What is the minimum number of comparisons needed to always find the median?
- A. 4
- B. 5
- C. 6
- D. 7
- E. 8



Answer: C. 6

---

**Slide Reference: Lecture 29 - Heapsort.pdf - Slide 7**
Question: What’s a tight asymptotic bound for the worst-case of this algorithm? (Selection Sort algorithm shown)
- A. Θ(logn)
- B. Θ(n)
- C. Θ(nlogn)
- D. Θ(n^2)
- E. I don’t know



Answer: D. Θ(n^2)

---

**Slide Reference: Lecture 29 - Heapsort.pdf - Slide 17**
Question: What is the worst-case running time to restore the heap after inserting an element (i.e., how far might the inserted element need to move)?
- A. Θ(1)
- B. Θ(logn)
- C. Θ(n)
- D. Θ(nlogn)
- E. None of the above



Answer: B. Θ(logn)

---

**Slide Reference: Lecture 29 - Heapsort.pdf - Slide 41**
Question: What underlying data structure should we use for our heap?
- A. An array
- B. A linked binary tree
- C. A union-find data structure
- D. None of the above



Answer: A. An array

---

**Slide Reference: Lecture 30 - Heapsort Analysis and DP Intro.pdf - Slide 16**
Question: What is the worst-case running time to restore the heap after deleting the minimum from a min-heap (i.e., how far might the promoted element need to move)?
- A. Θ(1)
- B. Θ(logn)
- C. Θ(n)
- D. Θ(nlogn)
- E. None of the above



Answer: B. Θ(logn)

---

**Slide Reference: Lecture 30 - Heapsort Analysis and DP Intro.pdf - Slide 20**
Question: What is the worst-case running time of Heapsort? Assume that the heap has already been built using Williams or Floyd
- A. Θ(logn)
- B. Θ(n)
- C. Θ(nlogn)
- D. None of the above

C, because each heapify makes the root travel log n levels. This action is done n times.

Answer: C. Θ(nlogn)

---

**Slide Reference: Lecture 31 - Dynamic Programming 01 Knapsack (1).pdf - Slide 22**
Question: What is a tight bound for the runtime of our recursive brute-force solution to 0/1 Knapsack from the previous slide?
- A. Θ(nlogn)
- B. Θ(n^2)
- C. Θ(2^n)
- D. Θ(n!)



Answer: C. Θ(2^n)

---

**Slide Reference: Lecture 34 - Intro to NP-Complete-Proof of NP.pdf - Slide 8**
Question: How would you classify the following two algorithms whose running times are 100000000000n^1000000 and 1.000000001^n respectively?
- A. They are both polynomial
- B. The first is polynomial and the second is exponential
- C. The first is exponential and the second is polynomial
- D. They are both exponential


## 
What is the average number of comparisons used to heap sort a random permutation of N distinct items?
2N log N-O(log N)
2N log N-O(N)
2N log N-O(N log N)
2N log N-O(N log log N)

2N log n is the time for the worst case. In an average case, since elements won’t sift down all the way - only almost. That almost is N - log log N comparisons, and not the full log n. 

4\. What is the average number of comparisons used in a heap sort algorithm?
N log N-O(N)
2N log N + O(N)
O(N log N)-1
O(N log N)-O(N)

N + N * log N, N for building the first max or min heap, and log n comparisons for each heapify, and that is called N times. 

5\. In what time can a binary heap be built?
O(log N)
O(N)
O(N2)
O(N log N)

o(n)

**6\. In heap sort, after deleting the last minimum element, the array will contain elements in?**
* tree inorder
* decreasing sorting ordercorrect
* tree preorder
* **increasing sorting order**wrong

⠀This is increasing since each time an element is removed from the heap, it is added to the end of the array meaning that the smallest will go to the end, preceded by the 2nd smallest, etc. so at the end the largest will be at the very start of the array.

7\. How many arrays are required to perform deletion operation in a heap?
4
2
1
3
2

8\. Heap sort is an extremely stable algorithm.
true
false
True

9\. What is the time taken to copy elements to and from two arrays created for deletion?
O(N)
O(N2)
O(N log N)
O(log N)
O(n)


### Merge Sort Quiz Takeaways

Quick sort, heap sort, and insertion sort all take place within the same array, meaning that they are in place algorithms. Merge sort, though possible, in standard practice is not implemented in-place. 

Merge sort is preferred when dealing with linked lists because the merging step would be O(1), as rewiring the connections is O(1) and not O(n). Quicksort is better for arrays since arrays perform random access, meaning its performance on the cache is simply better.

A stable sorting algorithm maintains the relative order of equal values in a structure. Merge sort is stable because when merging two equal elements, the left one is always taken first, meaning the original order of the equal elements is actually preserved. However, in quick sort, this is more random, since if there are two equal elements, one comes across a pivot before the other, then that one would technically get swapped first and get placed ahead of its equal counterpart.

Bottom up merge sort does not use recursion as it starts with each element individually and then merges them together. 

Merge sort takes O(n) space as it needs an extra array of size n to hold merged results. 


### Quick Sort Quiz Takeaways

Worst case for quick sort is O(N^2) since there that would be choosing a pivot such that everything is either smaller or bigger. This means that each time, each new partition would do o(n) work and there would be n partitions, since each time, the partition decreases by just 1 element. 

Average time for quick sort is n log n since each partition does n work but does log n work.

Quick sort is faster than merge sort on average because it takes less space, and the constant factor is less than that of merge sort.

Choosing first or last element as pivot is bad since on already sorted arrays, sort algorithms will still take o(n^2) time.

### Things about Graphs
In degree: how many edges pointing into a vertex
A DAG is a directed augmented graph. It’s a special type of graph that has NO cycles
Back edge: an edge pointing back to an ancestor in the decision tree when doing BFS or DFS.
- in DFS, this means that there is a cycle.
Forward Edge: an edge pointing forward to an ancestor in the decision tree when doing DFS. If a forward edge is found, that means 1) you’re in a directed graph
Cross Edge: an edge pointing to another vertex in the decision tree and that vertex isn’t an ancestor or descendant. This also means you’re in a directed graph
DFS on undirected graphs only contain back and tree edges


Bedha Skolar proposes the following algorithm for finding a Minimum Spanning Tree (MST). Given a connected graph G = (V, E), arbitrarily partition the vertex set V into two disjoint (but not necessarily equal) sets V1 and V2. Consider only the edges whose endpoints are both in V1, and use those edges to construct a Minimum Spanning Tree, MST1, on the vertices in V1. Similarly, consider only the edges whose endpoints are both in V2, and use those edges to construct a Minimum Spanning Tree, MST2, on the vertices in V2. Finally, connect MST1 to MST2 by adding the lowest-weight edge that has one endpoint in V1 and the other in V2. Is Bedha correct in claiming that this approach always produces an MST for the graph G? If so, justify your answer with clear, concise reasoning (a proof is not necessary). If not, provide a counterexample and a brief explanation of no more than 3–4 sentences.

![](Slide%20Reference%20Lecture%2019%20-%20Greedy%20Algorithms%20and%200-1%20Knapsack%20%282%29.pdf%20-%20Slide%208/Screenshot%202026-04-26%20at%207.22.59%E2%80%AFPM.png)<!-- {"width":830} -->

A king vertex is just a start of a spanning tree. First, we mark all nodes undiscovered, and begin a random starting point V. Then, from that, we run DFS. If there are any undiscovered nodes left, we call DFS again, and check if the new dfs includes the starting V. If it does, we stop immediately and backtrack to the starting of the 2nd DFS call. That’s the king matrix if there’s no other undiscovered nodes.


