import re
from datetime import datetime


def filter_by_level(logs, level):
    level = level.upper()
    return [log for log in logs if log.get('level', '').upper() == level]


def filter_by_time_range(logs, start_time, end_time):
    results = []
    for log in logs:
        ts = log.get('timestamp')
        if ts:
            if isinstance(ts, str):
                ts = datetime.strptime(ts, '%Y-%m-%d %H:%M:%S')
            if start_time <= ts <= end_time:
                results.append(log)
    return results


def filter_by_keyword(logs, keyword):
    keyword = keyword.lower()
    return [log for log in logs if keyword in log.get('message', '').lower()]


def filter_by_regex(logs, pattern):
    compiled = re.compile(pattern)
    return [log for log in logs if compiled.search(log.get('message', ''))]


def exclude_by_keyword(logs, keyword):
    keyword = keyword.lower()
    return [log for log in logs if keyword not in log.get('message', '').lower()]


def deduplicate(logs):
    seen = set()
    results = []
    for log in logs:
        key = (log.get('timestamp'), log.get('level'), log.get('message'))
        if key not in seen:
            seen.add(key)
            results.append(log)
    return results
