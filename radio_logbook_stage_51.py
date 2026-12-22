# === Stage 51: Постраничная навигация ===
# Project: RadioLogbook
"""Page navigation for RadioLogbook.

Provides terminal-independent 'next'/'previous' helpers so the logbook
can paginate over a list of entries regardless of the real terminal.
"""

import sys


class PageNavigator:
    """Iterate over a sequence of pages with next/previous movement."""

    def __init__(self, records, page_size):
        self.records = records
        self.page_size = max(page_size, 1)
        self.total_pages = max(1, -(-len(records) // self.page_size))
        self.current = 0
        self._reset()

    def _reset(self):
        self._page_records = self._page(self.current)
        self._page_index = 0

    def _page(self, page):
        start = page * self.page_size
        return self.records[start:start + self.page_size]

    def __len__(self):
        return self.total_pages

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < self.total_pages:
            return self._page_records[self._page_index]
        raise StopIteration

    def has_previous(self):
        return self.current > 0 and self._page_index > 0

    def has_next(self):
        return self.current < self.total_pages or self._page_index < len(
            self._page_records
        )

    def previous(self):
        if not self.has_previous():
            return False
        if self._page_index > 0:
            self._page_index -= 1
        else:
            self.current -= 1
            self._page_index = len(self._page_records) - 1
            self._page_records = self._page(self.current)
        return True

    def next(self):
        if not self.has_next():
            return False
        if self._page_index < len(self._page_records):
            self._page_index += 1
        else:
            self.current += 1
            self._page_index = 0
            self._page_records = self._page(self.current)
        return True

    def go_to_page(self, page):
        if 0 <= page < self.total_pages:
            self.current = page
            self._page_index = 0
            self._page_records = self._page(self.current)
            return True
        return False

    def current_page(self):
        return self.current

    def total_pages_count(self):
        return self.total_pages

    def page_label(self, separator=" | "):
        return "{}{}/{}{}".format(
            self.current + 1,
            separator,
            self.total_pages,
            separator,
        )
