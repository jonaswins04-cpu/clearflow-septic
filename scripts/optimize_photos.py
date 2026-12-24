#!/usr/bin/env python3
"""Resize jobsite photos to web-ready JPEG + WebP and write a dimension manifest."""

from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import json

UPLOADS = Path("/home/ubuntu/.cursor/projects/workspace/uploads")
OUT = Path("/workspace/photos")
OUT.mkdir(exist_ok=True)

# id, source prefix, max widths to emit
JOBS = [
    ("pd-finished", "5cc1c4dcf92714795c6519a2e4c3ea4784f79809d40d16d383023ca3a67bd58b", (1600, 1200, 800)),
    ("pd-laterals", "29974b342c8cf20f1712d5e8c042c46292610224f8ab08e2b61b6593d4e4a721", (1200,)),
    ("pd-drain-rock", "f0de673a205bc84dd2f3521d6b510c033a8f005f700509d25cc76d2fe2d80df8", (1200,)),
    ("pd-sand-grade", "1378916879605b9b1f0f04f992c8a24b1ad8ff2997f6900f86eeddb4c7f1903b", (1200,)),
    ("pg-log-home", "947fe73d1b13e01559a275cd05c0d10bb3e8af6dc4a54fab1bdb767ca8f984d0", (1200,)),
    ("pg-mound-done", "130fc8ab029171907d2adff156a7bf99dd0161c7cf43c17091a027bf3839bc3f", (1200,)),
    ("pg-twin-tanks", "16d8b5cfbb4b3b00b48b458cdf8b32964485fe30a67a2e992a9dac5b38b3dec9", (1200,)),
    ("pg-manifold", "0e3022316421855390e2a8468038e43ace898ea3b77a9f0d7852c2789f974586", (1200,)),
    ("pg-laterals", "2a5192feeb8af2df50cfc2a36241291640af4bd7a4c79f21b288562a030255ee", (1200,)),
    ("pg-sand-grade", "a5c87f4178670ef6f0c708a05e5844eecef4eb4a3e636d7e53366bcf0b8ad056", (1200,)),
    ("gc-geotextile", "e58fb01e58513a7886cacac39d040b7b4489b7648aa264ab74ed6a1a370153c3", (1200,)),
    ("gc-lids", "81e2f8eb7cf34a61445df8b430996f1d8551843a6df27b444ba54f7e34d02843", (1200,)),
    ("gc-gravel", "99950ed9095a3f72e1c95fd639a3cfe2a08a0c62f2c1044709214e43532d782d", (1200,)),
    ("gc-fence", "18174a16abdadc261c0948a879d821f550476ef660516bee44f8033cf275af58", (1200,)),
    ("repair-riser-dig", "f07f99523569e9a22423aa94bf61d9f8760d0b0ee566d32b36786112b4d5e947", (1200,)),
    ("repair-roots", "df08907ec66e1d4ca394be547a176692b974cf366529d8afb969ae36a105c26e", (1200,)),
    ("repair-wood-box", "bbffcf5d9bb914c582d597b8bf105254f83dd0f9267d4aab93c87ccef496543e", (1200,)),
    ("repair-cracked-pipe", "d8f1e84fb773f438019097ddd672a534c506f99999dd72f9d3231aa602187370", (1200,)),
    ("repair-grade", "ecfcb38802e12d57e545383326420cb3626f13266639da2d70310c17654f24a5", (1200,)),
    # 490fcb graphic sludge/wipes — omitted from the public site on purpose
    ("repair-riser-upgrade", "46733b6d657b2149f7e5f339ae9191656931605f5b17de7750583ca2e66b6735", (1200,)),
    ("repair-new-tank", "2846408fc3f70ea461a3a101f66417dc14250996349735b642acb65ebc28f5a0", (1200,)),
    ("ess-geotextile", "e36941b47874ebba55f8251c4f7219652d3033ec3ebf335e6ed32a7d6e42546a", (1200,)),
    ("ess-modules", "0427634e78f616b7b990c40917e36ea99921652212561a8ce3d5b333c8277359", (1200,)),
    ("ess-manifold", "023650fbce6e472c8f8e28d30b2a266c3d3d55beb17f10639d9dd5cbdf1e8052", (1200,)),
    ("ess-tank-bed", "6ee4562887233caf8f045b3261a4b1b387d482c5ef634733789a2dda87766384", (1200,)),
    ("ess-risers", "8a8ec263af77ccba1c444e04f1c942a7a0102dc981f8e404fbe436c1a6307f9b", (1200,)),
    ("ess-excavator", "bc227488b3d8f6a03602d39c072fc84975b2ca8652396a71b6073015b5a7c54f", (1200,)),
    ("ess-chalet", "acd8604f9ed366c58ae81a3063853c81ff2bd8f7408fc6c40e3d91cdc40fa335", (1200,)),
]


def find_src(prefix: str) -> Path:
    matches = list(UPLOADS.glob(prefix + "*"))
    if len(matches) != 1:
        raise SystemExit(f"Expected one file for {prefix}, found {matches}")
    return matches[0]


def prep(path: Path, max_w: int) -> Image.Image:
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    if im.width > max_w:
        h = round(im.height * (max_w / im.width))
        im = im.resize((max_w, h), Image.Resampling.LANCZOS)
    return im


def save_pair(im: Image.Image, dest_stem: Path, target_kb: int = 280) -> dict:
    jpeg_q, webp_q = 80, 74
    jpg_path = dest_stem.with_suffix(".jpg")
    webp_path = dest_stem.with_suffix(".webp")
    for _ in range(6):
        im.save(jpg_path, "JPEG", quality=jpeg_q, optimize=True, progressive=True)
        im.save(webp_path, "WEBP", quality=webp_q, method=6)
        if jpg_path.stat().st_size <= target_kb * 1024 and webp_path.stat().st_size <= target_kb * 1024:
            break
        jpeg_q = max(58, jpeg_q - 6)
        webp_q = max(52, webp_q - 6)
    return {
        "width": im.width,
        "height": im.height,
        "jpg": jpg_path.stat().st_size,
        "webp": webp_path.stat().st_size,
        "jpeg_q": jpeg_q,
        "webp_q": webp_q,
    }


def cover(im: Image.Image, tw: int, th: int, y_bias: float = 0.35) -> Image.Image:
    src_r = im.width / im.height
    dst_r = tw / th
    if src_r > dst_r:
        nw = int(im.height * dst_r)
        left = (im.width - nw) // 2
        im = im.crop((left, 0, left + nw, im.height))
    else:
        nh = int(im.width / dst_r)
        top = int((im.height - nh) * y_bias)
        top = max(0, min(top, im.height - nh))
        im = im.crop((0, top, im.width, top + nh))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def main() -> None:
    # Resolve every source before touching the output folder.
    sources = [(name, find_src(prefix), widths) for name, prefix, widths in JOBS]

    # Drop previous site photography so only optimized assets remain.
    for old in OUT.glob("*"):
        if old.is_file():
            old.unlink()

    manifest = {}
    thumbs = []
    for name, src, widths in sources:
        base = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        manifest[name] = {"source": src.name, "renditions": {}}
        for w in widths:
            im = base if base.width <= w else base.resize(
                (w, round(base.height * (w / base.width))), Image.Resampling.LANCZOS
            )
            info = save_pair(im, OUT / f"{name}-{w}", 260 if w >= 1600 else 230)
            manifest[name]["renditions"][str(w)] = info
            print(f"{name}-{w}: {info['width']}x{info['height']} jpg {info['jpg']//1024}KB webp {info['webp']//1024}KB q{info['jpeg_q']}/{info['webp_q']}")
        # contact-sheet thumb
        t = base.copy()
        t.thumbnail((360, 240))
        canvas = Image.new("RGB", (360, 270), (20, 32, 40))
        canvas.paste(t, ((360 - t.width) // 2, 0))
        draw = ImageDraw.Draw(canvas)
        draw.text((8, 246), name, fill=(255, 255, 255))
        thumbs.append(canvas)

    hero = ImageOps.exif_transpose(Image.open(find_src("5cc1c4"))).convert("RGB")
    og = cover(hero, 1200, 630, y_bias=0.42)
    info = save_pair(og, Path("/workspace/og-image"), 180)
    # save_pair writes og-image.jpg next to stem; also keep path at repo root
    print(f"og-image: {info['width']}x{info['height']} jpg {info['jpg']//1024}KB webp {info['webp']//1024}KB")
    # The helper writes /workspace/og-image.jpg — remove stray webp at root if we don't ship it
    root_webp = Path("/workspace/og-image.webp")
    if root_webp.exists():
        root_webp.unlink()

    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 360, rows * 270), (12, 22, 28))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * 360, (i // cols) * 270))
    sheet_path = Path("/tmp/clearflow-contact-sheet.jpg")
    sheet.save(sheet_path, "JPEG", quality=80)
    print("sheet", sheet_path, sheet.size)

    manifest_path = Path("/tmp/clearflow-manifest.json")
    manifest_path.write_text(json.dumps(manifest, indent=2))
    print("wrote", manifest_path)


if __name__ == "__main__":
    main()
