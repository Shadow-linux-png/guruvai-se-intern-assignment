# Guruvai Assignment

## Project Overview

This project implements two classic algorithmic problems commonly asked in technical interviews:

1. **LRU Cache** - A cache implementation that evicts the least recently used item when capacity is exceeded
2. **Event Scheduler** - A meeting scheduling system that checks for overlaps and calculates minimum rooms required

Both implementations focus on optimal time complexity and clean, well-documented code.

## Problems Solved

### LRU Cache

**Problem**: Implement a cache with O(1) time complexity for both `get()` and `put()` operations. When the cache reaches capacity, the least recently used item should be evicted.

**Solution**: Uses a combination of:
- Hash Map for O(1) key lookups
- Doubly Linked List to maintain usage order

**File**: `src/lru_cache.py`

**Key Features**:
- `get(key)` - Returns value or -1 if not found, O(1)
- `put(key, value)` - Inserts or updates value, O(1)
- Automatic eviction of least recently used item when capacity exceeded

### Event Scheduler

**Problem**: Implement a meeting scheduling system with two functions:
1. Check if a person can attend all meetings (no overlaps)
2. Calculate minimum meeting rooms required

**Solution**: Uses:
- Sorting for chronological processing
- Min Heap (heapq) to track earliest ending meetings

**File**: `src/event_scheduler.py`

**Key Features**:
- `can_attend_all(events)` - Returns True if no meetings overlap
- `min_rooms_required(events)` - Returns minimum rooms needed using greedy strategy

## Project Structure

```
guruvai-assignment/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── src/
│   ├── lru_cache.py         # LRU Cache implementation
│   └── event_scheduler.py   # Event scheduler implementation
├── tests/
│   ├── test_lru_cache.py    # LRU Cache unit tests
│   └── test_event_scheduler.py  # Scheduler unit tests
└── docs/
    └── analysis.md          # Detailed technical analysis
```

## Running Tests

Run the test suites using Python's unittest framework:

```bash
# Run LRU Cache tests
python tests/test_lru_cache.py

# Run Event Scheduler tests
python tests/test_event_scheduler.py

# Run all tests
python -m unittest discover tests
```

## Documentation

For detailed technical analysis including:
- Design decisions and tradeoffs
- Time and space complexity analysis
- Future enhancements (room assignment, concurrency)
- Alternative approaches considered

See: `docs/analysis.md`
## Complexity Summary

### LRU Cache

| Operation | Complexity |
|------------|------------|
| get() | O(1) |
| put() | O(1) |

### Event Scheduler

| Function | Complexity |
|------------|------------|
| can_attend_all() | O(n log n) |
| min_rooms_required() | O(n log n) |

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)
## Author

Aryan Shukla