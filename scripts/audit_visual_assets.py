"""Read-only visual inventory for a tracked checkout; no network/rendering."""
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"
MD = re.compile(r'!\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))')
HTML = re.compile(r'<img\b[^>]*\bsrc\s*=\s*["\']([^"\']+)["\']', re.I)
REF = re.compile(r'!\[[^\]\n]*\]\[([^\]\n]*)\]')
DEFINITION = re.compile(r'^\s*\[([^\]]+)\]:\s*(?:<([^>]+)>|(\S+))', re.M)
FENCE = re.compile(r'^ {0,3}(\x60{3,}|~{3,})(.*)$')
ASSET_SUFFIXES = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".bmp", ".ico"}
PREFIX = "docs/assets/architecture/"

def tracked(root):
    result = subprocess.run(["git", "ls-files", "-z"], cwd=root, check=True, capture_output=True)
    return sorted(p for p in result.stdout.decode("utf-8").split("\0") if p)

def inventory(root=ROOT):
    paths = tracked(root)
    errors = []
    pending = []
    readmes = [p for p in paths if Path(p).name.lower() == "readme.md"]
    svgs = [p for p in paths if p.startswith(PREFIX) and p.lower().endswith(".svg")]
    refs = set()
    for name in readmes:
        raw = (root / name).read_text(encoding="utf-8")
        fence = None
        lines = []
        for line in raw.splitlines():
            m = FENCE.match(line)
            if m:
                token, tail = m.groups()
                if fence is None:
                    fence = token
                    if tail.strip().split()[:1] == ["mermaid"]:
                        pending.append(f"INLINE_MERMAID {name}")
                elif token[0] == fence[0] and len(token) >= len(fence) and not tail.strip():
                    fence = None
                continue
            if fence is None:
                lines.append(line)
        body = "\n".join(lines)
        targets = [a or b for a,b in MD.findall(body)] + HTML.findall(body)
        definitions = {key.casefold(): a or b for key,a,b in DEFINITION.findall(body)}
        for key in REF.findall(body):
            if key.casefold() in definitions:
                targets.append(definitions[key.casefold()])
            else:
                pending.append(f"UNRESOLVED_IMAGE_REFERENCE {name}")
        for target in targets:
            try:
                u = urlsplit(target)
            except ValueError:
                pending.append(f"UNPARSED_IMAGE_REFERENCE {name}")
                continue
            if u.scheme or u.netloc or target.startswith("/"):
                pending.append(f"NONLOCAL_IMAGE {name}")
                continue
            p = (root / name).parent.joinpath(unquote(u.path)).resolve()
            if not p.is_relative_to(root.resolve()) or not p.is_file():
                errors.append(f"MISSING_IMAGE {name}: {target}")
                continue
            rel = p.relative_to(root.resolve()).as_posix()
            refs.add(rel)
            print(f"README_IMAGE {name} -> {rel}")
            if rel not in paths:
                errors.append(f"UNTRACKED_IMAGE {rel}")
            if not rel.startswith(PREFIX) or not rel.endswith(".svg"):
                pending.append(f"OTHER_IMAGE {rel}")
    for name in svgs:
        try:
            tree = ET.parse(root/name).getroot()
            ids = [x.attrib["id"] for x in tree.iter() if "id" in x.attrib]
            if tree.tag != NS+"svg" or "viewBox" not in tree.attrib or tree.find(NS+"title") is None or tree.find(NS+"desc") is None:
                errors.append(f"SVG_CONTRACT {name}")
            if len(ids) != len(set(ids)):
                errors.append(f"DUPLICATE_ID {name}")
            for el in tree.iter():
                for k,v in el.attrib.items():
                    if k.endswith("href") and not v.startswith("#"):
                        errors.append(f"EXTERNAL_SVG_REFERENCE {name}")
                    if k.lower().startswith("on"):
                        errors.append(f"ACTIVE_SVG_ATTRIBUTE {name}")
                    for target in re.findall(r'url\(#([^)]+)\)',v):
                        if target not in ids:
                            errors.append(f"MISSING_SVG_ID {name}: {target}")
                if el.tag in {NS+"script",NS+"foreignObject"}:
                    errors.append(f"ACTIVE_SVG_ELEMENT {name}")
            if "zhul-v1-canvas" not in ids:
                pending.append(f"LEGACY_SVG {name}")
            else:
                print(f"MIGRATED_SVG {name}")
        except (ET.ParseError,OSError) as exc:
            errors.append(f"SVG_PARSE {name}: {exc}")
    for name in paths:
        if Path(name).suffix.lower() in ASSET_SUFFIXES and name not in svgs and name not in refs:
            pending.append(f"OTHER_TRACKED_IMAGE {name}")
    for line in sorted(set(pending)):
        print(line)
    for line in errors:
        print(line)
    print(f"VISUAL_INVENTORY readmes={len(readmes)} architecture_svgs={len(svgs)} unique_local_readme_images={len(refs)} pending={len(set(pending))} errors={len(errors)}")
    print("Static inventory only. Inline Mermaid and complex Markdown coverage, visual rendering, contrast, and independent review remain separate.")
    return errors

if __name__ == "__main__":
    raise SystemExit(bool(inventory()))
