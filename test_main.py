import pytest
from starter.main import count_failed_logins, top_n_ips, merge_user_permissions

def sample_logs():
    return [
        {"user":"alice","src_ip":"10.0.0.1","status":"OK"},
        {"user":"bob","src_ip":"10.0.0.2","status":"FAIL"},
        {"user":"alice","src_ip":"10.0.0.1","status":"FAIL"},
        {"user":"carol","src_ip":"10.0.0.3","status":"OK"},
        {"user":"dave","src_ip":"10.0.0.2","status":"FAIL"},
        {"user":"erin","src_ip":"10.0.0.2","status":"OK"},
    ]

def test_count_failed_logins():
    logs = sample_logs()
    assert count_failed_logins(logs) == 3

def test_top_n_ips_basic():
    logs = sample_logs()
    # counts: 10.0.0.2 -> 3, 10.0.0.1 -> 2, 10.0.0.3 -> 1
    assert top_n_ips(logs, 2) == [("10.0.0.2", 3), ("10.0.0.1", 2)]
    assert top_n_ips(logs, 5)[-1] == ("10.0.0.3", 1)

def test_top_n_ips_ties_sorted_ip():
    logs = [
        {"user":"x","src_ip":"10.0.0.9","status":"OK"},
        {"user":"y","src_ip":"10.0.0.8","status":"OK"},
        {"user":"z","src_ip":"10.0.0.9","status":"OK"},
        {"user":"w","src_ip":"10.0.0.8","status":"OK"},
    ]
    # both have count 2; expect IP ascending
    assert top_n_ips(logs, 2) == [("10.0.0.8", 2), ("10.0.0.9", 2)]

def test_merge_user_permissions():
    perms_list = [
        {"alice": ["READ", "WRITE"], "bob": ["ADMIN"]},
        {"alice": ["EXEC"], "carol": ["READ", "ADMIN"]},
        {"bob": ["READ"]},
    ]
    merged = merge_user_permissions(perms_list)
    assert merged["alice"] == ["EXEC", "READ", "WRITE"]
    assert merged["bob"] == ["ADMIN", "READ"]
    assert merged["carol"] == ["ADMIN", "READ"]
