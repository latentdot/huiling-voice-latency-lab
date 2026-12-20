"""Huiling synthetic control evidence exercise. Python 3.9+, no network or hardware."""
import csv
from pathlib import Path


def classify(row):
    """Use only evidence available before speech. Ground truth is held out."""
    sends = int(row["sends"])
    if row["intent"] != "on":
        if sends:
            return "unexpected"
        return "clarify" if row["intent"] == "clarify" else "no_send"
    if sends > 1:
        return "duplicate"
    if row["gateway"] == "error":
        return "failed"
    if sends != 1 or not row["report_ms"]:
        return "unknown"
    if int(row["report_ms"]) >= int(row["reply_ms"]):
        return "unknown"
    return {"current_on": "confirmed", "current_off": "contradicted"}.get(
        row["feedback"], "unknown"
    )


def main():
    with Path(__file__).with_name("evidence.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 12 or len({r["id"] for r in rows}) != 12:
        raise ValueError("Expected 12 distinct teaching cases")
    naive, confirmed, conflicts = [], [], []
    for row in rows:
        verdict = classify(row)
        if verdict != row["expected"]:
            raise ValueError((row["id"], verdict, row["expected"]))
        if row["gateway"] == "ack":
            naive.append(row["id"])
        if verdict == "confirmed":
            confirmed.append(row["id"])
            if row["observed"] == "off":
                conflicts.append(row["id"])
        print(row["id"], row["scenario"], verdict)
    print("ACK-only would announce success:", *naive)
    print("Device reported ON before reply:", *confirmed, "(eligible commands only)")
    print("Of these, physical observation disagrees:", *conflicts)


if __name__ == "__main__":
    main()
