from collections import deque

# Stack
stack = []
stack.append(10)
stack.append(20)
stack.pop()
stack.append(30)
print("Stack:", stack)

# Queue
queue = deque()
queue.append(10)
queue.append(20)
queue.popleft()
queue.append(30)
print("Queue:", list(queue))