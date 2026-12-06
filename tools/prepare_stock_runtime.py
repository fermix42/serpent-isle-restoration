"""Prepare an isolated x64 runtime from an extracted official Windows installer.

Extract with innounp first; do not execute the installer. Files with duplicate
architecture suffixes are selected according to its ordinary x64 file mapping.
No original game assets, existing configuration, or saves are copied.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--extracted', type=Path, required=True)
    p.add_argument('--installer', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    if a.output.exists():
        raise ValueError('Use a fresh output directory')
    source = a.extracted/'{app}'
    script = (a.extracted/'install_script.iss').read_text(encoding='utf-8-sig')
    if 'Exult,2.exe' not in script or 'Is64BitInstallMode' not in script:
        raise ValueError('Unrecognized official installer architecture mapping')
    a.output.mkdir(parents=True)
    for file in source.iterdir():
        if file.is_file() and (',2.' in file.name or
                (',' not in file.name and file.suffix.lower() in ('.dll', '.txt', '.html'))):
            shutil.copy2(file, a.output/file.name.replace(',2.', '.'))
    shutil.copytree(source/'data', a.output/'data')
    result = subprocess.run([str((a.output/'Exult.exe').resolve()), '--version'],
                            cwd=a.output, capture_output=True)
    version = (result.stdout+result.stderr).decode('utf-8', errors='replace')
    if result.returncode or 'Exult version' not in version:
        raise ValueError('Official executable version verification failed')
    sha = lambda f: hashlib.sha256(f.read_bytes()).hexdigest()
    receipt = {'installer_sha256': sha(a.installer), 'version_output': version,
               'files': {str(f.relative_to(a.output)): sha(f)
                         for f in sorted(a.output.rglob('*')) if f.is_file()},
               'gameplay_validation': 'NOT TESTED',
               'engine_modifications': False}
    (a.output/'official-provenance.json').write_text(json.dumps(receipt, indent=2)+'\n')
    print(version)


if __name__ == '__main__':
    main()
