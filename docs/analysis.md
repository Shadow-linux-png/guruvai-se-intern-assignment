# Technical Analysis

This document explains the design decisions, approaches, trade-offs, and future considerations for the implemented solutions.

---

# Section 1: LRU Cache Approach

## Data Structure: Hash Map + Doubly Linked List

The LRU Cache implementation combines two data structures to achieve **O(1)** time complexity for both `get()` and `put()` operations.

### Hash Map (Dictionary)

* Maps keys directly to Node objects.
* Provides O(1) access to cache entries.
* Eliminates the need to traverse the linked list when searching for a key.

### Doubly Linked List

* Maintains the usage order of cache entries.
* Most recently used items are placed near the head.
* Least recently used items remain near the tail.
* Supports O(1) insertion, deletion, and movement of nodes.

## Why This Combination?

### Hash Map Alone

A hash map provides O(1) lookup but does not maintain usage order. Therefore, it cannot determine which item is the least recently used.

### Linked List Alone

A linked list can maintain usage order, but locating a specific node requires O(n) traversal.

### Combined Approach

By combining both structures:

* Hash map provides O(1) lookup.
* Doubly linked list provides O(1) insertion and removal.
* Both `get()` and `put()` remain O(1).

This is the standard approach used in production-grade LRU cache implementations.

## Why Dummy Head and Tail Nodes?

Dummy (sentinel) head and tail nodes simplify linked list operations by eliminating special cases such as:

* Empty list handling
* First insertion
* Last deletion
* Moving nodes between positions

Without dummy nodes, additional null checks would be required throughout the implementation.

Using sentinel nodes makes the code cleaner, easier to maintain, and less prone to edge-case bugs.

---

# Section 2: Event Scheduler Approach

## Data Structure: Sorting + Min Heap

The meeting scheduler uses sorting and a min heap to efficiently process events.

### Sorting

Events are first sorted by start time.

Benefits:

* Allows chronological processing of meetings.
* Makes overlap detection straightforward.
* Enables efficient room allocation.

Time Complexity:

```text
O(n log n)
```

### Min Heap (heapq)

The min heap stores end times of currently active meetings.

Properties:

* The root always contains the earliest ending meeting.
* If the earliest meeting ends before the next meeting starts, the room can be reused.
* Otherwise, a new room must be allocated.

This approach efficiently tracks room availability.

Time Complexity:

```text
O(n log n)
```

## Why This Approach?

### Greedy Strategy

The scheduler always reuses the room that becomes available first.

### Min Heap

Efficiently finds the earliest ending meeting in O(1) time and updates room availability in O(log n).

### Sorting

Ensures meetings are processed in chronological order.

Together, these techniques provide an optimal solution for the room allocation problem.

---

# Section 3: Time and Space Complexities

## LRU Cache

### get(key)

* Hash map lookup: O(1)
* Linked list update: O(1)

Overall:

```text
O(1)
```

### put(key, value)

* Hash map lookup: O(1)
* Linked list insertion/removal: O(1)

Overall:

```text
O(1)
```

### Space Complexity

```text
O(capacity)
```

The cache stores at most `capacity` key-node pairs in both the hash map and doubly linked list.

Memory usage grows linearly with the configured cache size.

---

## Event Scheduler

### can_attend_all()

* Sorting: O(n log n)
* Single traversal: O(n)

Overall:

```text
O(n log n)
```

### min_rooms_required()

* Sorting: O(n log n)
* Heap operations: O(n log n)

Overall:

```text
O(n log n)
```

### Space Complexity

```text
O(n)
```

In the worst case, all meetings overlap with each other.

The heap must store all active meeting end times, resulting in linear space usage.

---

# Section 4: Trade-Offs

## Why Not Only a List?

### LRU Cache

A list requires O(n) search time to locate a specific cache entry.

### Event Scheduler

A list-based overlap check can require O(n²) comparisons.

Both approaches become inefficient as input size grows.

## Why Not Only a Dictionary?

### LRU Cache

A dictionary provides fast lookup but does not maintain usage order.

### Event Scheduler

A dictionary cannot efficiently determine which meeting finishes first.

## Why Doubly Linked List Instead of Singly Linked List?

A singly linked list cannot remove an arbitrary node in O(1) time because it does not maintain a reference to the previous node.

A doubly linked list stores both previous and next pointers, allowing:

* O(1) insertion
* O(1) removal
* O(1) movement of nodes

These properties are essential for achieving O(1) cache operations.

## Alternative Approaches Considered

### LRU Cache

* Python OrderedDict
* Arrays with timestamps

While simpler, they either hide implementation details or require less efficient operations.

### Event Scheduler

* Sweep line algorithm
* Two-pointer techniques

These approaches also work but are either more complex or less flexible than the heap-based solution.

---

# Section 5: Future Proofing

## Room Assignment Enhancement

Currently, `min_rooms_required()` returns only the number of rooms needed.

A real scheduling system would likely need to assign specific rooms to meetings.

### Example

```python
def assign_rooms(events):
    """
    Returns meeting-to-room assignments.
    """
```

Possible output:

```text
Room A -> (1,4), (7,9)
Room B -> (2,5)
```

### Benefits

* Actual room allocation
* Room preference support
* Capacity-based assignment
* Equipment-aware scheduling
* Conflict resolution

## Implementation Approach

Instead of storing only end times in the heap, store:

```python
(end_time, room_id)
```

This allows efficient room reuse while preserving room assignments.

Additional structures may include:

* Room allocation maps
* Room metadata (capacity, equipment, location)
* Meeting-to-room assignment records

The scheduler could then return detailed room assignments instead of only a room count.

---

# Section 6: Concurrency

## Thread-Safe Cache

The current implementation is not thread-safe.

In a multi-threaded environment, race conditions may occur.

### Potential Issues

* Two threads calling `put()` simultaneously could corrupt the linked list.
* A thread reading while another modifies the cache may observe inconsistent state.

## Special Consideration: get() Is Also a Write Operation

Although `get()` appears to be a read operation, it actually modifies cache state.

Whenever a key is accessed, the corresponding node is moved to the front of the linked list to mark it as recently used.

Therefore, both `get()` and `put()` must be synchronized in a thread-safe implementation.

## Solution: threading.Lock()

```python
import threading

class ThreadSafeLRUCache(LRUCache):

    def __init__(self, capacity):
        super().__init__(capacity)
        self.lock = threading.Lock()

    def get(self, key):
        with self.lock:
            return super().get(key)

    def put(self, key, value):
        with self.lock:
            return super().put(key, value)
```

### Advantages

* Prevents race conditions
* Maintains cache consistency
* Simple implementation

### Disadvantages

* Additional synchronization overhead
* Reduced throughput under heavy contention

## Alternative: Read-Write Lock

For workloads with significantly more reads than writes, a read-write lock can improve concurrency by allowing multiple simultaneous readers while still ensuring exclusive writes.

This can provide better scalability in high-read environments while preserving correctness.
