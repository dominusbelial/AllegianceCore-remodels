"""Build the remodel PBR tier (RULES G3 step 2) as a private schema-3 pack over the real HD pack. Blender-python:
  blender -b -noaudio --factory-startup -P build_pbr_pack.py -- <convert dir> <art dir> <real hd pack> <out pack>
Per converted model (glb/<stem>/<tex>.png + <tex>.patches.json):
  palette models: basecolor = atlas; metallic/roughness per material ROLE; emission = static `glow` patches only
                  (exhaust/navlens stay unlit until the flag-gated runtime P-task); flat normal.
  textured (asteroids): basecolor = baked rock texture; roughness by resource; grain normal map from luminance.
Maps are stored row-flipped with normal green inverted (HdMaterialRenderer.ReverseMeshV for MDL atlases).
manifest native.TextureSha256 = sha256 of the swapped <tex>.mdl in the art dir."""
import bpy, sys, os, json, glob, hashlib, struct, shutil
import numpy as np
conv, art, real, out = sys.argv[sys.argv.index("--") + 1:]
ROLE = {  # role: (metallic, roughness, emissive)
    "hull": (0.15, 0.55, 0), "trim": (0.25, 0.50, 0), "metal": (1.00, 0.22, 0), "glass": (0.0, 0.05, 0),
    "glow": (0.0, 0.50, 1), "exhaust": (0.0, 0.70, 0), "navlens": (0.0, 0.15, 0), "cockpit": (0.10, 0.70, 0),
    "marking": (0.10, 0.60, 0)}
ROCK_ROUGH = {"bgrnd51": 0.70, "bgrnd55": 0.80, "bgrnd56": 0.88, "bgrnd52": 0.85, "bgrnd53": 0.95}
exec(open(os.path.join(os.path.dirname(__file__), "bcenc.py")).read())   # blocks/bc4/bc1/encode/downs/write_dds(img,path,name,bc)

def load_png(p):
    im = bpy.data.images.load(p); w, h = im.size; px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px)
    bpy.data.images.remove(im); return px.reshape(h, w, 4)[::-1, :, :3]   # top-down rows

os.makedirs(os.path.join(out, "textures"), exist_ok=True)
man = json.load(open(os.path.join(real, "manifest.json")))
for t in os.listdir(os.path.join(real, "textures")):   # real pack textures, symlinked (ours override below)
    dst = os.path.join(out, "textures", t)
    if not os.path.lexists(dst): os.symlink(os.path.join(real, "textures", t), dst)
done = 0
for pj in sorted(glob.glob(os.path.join(conv, "glb", "*", "*.patches.json"))):
    tex = os.path.basename(pj)[:-len(".patches.json")]; stem = os.path.basename(os.path.dirname(pj))
    info = json.load(open(pj)); base = load_png(pj[:-len(".patches.json")] + ".png")
    H, W = base.shape[:2]
    metal = np.zeros((H, W, 1), np.float32); rough = np.full((H, W, 1), 0.6, np.float32)
    emis = np.zeros((H, W, 3), np.float32); normal = np.zeros((H, W, 3), np.float32); normal[:] = (0.5, 0.5, 1.0)
    sidep = lambda c: os.path.join(os.path.dirname(pj), f"{stem}_{c}.png")
    if info["textured"] and os.path.exists(sidep("metal")):   # baked remodel: use its baked role maps
        metal = load_png(sidep("metal"))[..., :1]; rough = load_png(sidep("rough"))[..., :1]; emis = load_png(sidep("emis"))
        if os.path.exists(sidep("normal")): normal = load_png(sidep("normal"))
    elif info["textured"]:
        lum = base @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        r = ROCK_ROUGH.get(stem, 0.92); rough[..., 0] = r - 0.15 * np.clip((lum - lum.mean()) * 4, 0, 1)
        # grain normal from luminance as height (fine detail without touching the outline)
        hgt = lum - np.convolve(lum.ravel(), np.ones(1), "same").reshape(lum.shape) * 0
        gy, gx = np.gradient(hgt * 6.0)
        n = np.stack([-gx, -gy, np.ones_like(gx)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True)
        normal = n * 0.5 + 0.5
    else:
        for name, (u, v) in info["patches"].items():
            role = name.split(".")[0].lower(); m_, r_, e_ = ROLE.get(role, (0.3, 0.5, 0))
            gx, gy = int(u * 8), int(v * 8)   # 32-px patch grid of the 256 atlas (and its mirror)
            for (x0, y0) in ((gx * 32, gy * 32), (gx * 32, (7 - gy) * 32)):
                # atlas rows: Blender bottom-up y -> our top-down rows
                r0 = H - (y0 + 32) * H // 256; r1 = H - y0 * H // 256; c0 = x0 * W // 256; c1 = (x0 + 32) * W // 256
                metal[r0:r1, c0:c1] = m_; rough[r0:r1, c0:c1] = r_
                if e_: emis[r0:r1, c0:c1] = base[r0:r1, c0:c1]
    d = os.path.join(out, "textures", tex)
    if os.path.islink(d): os.unlink(d)
    os.makedirs(d, exist_ok=True)
    f = lambda a: a[::-1].copy()
    nrm = f(normal); nrm[..., 1] = 1 - nrm[..., 1]
    maps = {"basecolor": write_dds(f(np.maximum(base, 8 / 255)), d, "basecolor", 3), "normal": write_dds(nrm, d, "normal", 5),
            "metallic": write_dds(f(metal), d, "metallic", 4), "roughness": write_dds(f(rough), d, "roughness", 4),
            "emission": write_dds(f(emis), d, "emission", 3)}
    sha = hashlib.sha256(open(os.path.join(art, tex + ".mdl"), "rb").read()).hexdigest()
    man["textures"][tex] = {"native": {"TextureSha256": sha}, "maps": maps, "modelClass": "small",
                            "residentBytes": sum(m["residentBytes"] for m in maps.values())}
    done += 1; print("PBR", stem, tex, W, "textured" if info["textured"] else "palette")
json.dump(man, open(os.path.join(out, "manifest.json"), "w"))
for extra in ("coverage.json",):
    if os.path.exists(os.path.join(real, extra)): shutil.copy(os.path.join(real, extra), out)
print("PACK", out, "remodel textures", done); sys.stdout.flush(); os._exit(0)
