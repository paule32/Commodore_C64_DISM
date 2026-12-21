"""Resident Agent 0002 resources. Cache data, never answers to questions."""
from collections import OrderedDict
from pathlib import Path
from threading import RLock

from d64prolog import PrologKnowledgeBase


def version(path):
    """Include file identity so atomic replacements count even at equal size."""
    path = Path(path).absolute()
    try:
        info = path.stat()
    except FileNotFoundError:
        return path, None
    return path, info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


class MemoryCache:
    """One current version per slot. Never publish a failed load."""
    def __init__(self, limit=None):
        self._lock = RLock()
        self._data = OrderedDict()
        self._limit = limit

    def get(self, slot, revision, load, *, refresh=False):
        with self._lock:
            previous = self._data.get(slot)
            if refresh or previous is None or previous[0] != revision:
                self._data.pop(slot, None)
                value = load()
                self._data[slot] = revision, value
                if self._limit and len(self._data) > self._limit:
                    self._data.popitem(last=False)
            self._data.move_to_end(slot)
            return self._data[slot][1]

    def files(self, slot, paths, load, *, refresh=False):
        return self.get(slot, tuple(version(p) for p in paths), load, refresh=refresh)


class ResidentKnowledge(PrologKnowledgeBase):
    """The SLD resolver has mutable counters. Serialize queries per snapshot."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._query_lock = RLock()

    def query(self, *args, **kwargs):
        with self._query_lock:
            return super().query(*args, **kwargs)


# The geometry functions can also be used without a TrainingStore.
_geometry = MemoryCache(limit=16)


def geometry_rules(path):
    return _geometry.files(Path(path).absolute(), [path],
                           lambda: ResidentKnowledge.from_file(path))
