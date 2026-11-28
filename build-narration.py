"""Erzeugt die Erzählspuren (WAV) vor dem Kopieren der Web-Dateien.

Reihenfolge je Datei: Piper (neuronale deutsche Stimme) -> macOS 'say' -> espeak-ng.
Piper-Modell wird beim ersten Lauf aus dem Piper-Voice-Repository geladen (nur in CI/online).
Mit NARR_ENGINE=espeak|say|piper lässt sich die Engine erzwingen.
"""
import json, os, platform, shutil, subprocess, sys, urllib.request
from pathlib import Path

VOICE = os.environ.get('NARR_VOICE', 'de_DE-thorsten-high')
BASE = 'https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0/de/de_DE/thorsten/high/'
MODELS = Path('.voices')
OUT = Path('www/assets/voice')
FORCED = os.environ.get('NARR_ENGINE')

def piper_model():
    """Lädt das Stimmmodell einmalig und gibt den Pfad zurück (None bei Fehler)."""
    MODELS.mkdir(exist_ok=True)
    onnx, cfg = MODELS / (VOICE + '.onnx'), MODELS / (VOICE + '.onnx.json')
    try:
        for f in (onnx, cfg):
            if not f.exists():
                print('Lade Stimme', f.name)
                urllib.request.urlretrieve(BASE + f.name, f)
        return onnx
    except Exception as err:
        print('Piper-Stimme nicht verfügbar:', err)
        return None

def render_piper(text, target, model):
    subprocess.run([sys.executable, '-m', 'piper', '-m', str(model), '-f', str(target),
                    '--length-scale', '1.08', '--sentence-silence', '0.35'],
                   input=text.encode('utf-8'), check=True)

def render_say(text, target):
    subprocess.run(['say', '-v', 'Anna', '-o', str(target), '--file-format=WAVE',
                    '--data-format=LEI16@22050', text], check=True)

def render_espeak(text, target):
    subprocess.run(['espeak-ng', '-v', 'de', '-s', '140', '-w', str(target), text], check=True)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    texts = json.loads(Path('narration.json').read_text(encoding='utf-8'))
    model = None
    if FORCED in (None, 'piper'):
        model = piper_model()
    for name, text in texts.items():
        target = OUT / (name + '.wav')
        done = False
        if model and FORCED in (None, 'piper'):
            try:
                render_piper(text, target, model); done = True
            except Exception as err:
                print('Piper fehlgeschlagen, Fallback:', name, err)
        if not done and FORCED in (None, 'say') and platform.system() == 'Darwin':
            render_say(text, target); done = True
        if not done:
            render_espeak(text, target); done = True
        print('ok', name, target.stat().st_size // 1024, 'KB')

if __name__ == '__main__':
    main()
