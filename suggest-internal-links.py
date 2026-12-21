#!/usr/bin/env python3
"""
Suggest internal links for ONE blog post, from data/internal-link-targets.json.

    python3 suggest-internal-links.py <slug>

Prints up to 5 suggestions (it never edits the post). Rules it follows (Andrew, 2026-12-21):
  - only words already in the post; no rewriting sentences to fit a keyword
  - not in headings, the opening paragraph, captions, or text that is already a link
  - never a link to the post itself, and each target at most once per post
  - targets the post already links to are skipped
  - articles marked "priority" (averaging Google position 4-15) come first
Read each suggestion in context before adding it; skip any that read awkwardly.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_LINKS = 5


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    slug = sys.argv[1].replace("blog/", "").replace(".html", "")
    path = os.path.join(HERE, "blog", slug + ".html")
    if not os.path.exists(path):
        sys.exit(f"No such post: blog/{slug}.html")
    cfg = json.load(open(os.path.join(HERE, "data", "internal-link-targets.json")))
    s = open(path, encoding="utf-8").read()
    m = re.search(r'<div class="article-body">(.*?)<div class="post-follow">', s, re.S)
    if not m:
        sys.exit("Could not find the article body.")
    body = m.group(1)
    linked = {h.replace("https://www.peterlohmann.com", "").replace(".html", "").rstrip("/")
              for h in re.findall(r'href="([^"#?]+)', body)}
    blocks = [b.group(0) for b in re.finditer(r'<(p|li)\b[^>]*>.*?</\1>', body, re.S)]
    first_p = next((i for i, b in enumerate(blocks) if b.startswith("<p")), None)

    found = []
    for t in sorted(cfg["targets"], key=lambda t: not t["priority"]):
        url = t["url"]
        if url.rstrip("/").rsplit("/", 1)[-1] == slug or url.rstrip("/") in linked:
            continue
        hit = None
        for i, b in enumerate(blocks):
            if i == first_p or "Adapted from" in b or 'class="blog-version"' in b:
                continue
            text = re.sub(r'<a\b.*?</a>', lambda x: " " * len(x.group(0)), b, flags=re.S)
            text = html.unescape(re.sub(r'<[^>]+>', " ", text))
            if url.endswith("boom-rob-whiting-tenant-screening") and "screen" not in text.lower():
                continue
            if url.endswith("inside-crane-property-management-community") and not re.search(r"Crane (member|community|partner)", text):
                continue
            for a in t["anchors"]:
                flags = 0 if a[:1].isupper() else re.I
                mm = re.search(r'(?<![\w-])' + re.escape(a) + r'(?![\w-])', text, flags)
                if mm:
                    hit = (i, mm.group(0), re.sub(r"\s+", " ", text[max(0, mm.start() - 90):mm.end() + 60]).strip())
                    break
            if hit:
                break
        if hit:
            found.append((t, hit))
        if len(found) >= MAX_LINKS:
            break

    print(f"Targets list refreshed {cfg['refreshed']}.")
    if not found:
        print("No natural internal-link spots found. That's fine; don't force any.")
        return
    for t, (i, anchor, ctx) in sorted(found, key=lambda f: f[1][0]):
        star = " (priority)" if t["priority"] else ""
        print(f"\n- \"{anchor}\" -> {t['url']}{star}\n  topic: {t['topic']}\n  paragraph {i}: ...{ctx}...")


if __name__ == "__main__":
    main()
