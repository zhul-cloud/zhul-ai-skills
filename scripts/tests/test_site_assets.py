"""The site assets, the showcase built from them, and the claims the design standard makes about them."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import build_site_showcase as build  # noqa: E402

ASSETS = build.ASSETS
STYLES = ("navy", "blueprint", "forge", "atelier", "meadow", "polar", "carbon", "clay", "signal", "plum")
LAYOUTS = ("classic", "catalog", "editorial", "bento", "rail")
HEROES = ("split", "center", "type", "frame")
EFFECTS = ("aurora", "sketch", "stripes", "beam", "grid", "dots", "orbit", "none")
# Text and its background, as the components pair them.
PAIRS = (("text", "bg"), ("text", "surface"), ("muted", "bg"), ("muted", "surface"), ("primary", "bg"),
         ("primary", "surface"), ("accent", "bg"), ("accent", "surface"), ("on-primary", "primary"),
         ("danger", "surface"), ("ok", "surface"), ("hero-text", "hero-bg"), ("hero-muted", "hero-bg"),
         ("hero-accent", "hero-bg"), ("hero-btn-text", "hero-btn-bg"))


def text(name):
    return (ASSETS / name).read_bytes().decode("utf-8")


def luminance(colour):
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class SiteAssets(unittest.TestCase):
    def test_showcase_embeds_the_current_assets(self):
        page = build.SHOWCASE.read_bytes().decode("utf-8")
        self.assertEqual(build.embed(page), page, "run python scripts/build_site_showcase.py")
        for name in build.CSS + build.JS:
            if name != "css/fonts.css":
                self.assertIn(text(name), page)
        fonts = sorted(p.name for p in (ASSETS / "fonts").glob("*.woff2"))
        self.assertEqual(page.count("data:font/woff2;base64,"), len(fonts))
        self.assertNotIn("../fonts/", page)

    def test_every_preset_has_all_tokens_and_enough_contrast(self):
        blocks = dict(re.findall(r'html\[data-style="(\w+)"\] \{(.*?)\n\}', text("css/styles.css"), re.S))
        self.assertEqual(tuple(blocks), STYLES)
        for style, block in blocks.items():
            tokens = dict(re.findall(r"--([\w-]+): (#[0-9A-Fa-f]{6});", block))
            for front, back in PAIRS:
                with self.subTest(style=style, pair=front + "/" + back):
                    self.assertGreaterEqual(contrast(tokens[front], tokens[back]), 4.5)

    def test_each_file_holds_only_its_own_layer(self):
        base, styles, layouts, effects = (text("css/%s.css" % n) for n in ("base", "styles", "layouts", "effects"))
        for attribute in ("data-style", "data-layout", "data-hero", "data-fx"):
            self.assertNotIn(attribute + "=", base)
        self.assertNotIn("data-fx", styles)
        self.assertNotIn("data-fx", layouts)
        for layout in LAYOUTS[1:]:
            self.assertIn('[data-layout="%s"]' % layout, layouts)
        for hero in HEROES:
            self.assertIn('[data-hero="%s"]' % hero, layouts)
        for effect in EFFECTS[:-1]:
            self.assertIn('[data-fx="%s"]' % effect, effects)

    def test_showcase_offers_every_documented_choice(self):
        page = build.SHOWCASE.read_bytes().decode("utf-8")
        for key, values in (("style", STYLES), ("layout", LAYOUTS), ("hero", HEROES), ("fx", EFFECTS)):
            select = re.search(r'<select data-key="%s">(.*?)</select>' % key, page, re.S).group(1)
            self.assertEqual(tuple(re.findall(r'value="([\w-]+)"', select)), values)

    def test_effects_never_hide_content_without_script_or_with_reduced_motion(self):
        effects = re.sub(r"/\*.*?\*/", "", text("css/effects.css"), flags=re.S)
        hidden =[rule for rule in re.findall(r"([^{}]+)\{[^{}]*opacity: 0[;\s][^{}]*\}", effects)]
        self.assertTrue(hidden)
        for selector in hidden:
            self.assertTrue(selector.strip().startswith(".js "), selector)
        reduced = effects[effects.index("@media (prefers-reduced-motion: reduce)"):]
        self.assertIn("animation: none !important", reduced)
        self.assertIn(".js .reveal { opacity: 1; transform: none; }", reduced)
        script = text("js/effects.js")
        self.assertLess(script.index("if (calm) return"), script.index('root.classList.add("js")'))
        for forbidden in ("fetch(", "XMLHttpRequest", "import(", "eval(", "document.cookie", "localStorage", "http://", "https://"):
            self.assertNotIn(forbidden, script)

    def test_fonts_are_declared_licensed_and_used(self):
        fonts_css = text("css/fonts.css")
        faces = re.findall(r'font-family: "([^"]+)";.*?url\("\.\./fonts/([\w.-]+)"\)', fonts_css)
        files = sorted(p.name for p in (ASSETS / "fonts").glob("*.woff2"))
        self.assertEqual(sorted(name for _, name in faces), files)
        for name in files:
            self.assertEqual((ASSETS / "fonts" / name).read_bytes()[:4], b"wOF2", name)
        families = {family for family, _ in faces}
        licence_dir = ASSETS / "fonts" / "licenses"
        for name in files:
            slug = name.split("-latin-")[0]
            self.assertTrue((licence_dir / (slug + "-LICENSE.txt")).is_file(), name)
        licences = "".join(p.read_bytes().decode("utf-8") for p in licence_dir.glob("*.txt"))
        self.assertEqual(len(list(licence_dir.glob("*.txt"))), len({n.split("-latin-")[0] for n in files}))
        self.assertEqual(licences.count("SIL OPEN FONT LICENSE Version 1.1"), 9)
        self.assertNotRegex(licences, "(?i)with reserved font name")
        # Every preset names a bundled family first for headings and for text, then system fallbacks.
        stacks = re.findall(r'--font-(?:display|body): "([^"]+)",', text("css/styles.css"))
        self.assertEqual(len(stacks), 2 * len(STYLES))
        self.assertTrue(set(stacks) <= families, set(stacks) - families)
        self.assertEqual(set(stacks), families)
        readme = text("fonts/README.md")
        for name in files:
            self.assertIn(name, readme)

    def test_assets_load_nothing_from_other_hosts(self):
        for path in sorted(ASSETS.rglob("*")):
            if path.suffix in (".css", ".js"):
                body = path.read_bytes().decode("utf-8")
                with self.subTest(file=path.name):
                    self.assertNotRegex(body, r"https?://|@import|url\((?!\"\.\./fonts/[\w.-]+\.woff2\"\))")

    def test_stylesheets_do_not_reorder_blocks_that_take_focus(self):
        # `order` moves a block on screen but not in the tab sequence. Only blocks with nothing
        # focusable in them may be moved: the hero figure and the product gallery.
        allowed = {'html[data-hero="center"] .hero figure', 'html[data-layout="rail"] .gallery'}
        moved = set()
        for name in ("base", "styles", "layouts", "effects"):
            css = re.sub(r"/\*.*?\*/", "", text("css/%s.css" % name), flags=re.S)
            for selector, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
                if re.search(r"(?<![\w-])order\s*:", body):
                    moved.add(selector.strip())
        self.assertEqual(moved, allowed)
        self.assertNotRegex(text("css/layouts.css"), r"row-reverse|column-reverse|direction\s*:\s*rtl")


if __name__ == "__main__":
    unittest.main()
