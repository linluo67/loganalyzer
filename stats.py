from collections import Counter
from datetime import datetime


def count_by_level(logs):
    levels = [log.get('level', 'UNKNOWN') for log in logs]
    return dict(Counter(levels))


def count_by_hour(logs):
    hours = []
    for log in logs:
        ts = log.get('timestamp')
        if ts:
            if isinstance(ts, str):
                ts = datetime.strptime(ts, '%Y-%m-%d %H:%M:%S')
            hours.append(ts.hour)
    return dict(Counter(hours))


def top_errors(logs, n=10):
    error_logs = [log for log in logs if log.get('level') in ('ERROR', 'CRITICAL')]
    messages = [log.get('message', '') for log in error_logs]
    return Counter(messages).most_common(n)


def calculate_error_rate(logs):
    if not logs:
        return 0.0
    error_count = sum(1 for log in logs if log.get('level') in ('ERROR', 'CRITICAL'))
    return error_count / len(logs)


def get_time_distribution(logs):
    distribution = {
        'morning': 0,    # 6-12
        'afternoon': 0,  # 12-18
        'evening': 0,    # 18-24
        'night': 0       # 0-6
    }
    for log in logs:
        ts = log.get('timestamp')
        if ts:
            if isinstance(ts, str):
                ts = datetime.strptime(ts, '%Y-%m-%d %H:%M:%S')
            hour = ts.hour
            if 6 <= hour < 12:
                distribution['morning'] += 1
            elif 12 <= hour < 18:
                distribution['afternoon'] += 1
            elif 18 <= hour < 24:
                distribution['evening'] += 1
            else:
                distribution['night'] += 1
    return distribution


def summarize(logs):
    return {
        'total': len(logs),
        'by_level': count_by_level(logs),
        'error_rate': calculate_error_rate(logs),
        'time_distribution': get_time_distribution(logs)
    }
