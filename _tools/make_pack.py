"""python _tools/make_pack.py <Overtime source folder> <zip to write>: the pack Overtime downloads, made from the last commit.
Writes the sha256 of every file in terminal/ into Overtime's ai/terminal/pack.py, so Overtime runs only that code.
On GitHub the same zip is made from the tag named there."""
import hashlib, io, pathlib, subprocess, sys, zipfile
root = pathlib.Path(__file__).resolve().parents[1]; source, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
sys.path.insert(0, str(source)); from overtime_roster import __version__  # noqa: E402
tag = f'overtime-{__version__}'
data = subprocess.run(['git', '-c', 'core.autocrlf=false', 'archive', '--format=zip', f'--prefix=TallCedar-Terminal-Skills-{tag}/', 'HEAD'], cwd=root, capture_output=True, check=True).stdout
with zipfile.ZipFile(io.BytesIO(data)) as z:
    files = {n.split('/', 1)[1]: hashlib.sha256(z.read(n)).hexdigest() for n in sorted(z.namelist()) if '/terminal/' in n and not n.endswith('/')}
text = f'''"""Which terminal this Overtime runs. Written by _tools/make_pack.py of the TallCedar-Terminal-Skills repository."""
TAG = '{tag}'
URL = f'https://github.com/tallcedar-iptv/TallCedar-Terminal-Skills/archive/refs/tags/{{TAG}}.zip'
FILES = {{
''' + ''.join(f"    '{n}':\n        '{h}',\n" for n, h in files.items()) + '}\n'
(source / 'overtime_roster/ai/terminal/pack.py').write_text(text, encoding='utf-8', newline='\n'); out.write_bytes(data)
print(f'{tag}: {len(files)} code files, zip {len(data) >> 10} KB')
