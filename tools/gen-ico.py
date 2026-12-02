#!/usr/bin/env python3
"""生成 favicon.ico（16/32/48 三档，纯标准库，无第三方依赖）。
图形与 favicon.svg / logo-mark.svg 保持一致：圆角方块 + 折线标识。"""
import struct
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BRAND = (0x3B, 0x79, 0xE0)
BRAND_DARK = (0x2A, 0x5C, 0xB8)
LIGHT = (0xE8, 0xEE, 0xF7)
TRANSPARENT = (0, 0, 0, 0)


def make_icon(size):
    px = [[None] * size for _ in range(size)]
    pad = max(1, size // 16)
    r = max(2, size // 5)

    def inside(x, y):
        if x < pad or y < pad or x >= size - pad or y >= size - pad:
            return False
        # 圆角
        cx = min(x - pad, size - pad - 1 - x)
        cy = min(y - pad, size - pad - 1 - y)
        if cx < r and cy < r:
            dx, dy = r - cx, r - cy
            return dx * dx + dy * dy <= r * r
        return True

    # 标识折线（与 SVG 中 M6 16 L11 8 L15 14 L18 10 同形的简化版）
    pts = [(0.16, 0.66), (0.42, 0.30), (0.60, 0.56), (0.76, 0.38)]
    stroke = max(1, size // 14)

    def near_polyline(x, y):
        for i in range(len(pts) - 1):
            x1, y1 = pts[i][0] * size, pts[i][1] * size
            x2, y2 = pts[i + 1][0] * size, pts[i + 1][1] * size
            dx, dy = x2 - x1, y2 - y1
            seg = dx * dx + dy * dy
            t = 0.0 if seg == 0 else max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / seg))
            if (x - (x1 + t * dx)) ** 2 + (y - (y1 + t * dy)) ** 2 <= stroke * stroke:
                return True
        return False

    for y in range(size):
        for x in range(size):
            if not inside(x, y):
                px[y][x] = TRANSPARENT
            elif near_polyline(x, y):
                px[y][x] = LIGHT + (255,)
            else:
                c = BRAND if y < size * 0.55 else BRAND_DARK
                px[y][x] = c + (255,)

    # BMP DIB：行自下而上，BGRA，附 1bit AND 掩码
    dib = struct.pack('<IiiHHIIiiII', 40, size, size * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    rows = bytearray()
    for y in range(size - 1, -1, -1):
        for x in range(size):
            b, g, r_, a = px[y][x]
            rows += struct.pack('<BBBB', b, g, r_, a)
    mask_row = ((size + 31) // 32) * 4
    mask = bytes(mask_row * size)
    return dib + bytes(rows) + mask


def main():
    sizes = [16, 32, 48]
    images = [make_icon(s) for s in sizes]
    out = bytearray()
    out += struct.pack('<HHH', 0, 1, len(sizes))
    offset = 6 + 16 * len(sizes)
    for size, data in zip(sizes, images):
        w = 0 if size >= 256 else size
        h = 0 if size >= 256 else size
        out += struct.pack('<BBBBHHII', w, h, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    for data in images:
        out += data

    path = os.path.join(ROOT, 'favicon.ico')
    with open(path, 'wb') as f:
        f.write(bytes(out))
    print('favicon.ico:', os.path.getsize(path), 'bytes')


if __name__ == '__main__':
    main()
