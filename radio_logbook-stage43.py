# === Stage 43: Буфер журнала ===
# Project: RadioLogbook
from collections import deque


class MessageBuffer:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._messages = deque(maxlen=capacity)

    @property
    def capacity(self):
        return self._capacity

    def add(self, message):
        self._messages.append(message)

    def clear(self):
        self._messages.clear()

    def __len__(self):
        return len(self._messages)

    def __iter__(self):
        return iter(list(self._messages))

    def __contains__(self, message):
        return message in self._messages

    def __getitem__(self, index):
        return self._messages[index]

    def __repr__(self):
        return "MessageBuffer(capacity=%d, count=%d)" % (self._capacity, len(self._messages))


def build_recent_message_buffer(capacity=10):
    return MessageBuffer(capacity)


def format_buffer_summary(buffer):
    return "Recent messages: %d/%d" % (len(buffer), buffer.capacity)
