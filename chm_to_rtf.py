#!/usr/bin/env python3
"""Convert a CHM help file into an RTF document.

This script relies on two external tools:

* ``extract_chmLib`` to unpack the CHM archive.
* ``pandoc`` to convert HTML to RTF.

Both commands must be available on the system ``PATH``.
"""
import argparse
import pathlib
import shutil
import subprocess
tempfile = __import__('tempfile')


def convert_chm_to_rtf(chm_path: pathlib.Path, output_path: pathlib.Path) -> None:
    """Extract *chm_path* and convert the first HTML file to RTF.

    Parameters
    ----------
    chm_path: pathlib.Path
        Path to the CHM file that will be converted.
    output_path: pathlib.Path
        Desired output RTF file.
    """
    chm_path = chm_path.resolve()
    output_path = output_path.resolve()

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = pathlib.Path(tmpdir)
        # Unpack the CHM archive
        subprocess.check_call([
            "extract_chmLib",
            str(chm_path),
            str(tmpdir_path),
        ])

        # Locate an HTML file to feed into pandoc.
        html_files = sorted(tmpdir_path.rglob("*.htm")) + sorted(
            tmpdir_path.rglob("*.html")
        )
        if not html_files:
            raise RuntimeError("No HTML files found inside the CHM archive")

        source_html = html_files[0]
        subprocess.check_call([
            "pandoc",
            str(source_html),
            "-o",
            str(output_path),
        ])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convert a CHM help file to RTF using extract_chmLib and pandoc",
    )
    parser.add_argument("chm", type=pathlib.Path, help="input CHM file")
    parser.add_argument(
        "output", type=pathlib.Path, help="path to the resulting RTF file"
    )
    args = parser.parse_args()
    convert_chm_to_rtf(args.chm, args.output)


if __name__ == "__main__":
    main()
