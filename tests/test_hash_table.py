import pytest

from structures.hash_table import HashTable


class CollisionKey(str):
    def __hash__(self):
        return 1


def test_insert_update_delete_and_missing_key():
    table = HashTable()
    table["a"] = None
    assert "a" in table
    assert table.get("a", 0) is None
    table["a"] = 10
    assert len(table) == 1
    assert table["a"] == 10
    del table["a"]
    assert len(table) == 0
    assert "a" not in table
    assert table.get("a", 0) == 0
    with pytest.raises(KeyError):
        _ = table["a"]
    with pytest.raises(KeyError):
        del table["a"]


def test_collisions_and_resize_preserve_entries():
    table = HashTable()
    keys = [CollisionKey(str(index)) for index in range(20)]
    for index, key in enumerate(keys):
        table[key] = index
    assert len(table) == 20
    del table[keys[4]]
    assert [table.get(key) for key in keys] == [
        None if index == 4 else index for index in range(20)
    ]
    assert len(table) == 19
