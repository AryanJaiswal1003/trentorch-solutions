"""Refresh the public AI Systems metadata snapshot. Does not execute site JavaScript."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urljoin
import subprocess

SOURCE = "https://trentorch.com/modules/aisys"
HERE = Path(__file__).resolve().parent
IMPORT = re.compile(r'import\{([^{}]+)\}from"((?:\.\./chunks/|\./)[\w.-]+\.js)"')
STRING = re.compile(r'`((?:\\.|[^`\\])*)`|"(?:\\.|[^"\\])*"')
TOKEN = re.compile(STRING.pattern + r'|\b([A-Za-z_$][\w$]*)(?=\s*:)')
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')


def get(url):
    if not url.startswith("https://trentorch.com/"):
        raise ValueError(f"Unexpected asset URL: {url}")
    return subprocess.check_output(["curl", "--fail", "--silent", "--show-error", "--max-time", "20", "--proto", "=https", url]).decode("utf-8")


def find_records():
    page = get(SOURCE)
    # Use prerendered SvelteKit route metadata rather than hardcoding asset hashes.
    match = re.search(r'node_ids:\s*\[\s*0,\s*(\d+)\s*\]', page)
    if not match:
        raise ValueError("AI Systems route metadata not found")
    route_id = match[1]
    path = re.search(r'/_app/immutable/nodes/' + route_id + r'\.[\w-]+\.js', page)
    if not path:
        raise ValueError("AI Systems script not found")
    route_url = urljoin(SOURCE, path[0])
    route = get(route_url)
    imports = {}
    for bindings, target in IMPORT.findall(route):
        for binding in bindings.split(","):
            imports[binding.split()[-1]] = urljoin(route_url, target)
    for alias in dict.fromkeys(re.findall(r'\b([\w$]+)\.flatMap\(', route)):
        if alias not in imports:
            continue
        url = imports[alias]
        asset = get(url)
        if "part-research-papers" not in asset or "system-design" not in asset:
            continue
        for _, target in IMPORT.findall(asset):
            candidate = urljoin(url, target)
            data = get(candidate)
            if re.search(r'var \w+=\{parts:\[\{id:', data):
                return data
    raise ValueError("AI Systems data bundle not found; snapshot left unchanged")


def compact(js):
    match = re.search(r'var \w+=(\{parts:\[.*?\]\});function ', js, flags=re.S)
    if not match:
        raise ValueError("Unexpected curriculum data format")
    def convert(token):
        raw, key = token.groups()
        if key is not None:
            return json.dumps(key)
        if raw is None:
            return token[0]  # Already a double-quoted string.
        if "${" in raw:
            raise ValueError("Unexpected dynamic template literal")
        # Decode JS escapes without evaluating code.
        raw = raw.replace(r'\`', '`')
        return json.dumps(json.loads('"' + re.sub(r'(?<!\\)"', r'\\"', raw) + '"'))
    parts = json.loads(TOKEN.sub(convert, match[1]))["parts"]
    modules = []
    seen = set()
    for part in parts:
        if part["id"] == "part-research-papers":
            continue  # The live AI Systems page excludes this module.
        rows = []
        for section in part["sections"]:
            for track in section["tracks"]:
                for q in track["questions"]:
                    slug = q["slug"]
                    if not SLUG.fullmatch(slug) or slug in seen:
                        raise ValueError(f"Invalid or duplicate curriculum slug: {slug}")
                    seen.add(slug)
                    rows.append([slug, q["title"], section["name"], track["name"], q["difficulty"]])
        modules.append({"id":part["id"], "title":part["title"], "questions":rows})
    if not 10 <= len(modules) <= 30 or len(seen) < 800:
        raise ValueError("Unexpectedly incomplete curriculum")
    return {"source":SOURCE,"modules":modules}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--asset", type=Path, help="Parse a locally saved public data bundle")
    args = parser.parse_args()
    data = compact(args.asset.read_text(encoding="utf-8") if args.asset else find_records())
    content = ["{", f'  "source": {json.dumps(data["source"])},', '  "modules": [']
    for m, module in enumerate(data["modules"]):
        content += ['    {', f'      "id": {json.dumps(module["id"])},', f'      "title": {json.dumps(module["title"], ensure_ascii=False)},', '      "questions": [']
        content += ["        " + json.dumps(row, ensure_ascii=False) + ("," if i + 1 < len(module["questions"]) else "") for i, row in enumerate(module["questions"])]
        content += ['      ]', '    }' + ("," if m + 1 < len(data["modules"]) else "")]
    content += ['  ]', '}']
    output = HERE / "curriculum.json"
    with output.open("w", encoding="utf-8", newline="\n") as file:
        file.write("\n".join(content) + "\n")
    print(f'{len(data["modules"])} modules, {sum(len(x["questions"]) for x in data["modules"])} indexed problems')
