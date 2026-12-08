#!/usr/bin/env python3
"""Append validated search results to a survey's queries.jsonl."""

import argparse
import json
import sys
from pathlib import Path


def normalize_record(record: dict, round_: int | None, by: str | None) -> dict:
    if not isinstance(record, dict) or not isinstance(record.get("query"), str) or not record["query"].strip():
        raise ValueError("record requires a nonblank query")
    hits = record.get("hits")
    if not isinstance(hits, list):
        raise ValueError(f"hits must be a list: {record['query']}")
    normalized_hits = []
    for hit in hits:
        if not isinstance(hit, dict) or not isinstance(hit.get("url"), str):
            raise ValueError(f"hit requires a string url: {record['query']}")
        normalized = {"title": str(hit.get("title") or ""), "url": hit["url"]}
        if "also" in hit:
            alternates = hit["also"]
            if not isinstance(alternates, list) or not all(isinstance(url, str) for url in alternates):
                raise ValueError(f"also must be a list of URL strings: {record['query']}")
            if alternates:
                normalized["also"] = list(alternates)
        normalized_hits.append(normalized)
    record_round = record.get("round", round_)
    if type(record_round) is not int:
        raise ValueError(f"round must be an integer: {record['query']}")
    return {
        "round": record_round,
        "by": str(record.get("by") or by or "unknown"),
        "method": str(record.get("method") or "WebSearch"),
        "query": record["query"],
        "hits": normalized_hits,
    }


def append_records(topic: Path, records: list[dict]) -> int:
    topic.mkdir(parents=True, exist_ok=True)
    with (topic / "queries.jsonl").open("a", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, ensure_ascii=False) + "\n")
    return len(records)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command", required=True)
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("topic_dir")
    add_parser.add_argument("--round", type=int)
    add_parser.add_argument("--by")
    args = parser.parse_args(argv)
    try:
        raw = json.loads(sys.stdin.read())
        inputs = raw if isinstance(raw, list) else [raw]
        records = [normalize_record(record, args.round, args.by) for record in inputs]
        count = append_records(Path(args.topic_dir).expanduser(), records)
    except (ValueError, OSError, UnicodeError) as error:
        print(f"could not record queries: {error}", file=sys.stderr)
        return 1
    print(count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
