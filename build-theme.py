"""Build the Windows desktop theme with Python and Windows Cabinet Maker."""

from argparse import ArgumentParser
from pathlib import Path
from shutil import copyfile, which
from struct import unpack_from
from subprocess import run
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
PACK_NAME = "The Work of Salvation - WEB.deskthemepack"
THEME_NAME = "The Work of Salvation.theme"
IMAGE_NAMES = [f"{i:02}.jpg" for i in range(1, 16)]


def cabinet_entries(cabinet):
    data = cabinet.read_bytes()
    if data[:4] != b"MSCF":
        raise ValueError("Cabinet Maker did not produce a Cabinet file")
    offset, = unpack_from("<I", data, 16)
    count, = unpack_from("<H", data, 28)
    entries = set()
    for _ in range(count):
        start = offset + 16
        end = data.index(0, start)
        entries.add(data[start:end].decode("ascii"))
        offset = end + 1
    return entries


def build(output):
    makecab = which("makecab.exe")
    if makecab is None:
        raise SystemExit("Run this build on Windows, where makecab.exe is available.")

    with TemporaryDirectory() as temp:
        stage = Path(temp)
        copyfile(ROOT / THEME_NAME, stage / THEME_NAME)
        for name in IMAGE_NAMES:
            copyfile(ROOT / "DesktopBackground" / name, stage / name)
        directives = stage / "theme.ddf"
        settings = [
            ".OPTION EXPLICIT",
            ".Set Cabinet=ON",
            ".Set Compress=ON",
            ".Set CompressionType=MSZIP",
            ".Set MaxDiskSize=0",
            f'.Set CabinetNameTemplate="{PACK_NAME}"',
            ".Set DiskDirectoryTemplate=.",
            f'"{THEME_NAME}" "{THEME_NAME}"',
            ".Set DestinationDir=DesktopBackground",
            *IMAGE_NAMES,
        ]
        directives.write_bytes(("\r\n".join(settings) + "\r\n").encode("ascii"))
        run([makecab, "/V0", "/F", directives.name], cwd=stage, check=True)
        pack = stage / PACK_NAME
        expected = {THEME_NAME, *(f"DesktopBackground\\{name}" for name in IMAGE_NAMES)}
        if cabinet_entries(pack) != expected:
            raise ValueError("The theme pack does not contain the expected files")
        output.parent.mkdir(parents=True, exist_ok=True)
        copyfile(pack, output)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / PACK_NAME)
    args = parser.parse_args()
    build(args.output)
    print(f"Built {args.output}")
