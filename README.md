### Hi there 👋

This repository includes a Python script for converting CHM help files to RTF documents. The script relies on two external tools:

- `extract_chmLib` to unpack the CHM archive.
- `pandoc` to transform HTML into RTF.

### Usage

```bash
python chm_to_rtf.py path/to/input.chm output.rtf
```
