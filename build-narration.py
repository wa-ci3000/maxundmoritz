"""Render offline German story tracks before Capacitor copies the web assets."""
import json
import platform
import subprocess
from pathlib import Path

output = Path('www/assets/voice')
output.mkdir(parents=True, exist_ok=True)
for name, text in json.loads(Path('narration.json').read_text()).items():
    target = str(output / (name + '.wav'))
    if platform.system() == 'Darwin':
        command = ['say', '-v', 'Anna', '-o', target, '--file-format=WAVE', '--data-format=LEI16@22050', text]
    else:
        command = ['espeak-ng', '-v', 'de', '-s', '150', '-w', target, text]
    subprocess.run(command, check=True)
