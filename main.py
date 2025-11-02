"""
ITP150 – Week 1: Lists & Dictionaries (Cyber Log Analyzer)

Complete the functions below. Do not change function names or parameters.
You may add helper functions if needed.
"""
from collections import Counter
from typing import List, Dict, Tuple, Iterable

Log = Dict[str, str]

def count_failed_logins(logs: Iterable[Log]) -> int:
    """
    Return the number of log entries with status == "FAIL".
    """
    # TODO: implement
    count = 0
    for entry in logs:
        if entry.get("status") == "FAIL":
            count += 1
    return count

def top_n_ips(logs: Iterable[Log], n: int) -> List[Tuple[str, int]]:
    """
    Return the top n source IPs by frequency as a list of (ip, count),
    sorted by count desc, then ip asc for ties.
    """
    # TODO: implement
    c = Counter([e.get("src_ip") for e in logs if "src_ip" in e])
    # sort by (-count, ip)
    items = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    return items[: max(0, n)]

def merge_user_permissions(perms_list: Iterable[Dict[str, Iterable[str]]]) -> Dict[str, list]:
    """
    Given a list of dicts like {"alice": ["READ", "WRITE"], "bob": ["ADMIN"]},
    merge into a single dict {user: sorted_unique_permissions}.
    """
    # TODO: implement
    merged = {}
    for d in perms_list:
        for user, perms in d.items():
            s = merged.setdefault(user, set())
            s.update(perms)
    # convert sets to **sorted lists** (deterministic for tests)
    return {user: sorted(list(perms)) for user, perms in merged.items()}
