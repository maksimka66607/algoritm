import pytest

from structures.lru_cache import LRUCache


def test_read_changes_order_and_miss_keeps_it():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("missing", -1) == -1
    cache.put("c", 3)
    assert cache.get("b") is None
    assert cache.get("a") == 1
    assert cache.get("c") == 3
    assert len(cache) == 2


def test_update_changes_order_without_growing():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", None)
    assert len(cache) == 2
    cache.put("c", 3)
    assert cache.get("b", -1) == -1
    assert cache.get("a", -1) is None


def test_zero_single_and_invalid_capacity():
    empty_cache = LRUCache(0)
    empty_cache.put("a", 1)
    assert len(empty_cache) == 0
    assert empty_cache.get("a") is None

    cache = LRUCache(1)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") is None
    assert cache.get("b") == 2

    with pytest.raises(ValueError):
        LRUCache(-1)
