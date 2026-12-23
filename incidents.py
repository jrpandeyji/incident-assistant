import json


def count_items(items: list) -> dict:
    counts = {}                                   # empty: which brackets make a dict?
    for item in items:                                # loop over what was passed in
        counts[item] = counts.get(item, 0) + 1       # get-plus-one
    return counts                                     # return


def parse_log(line: str) -> dict:
    date, level, app, message = line.split(" | ")     # split on " | " (with spaces)
    return {"date": date, "level": level, "app": app, "message": message}


if __name__ == "__main__":
    print(count_items(["P1", "P3", "P1"]))
    print(parse_log("2026-12-08 10:15 | ERROR | Refills | Timeout after 30s"))