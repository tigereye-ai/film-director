"""Stage the bundled film form for a chat link without overwriting user files."""
import argparse
import hashlib
import json
from pathlib import Path


def stage(folder):
    source = Path(__file__).resolve().parents[1] / "assets" / "Film_Settings.html"
    data = source.read_bytes()
    if not data or b"@magi-film-director" not in data or b'id="copy"' not in data:
        raise ValueError("The bundled form is missing required controls")
    folder = folder.resolve(strict=True)
    if not folder.is_dir():
        raise NotADirectoryError(str(folder))
    digest = hashlib.sha256(data).hexdigest()
    # A previous export may be an edited form. Preserve it even on a name collision.
    for parent in (folder, folder / ("film-" + digest[:12])):
        if parent.is_symlink():
            continue
        parent.mkdir(exist_ok=True)
        target = parent / source.name
        try:
            with target.open("xb") as output:
                output.write(data)
            created = True
        except FileExistsError:
            if target.is_symlink() or not target.is_file() or target.read_bytes() != data:
                continue
            created = False
        if target.read_bytes() != data:
            raise OSError("Form verification failed")
        return {"path": str(target), "sha256": digest, "created": created}
    raise FileExistsError("Use a new private output directory")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path, help="Existing directory in the active chat workspace")
    args = parser.parse_args()
    try:
        print(json.dumps(stage(args.output_dir), ensure_ascii=False))
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
