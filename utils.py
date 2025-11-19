import os
import subprocess
import json
import sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_config():
    config_path = os.path.join(BASE_DIR, "config.json")
    if not os.path.exists(config_path):
        print("❌ Erro: config.json não encontrado.")
        sys.exit()
    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)

CONFIG = load_config()

ADB_EXE = os.path.join(BASE_DIR, CONFIG["adb_relative_path"].replace("/", os.sep))

def run_adb(args):
    """Roda um comando ADB usando o executável da pasta local"""
    cmd = [ADB_EXE] + args
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
        return result
    except FileNotFoundError:
        print(f"❌ Erro Crítico: Não encontrei o adb.exe em: {ADB_EXE}")
        sys.exit()

def tap(x, y):
    """Clica na tela"""
    run_adb(["shell", "input", "tap", str(x), str(y)])

def input_text(text):
    """Digita texto (ADB não aceita espaços, usamos %s)"""
    formatted = text.replace(" ", "%s")
    run_adb(["shell", "input", "text", formatted])