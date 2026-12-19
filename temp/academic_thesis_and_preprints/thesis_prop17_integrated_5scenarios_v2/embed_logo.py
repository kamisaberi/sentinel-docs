#!/usr/bin/env python3
import os

def main():
    target_path = "mehrastan_logo.png"
    print(f"[INFO] Initializing institutional emblem setup -> '{target_path}'")
    
    input_candidates = ["input_logo.png", "logo.png", "source_logo.png"]
    copied = False
    for candidate in input_candidates:
        if os.path.exists(candidate):
            with open(candidate, "rb") as src, open(target_path, "wb") as dst:
                dst.write(src.read())
            print(f"[SUCCESS] Copied user-provided logo from '{candidate}' to '{target_path}'.")
            copied = True
            break
            
    if not copied and not os.path.exists(target_path):
        print("[NOTICE] Please save your official university logo image as 'mehrastan_logo.png' in this directory.")

if __name__ == "__main__":
    main()
