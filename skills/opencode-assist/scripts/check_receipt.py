"""离线核验纯文本 OpenCode JSONL，仅输出分类，避免泄露原文。"""
import argparse
import json
from pathlib import Path


def classify(raw, code, require_object):
    """区分明确无路由、执行失败、无完整回复和可供业务验收的结果。"""
    try:
        events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    except ValueError:
        return 'invalid_jsonl'
    if not events or not all(isinstance(e, dict) for e in events):
        return 'incomplete'
    if len(events) == 1 and events[0].get('type') == 'error':
        error = events[0].get('error')
        if isinstance(error, dict) and error.get('type') == 'provider.no-route':
            return 'no_route'
    if code not in (None, 0):
        return 'process_error'
    parts = []
    sessions = set()
    for event in events:
        kind = event.get('type')
        part = event.get('part')
        if kind not in ('step_start', 'text', 'reasoning', 'step_finish') or not isinstance(part, dict):
            return 'review_events'
        for sid in (event.get('sessionID'), part.get('sessionID')):
            if isinstance(sid, str):
                sessions.add(sid)
        if kind == 'text':
            if not isinstance(part.get('text'), str):
                return 'invalid_text'
            parts.append(part['text'])
        if kind == 'step_finish' and part.get('reason') != 'stop':
            return 'incomplete'
    if len(sessions) > 1 or sum(e.get('type') == 'step_finish' for e in events) > 1:
        return 'mixed_events'
    text = ''.join(parts).strip()
    if events[-1]['type'] != 'step_finish' or not text:
        return 'incomplete'
    if require_object:
        try:
            if not isinstance(json.loads(text), dict):
                return 'invalid_object'
        except ValueError:
            return 'invalid_object'
    return 'exit_unknown' if code is None else 'complete'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--exit-code', type=int)
    parser.add_argument('--json-object', action='store_true')
    args = parser.parse_args()
    try:
        result = classify(args.file.read_text(encoding='utf-8'), args.exit_code, args.json_object)
    except (OSError, UnicodeError):
        result = 'unreadable'
    print(result)
    raise SystemExit(0 if result == 'complete' else 1)
