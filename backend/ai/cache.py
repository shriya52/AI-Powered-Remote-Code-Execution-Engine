import hashlib

CACHE = {}


def make_key(*parts):

    text = "||".join(parts)

    return hashlib.sha256(
        text.encode()
    ).hexdigest()


def get_cached(key):

    return CACHE.get(key)


def set_cached(key, value):

    CACHE[key] = value