"""Хэш-таблица с разрешением коллизий методом цепочек."""


class HashTable:
    def __init__(self):
        self._buckets = [[] for _ in range(8)]
        self._size = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def __getitem__(self, key):
        for stored_key, value in self._bucket(key):
            if stored_key is key or stored_key == key:
                return value
        raise KeyError(key)

    def __setitem__(self, key, value):
        bucket = self._bucket(key)
        for index, (stored_key, _) in enumerate(bucket):
            if stored_key is key or stored_key == key:
                bucket[index] = (stored_key, value)
                return

        bucket.append((key, value))
        self._size += 1
        if self._size * 4 > len(self._buckets) * 3:
            old_buckets = self._buckets
            self._buckets = [[] for _ in range(2 * len(old_buckets))]
            for old_bucket in old_buckets:
                for entry in old_bucket:
                    self._bucket(entry[0]).append(entry)

    def __delitem__(self, key):
        bucket = self._bucket(key)
        for index, (stored_key, _) in enumerate(bucket):
            if stored_key is key or stored_key == key:
                bucket.pop(index)
                self._size -= 1
                return
        raise KeyError(key)

    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        return True
