"""Save every image the feed points at into img/, so the site never depends on
Instagram's short-lived links. Runs in GitHub Actions after feed.json changes.

An entry may carry `image` (the permanent path, e.g. img/ABC.jpg) and
`image_src` (where to download it from). If the file is missing we download it;
once it exists `image_src` is dropped from the feed.
"""
import json, os, sys, urllib.request

FEED = "feed.json"
MAX_BYTES = 8 * 1024 * 1024


def download(url: str, dest: str) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        kind = resp.headers.get("Content-Type", "")
        if not kind.startswith("image/"):
            raise ValueError(f"not an image ({kind})")
        data = resp.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("image larger than 8 MB")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(data)


def main() -> int:
    with open(FEED, encoding="utf-8") as fh:
        feed = json.load(fh)
    changed, failures = False, []
    for group in ("events", "news"):
        for item in feed.get(group, []):
            dest, src = item.get("image"), item.get("image_src")
            if not dest or not dest.startswith("img/") or ".." in dest:
                continue
            if not os.path.exists(dest) and src:
                try:
                    download(src, dest)
                    print("saved", dest)
                except Exception as err:  # keep going; report at the end
                    failures.append(f"{item.get('id')}: {err}")
                    continue
            if os.path.exists(dest) and "image_src" in item:
                del item["image_src"]
                changed = True
    if changed:
        with open(FEED, "w", encoding="utf-8") as fh:
            json.dump(feed, fh, indent=1, ensure_ascii=False)
            fh.write("\n")
    for line in failures:
        print("FAILED", line, file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
