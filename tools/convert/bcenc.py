import os, struct
import numpy as np
# --- BC encoders (vectorised; adequate quality for a test)
def blocks(a):  # (H,W,C) uint8 -> (N,16,C)
    H, W, C = a.shape
    return a.reshape(H // 4, 4, W // 4, 4, C).transpose(0, 2, 1, 3, 4).reshape(-1, 16, C).astype(np.float32)
def bc4(v):  # (N,16) -> (N,8) bytes
    a0 = v.max(1); a1 = v.min(1)
    a0q = np.round(a0).astype(np.int32); a1q = np.round(a1).astype(np.int32)
    k = np.arange(8)
    w0 = np.array([7, 0, 6, 5, 4, 3, 2, 1]) / 7.0
    pal = a0q[:, None] * w0 + a1q[:, None] * (1 - w0)
    idx = np.abs(v[:, :, None] - pal[:, None, :]).argmin(2)
    idx[a0q == a1q] = 0
    bits = np.zeros(len(v), np.uint64)
    for i in range(16): bits |= idx[:, i].astype(np.uint64) << np.uint64(3 * i)
    out = np.zeros((len(v), 8), np.uint8); out[:, 0] = a0q; out[:, 1] = a1q
    for i in range(6): out[:, 2 + i] = ((bits >> np.uint64(8 * i)) & np.uint64(255)).astype(np.uint8)
    return out
def to565(c):
    c = np.clip(np.round(c), 0, 255).astype(np.int32)
    return ((c[:, 0] >> 3) << 11) | ((c[:, 1] >> 2) << 5) | (c[:, 2] >> 3)
def from565(q):
    r = (q >> 11) & 31; g = (q >> 5) & 63; bb = q & 31
    return np.stack([(r << 3) | (r >> 2), (g << 2) | (g >> 4), (bb << 3) | (bb >> 2)], 1).astype(np.float32)
def bc1(px):  # (N,16,3) -> (N,8)
    mean = px.mean(1, keepdims=True); d = px - mean
    cov = np.einsum("nki,nkj->nij", d, d)
    ax = np.ones((len(px), 3), np.float32)
    for _ in range(8):
        ax = np.einsum("nij,nj->ni", cov, ax); ax /= np.linalg.norm(ax, axis=1, keepdims=True) + 1e-9
    t = np.einsum("nki,ni->nk", d, ax)
    e0 = mean[:, 0] + ax * t.max(1, keepdims=True); e1 = mean[:, 0] + ax * t.min(1, keepdims=True)
    q0, q1 = to565(e0), to565(e1)
    sw = q0 < q1; q0[sw], q1[sw] = q1[sw].copy(), q0[sw].copy()
    c0, c1 = from565(q0), from565(q1)
    pal = np.stack([c0, c1, (2 * c0 + c1) / 3, (c0 + 2 * c1) / 3], 1)
    idx = ((px[:, :, None, :] - pal[:, None, :, :]) ** 2).sum(3).argmin(2)
    idx[q0 == q1] = 0
    bits = np.zeros(len(px), np.uint64)
    for i in range(16): bits |= idx[:, i].astype(np.uint64) << np.uint64(2 * i)
    out = np.zeros((len(px), 8), np.uint8)
    out[:, 0] = q0 & 255; out[:, 1] = q0 >> 8; out[:, 2] = q1 & 255; out[:, 3] = q1 >> 8
    for i in range(4): out[:, 4 + i] = ((bits >> np.uint64(8 * i)) & np.uint64(255)).astype(np.uint8)
    return out
def encode(u8, bc):
    B = blocks(u8)
    if bc == 4: return bc4(B[:, :, 0])
    if bc == 5: return np.concatenate([bc4(B[:, :, 0]), bc4(B[:, :, 1])], 1)
    alpha = np.full((len(B), 16), 255.0, np.float32)
    return np.concatenate([bc4(alpha), bc1(B[:, :, :3])], 1)
def downs(a):
    H, W, C = a.shape
    return a.reshape(H // 2, 2, W // 2, 2, C).mean((1, 3))
def write_dds(img, outdir, name, bc):
    dx = {3: 78, 5: 83, 4: 80}[bc]; blk = 8 if bc == 4 else 16
    h, w = img.shape[:2]; levels = int(np.log2(max(w, h))) + 1
    header = [124, 0xA1007, h, w, ((w + 3) // 4) * ((h + 3) // 4) * blk, 0, levels] + [0] * 11
    header += [32, 4, int.from_bytes(b"DX10", "little"), 0, 0, 0, 0, 0, 0x401008, 0, 0, 0, 0]
    total = 0; a = img.astype(np.float32)
    with open(os.path.join(outdir, name + ".dds"), "wb") as f:
        f.write(b"DDS " + struct.pack("<31I", *header) + struct.pack("<5I", dx, 3, 0, 1, 0))
        for lv in range(levels):
            m = a
            if name == "normal":  # renormalise per mip
                v = m[..., :3] * 2 - 1; v /= np.linalg.norm(v, axis=2, keepdims=True) + 1e-8; m = np.concatenate([v * .5 + .5, m[..., 3:]], 2)
            u8 = np.clip(np.round(m * 255), 0, 255).astype(np.uint8)
            if u8.shape[0] < 4: u8 = np.pad(u8, ((0, 4 - u8.shape[0]), (0, 4 - u8.shape[1]), (0, 0)), mode="edge")
            enc = encode(u8, bc); f.write(enc.tobytes()); total += enc.size
            if a.shape[0] > 1: a = downs(a)
    print("DDS", name, w, h, "BC%d" % bc, levels, total)
    return {"width": w, "height": h, "format": "BC%d" % bc, "mipCount": levels, "residentBytes": total,
            "colorSpace": "sRGB" if bc == 3 else "linear"}

