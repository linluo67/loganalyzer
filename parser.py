import re
import json
from datetime import datetime


def parse_line(line):
    pattern = r'^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] \[(\w+)\] (.+)$'
    match = re.match(pattern, line.strip())
    if match:
        return {
            'timestamp': match.group(1),
            'level': match.group(2),
            'message': match.group(3)
        }
    return None


def parse_file(filepath):
    results = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            parsed = parse_line(line)
            if parsed:
                results.append(parsed)
    return results


def extract_timestamp(line):
    pattern = r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]'
    match = re.search(pattern, line)
    if match:
        return datetime.strptime(match.group(1), '%Y-%m-%d %H:%M:%S')
    return None


def extract_level(line):
    pattern = r'\[(DEBUG|INFO|WARNING|ERROR|CRITICAL)\]'
    match = re.search(pattern, line, re.IGNORECASE)
    if match:
        return match.group(1).upper()
    return None


def extract_message(line):
    pattern = r'\[\w+\] (.+)$'
    match = re.search(pattern, line)
    if match:
        return match.group(1)
    return line.strip()


def parse_json_log(line):
    try:
        data = json.loads(line.strip())
        return {
            'timestamp': data.get('time') or data.get('timestamp'),
            'level': data.get('level') or data.get('severity'),
            'message': data.get('message') or data.get('msg')
        }
    except json.JSONDecodeError:
        return None
