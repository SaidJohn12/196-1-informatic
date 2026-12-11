class HashMap:
    def __init__(self, size=10):
        self._buckets = [[] for _ in range(size)]
        self._count = 0

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._count += 1

    def get(self, key):
        for pair in self._bucket(key):
            if pair[0] == key:
                return pair[1]
        raise KeyError(key)

    def remove(self, key):
        bucket = self._bucket(key)
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                self._count -= 1
                return
        raise KeyError(key)

    def contains(self, key):
        return any(pair[0] == key for pair in self._bucket(key))

    def __len__(self):
        return self._count
