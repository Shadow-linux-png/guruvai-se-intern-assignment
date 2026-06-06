import heapq


def can_attend_all(events):
    """
    Check if a person can attend all meetings without any overlap.
    
    Args:
        events: List of tuples (start_time, end_time)
        
    Returns:
        True if no meetings overlap, False otherwise
        
    Examples:
        >>> can_attend_all([(9, 10), (10, 11), (11, 12)])
        True
        >>> can_attend_all([(9, 11), (10, 12)])
        False
    """
    if not events:
        return True
    
    # Sort events by start time
    sorted_events = sorted(events, key=lambda x: x[0])
    
    # Check for overlaps
    for i in range(1, len(sorted_events)):
        previous_end = sorted_events[i - 1][1]
        current_start = sorted_events[i][0]

        if previous_end > current_start:
            return False
    
    return True


def min_rooms_required(events):
    """
    Calculate the minimum number of meeting rooms required.
    
    Uses a min heap to track which meeting ends first.
    
    Args:
        events: List of tuples (start_time, end_time)
        
    Returns:
        Minimum number of rooms required
        
    Examples:
        >>> min_rooms_required([(1, 4), (2, 5), (7, 9)])
        2
    """
    if not events:
        return 0
    
    # Sort events by start time
    sorted_events = sorted(events, key=lambda x: x[0])
    
    # Min heap to track end times of ongoing meetings
    # The heap stores the end time of meetings currently using rooms
    end_times = []
    
    # Add the first meeting's end time
    heapq.heappush(end_times, sorted_events[0][1])
    
    for event in sorted_events[1:]:
        start_time, end_time = event
        
        # If the earliest ending meeting ends before or at the same time
        # as the current meeting starts, we can reuse that room
        if end_times[0] <= start_time:
            heapq.heappop(end_times)
        
        # Add the current meeting's end time
        heapq.heappush(end_times, end_time)
    
    # The size of the heap is the minimum rooms required
    return len(end_times)
