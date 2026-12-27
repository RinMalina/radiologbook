# === Stage 60: Кэш отчётов ===
# Project: RadioLogbook
"""
Cache layer for RadioLogbook heavy reports.

Results of expensive report generation are cached in memory keyed by a
stable cache key. Whenever the underlying data changes through the
bookkeeping API, the cache is invalidated so the next report request is
recomputed.
"""

import hashlib
import time
from collections import OrderedDict


class ReportCache:
    """In-memory cache with invalidation on data change."""

    def __init__(self):
        self._store = OrderedDict()
        self._keys = set()

    @staticmethod
    def _make_key(mode, band, callsign, date):
        raw = f"{mode}|{band}|{callsign}|{date}"
        digest = hashlib.sha1(raw.encode("utf-8")).hexdigest()
        return digest

    def set(self, mode, band, callsign, date, result):
        key = self._make_key(mode, band, callsign, date)
        self._store[key] = result
        self._store.move_to_end(key)
        self._keys.add(key)
        return key

    def get(self, mode, band, callsign, date):
        key = self._make_key(mode, band, callsign, date)
        if key in self._store:
            self._store.move_to_end(key)
            return self._store[key]
        return None

    def has(self, mode, band, callsign, date):
        key = self._make_key(mode, band, callsign, date)
        return key in self._keys

    def invalidate(self, mode, band, callsign, date):
        key = self._make_key(mode, band, callsign, date)
        if key in self._keys:
            del self._store[key]
            self._keys.discard(key)

    def invalidate_all(self):
        self._store.clear()
        self._keys.clear()


class ReportCacheTracker:
    """Records which cache entries exist and invalidates them on change."""

    def __init__(self, cache):
        self._cache = cache
        self._changes = []

    def record_change(self, mode, band, callsign, date):
        self._changes.append((mode, band, callsign, date))

    def flush_changes(self):
        for mode, band, callsign, date in self._changes:
            self._cache.invalidate(mode, band, callsign, date)
        self._changes.clear()

    def clear(self):
        self._changes.clear()
        self._cache.invalidate_all()


def cache_key(mode, band, callsign, date):
    raw = f"{mode}|{band}|{callsign}|{date}"
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def make_key(mode, band, callsign, date):
    return cache_key(mode, band, callsign, date)


class CacheEntry:
    def __init__(self, key, value, ts):
        self.key = key
        self.value = value
        self.ts = ts

    def __repr__(self):
        return f"CacheEntry(key={self.key!r}, ts={self.ts})"


class CacheManager:
    def __init__(self):
        self._entries = {}

    def put(self, mode, band, callsign, date, value):
        key = self._make(mode, band, callsign, date)
        self._entries[key] = CacheEntry(key, value, time.time())
        return key

    def get(self, mode, band, callsign, date):
        key = self._make(mode, band, callsign, date)
        return self._entries.get(key)

    def invalidate(self, mode, band, callsign, date):
        key = self._make(mode, band, callsign, date)
        self._entries.pop(key, None)

    def invalidate_all(self):
        self._entries.clear()

    @staticmethod
    def _make(mode, band, callsign, date):
        raw = f"{mode}|{band}|{callsign}|{date}"
        return hashlib.sha1(raw.encode("utf-8")).hexdigest()
