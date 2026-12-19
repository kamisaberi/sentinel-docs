#!/usr/bin/env python3
import os, sys, zlib, struct
from pathlib import Path

def generate_pure_png_logo(filepath: str, width: int = 400, height: int = 240) -> None:
    raw_pixels = bytearray(width * height * 4)
    def set_pixel(x, y, r, g, b, a=255):
        if 0 <= x < width and 0 <= y < height:
            idx = (y * width + x) * 4
            raw_pixels[idx:idx+4] = bytes((r, g, b, a))

    navy = (26, 35, 126, 255)
    cyan = (2, 136, 209, 255)
    cx, cy = width // 2, int(height * 0.75)
    r_outer, r_inner = int(height * 0.58), int(height * 0.42)
    t_outer, t_inner = 14, 10

    for y in range(0, cy + 1):
        for x in range(0, width):
            dist = ((x - cx)**2 + (cy - y)**2)**0.5
            if abs(dist - r_outer) <= t_outer:
                set_pixel(x, y, *navy)
            if abs(dist - r_inner) <= t_inner:
                set_pixel(x, y, *cyan)

    for y in range(cy, height - 15):
        for x in range(cx - r_outer - t_outer, cx - r_outer + t_outer + 1): set_pixel(x, y, *navy)
        for x in range(cx + r_outer - t_outer, cx + r_outer + t_outer + 1): set_pixel(x, y, *navy)
        for x in range(cx - r_inner - t_inner, cx - r_inner + t_inner + 1): set_pixel(x, y, *cyan)
        for x in range(cx + r_inner - t_inner, cx + r_inner + t_inner + 1): set_pixel(x, y, *cyan)

    apex_y = cy - r_outer - 18
    for y in range(apex_y - 12, apex_y + 13):
        for x in range(cx - 12, cx + 13):
            d = ((x - cx)**2 + (y - apex_y)**2)**0.5
            if d <= 12: set_pixel(x, y, *navy)
            if d <= 6: set_pixel(x, y, *cyan)

    png_data = bytearray(b"\x89PNG\r\n\x1a\n")
    ihdr_payload = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png_data.extend(struct.pack(">I", len(ihdr_payload)) + b"IHDR" + ihdr_payload + struct.pack(">I", zlib.crc32(b"IHDR" + ihdr_payload)))
    scanlines = bytearray()
    for y in range(height):
        scanlines.append(0)
        scanlines.extend(raw_pixels[y * width * 4 : (y + 1) * width * 4])
    compressed = zlib.compress(bytes(scanlines), level=9)
    png_data.extend(struct.pack(">I", len(compressed)) + b"IDAT" + compressed + struct.pack(">I", zlib.crc32(b"IDAT" + compressed)))
    png_data.extend(struct.pack(">I", 0) + b"IEND" + struct.pack(">I", zlib.crc32(b"IEND")))
    with open(filepath, "wb") as f: f.write(png_data)
    print(f"[SUCCESS] Synthesized autonomous emblem: {filepath}")

def try_pdf_extraction(output_path: str) -> bool:
    try:
        import fitz
        for pdf in Path(".").glob("*.pdf"):
            doc = fitz.open(str(pdf))
            if "مهر آستان" in doc[0].get_text():
                pix = doc[0].get_pixmap(clip=fitz.Rect(230, 15, 365, 85), dpi=300, alpha=True)
                pix.save(output_path)
                print(f"[SUCCESS] Extracted emblem from {pdf}")
                return True
    except Exception:
        pass
    return False

if __name__ == "__main__":
    if not try_pdf_extraction("mehrastan_logo.png"):
        generate_pure_png_logo("mehrastan_logo.png")
