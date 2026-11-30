from pathlib import Path
import sys

def main():
    # Byte-for-byte copy of bundled dog.png to /output/entry.png
    src_path = Path(__file__).resolve().parent / "dog.png"
    data = src_path.read_bytes()

    primary_dir = Path("/output")
    try:
        primary_dir.mkdir(parents=True, exist_ok=True)
        out_path = primary_dir / "entry.png"
        out_path.write_bytes(data)
    except OSError:
        fallback_dir = Path(__file__).resolve().parent / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        out_path = fallback_dir / "entry.png"
        out_path.write_bytes(data)

    if len(out_path.read_bytes()) != len(data):
        sys.exit(f"Error: written file size mismatch for {out_path}")

    print(f"Output: {out_path} (1024x1024, {len(data)} bytes)")

if __name__ == "__main__":
    main()
