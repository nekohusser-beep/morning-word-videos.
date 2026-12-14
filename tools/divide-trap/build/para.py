"""Depth-parallax stills: a painted still + its depth map -> a moving 2.5D camera shot (free, OpenCV only)."""
import numpy as np, cv2
W, H = 1080, 1920
SW, SH = 1404, 2496          # source canvas (1.3x cover) so pans and parallax never show an edge
_GX, _GY = np.meshgrid(np.arange(SW, dtype=np.float32), np.arange(SH, dtype=np.float32))


class Para:
    def __init__(self, path, dpath, grade=None, flip=False):
        im = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
        d = cv2.imread(dpath, cv2.IMREAD_UNCHANGED)
        if d is None: d = np.full(im.shape[:2], 128, np.uint8)
        if d.ndim == 3: d = d[..., 0]
        d = d.astype(np.float32); d = (d - d.min()) / max(d.max() - d.min(), 1e-6)     # 1 = near
        if flip: im = im[:, ::-1]; d = d[:, ::-1]
        r = max(SW / im.shape[1], SH / im.shape[0])
        nw, nh = int(im.shape[1] * r + 0.5), int(im.shape[0] * r + 0.5)
        im = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_LANCZOS4)
        d = cv2.resize(d, (nw, nh), interpolation=cv2.INTER_CUBIC)
        x = (nw - SW) // 2; y = (nh - SH) // 2
        im = im[y:y + SH, x:x + SW]; d = d[y:y + SH, x:x + SW]
        im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2.2), -0.35, 0)   # light unsharp after upscale
        if grade is not None: im = grade(im)
        self.im = np.ascontiguousarray(im)
        self.d = np.ascontiguousarray(cv2.GaussianBlur(d, (0, 0), 7) - 0.5)           # soft edges: no tearing

    def frame(self, z=1.0, px=0.0, py=0.0, dx=0.0, dy=0.0, dz=0.0, bright=1.0):
        """z zoom (1 = full 1080x1920 window of the 1.3x canvas), px/py pan -1..1, dx/dy parallax px for the nearest plane, dz dolly"""
        if dx or dy or dz:
            mx = _GX + dx * self.d - (_GX - SW / 2) * dz * self.d
            my = _GY + dy * self.d - (_GY - SH / 2) * dz * self.d
            src = cv2.remap(self.im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            src = self.im
        k = max(z, 1.0) * (W / SW)                                  # z=1 shows the whole canvas; zoom in from there
        hw, hh = W / (2 * k), H / (2 * k)
        cx = SW / 2 + px * (SW / 2 - hw); cy = SH / 2 + py * (SH / 2 - hh)
        M = np.float32([[k, 0, W / 2 - k * cx], [0, k, H / 2 - k * cy]])
        f = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if bright != 1.0: f = cv2.convertScaleAbs(f, alpha=bright, beta=0)
        return f
