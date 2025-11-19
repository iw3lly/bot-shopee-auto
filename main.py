import time
import schedule
from datetime import datetime
from utils import run_adb, tap, input_text, CONFIG

def get_latest_video():
    folder = CONFIG["video_folder_phone"]
    res = run_adb(["shell", f"ls -t \"{folder}\""])
    
    if res.returncode != 0 or not res.stdout.strip():
        return None
    
    files = res.stdout.strip().splitlines()
    videos = [f for f in files if f.lower().endswith(('.mp4', '.mov', '.mkv'))]
    return videos[0] if videos else None

def post_routine():
    print(f"\n🚀 Iniciando rotina: {datetime.now().strftime('%H:%M:%S')}")
    
    video = get_latest_video()
    if not video:
        print("⚠️ Nenhum vídeo encontrado na pasta do celular.")
        return
    
    print(f"🎬 Vídeo selecionado: {video}")
    coords = CONFIG["coordinates"]

    pkg = CONFIG["shopee_package"]
    print("📱 Abrindo App...")
    run_adb(["shell", "am", "force-stop", pkg]) 
    run_adb(["shell", "monkey", "-p", pkg, "-c", "android.intent.category.LAUNCHER", "1"])
    time.sleep(CONFIG["delay_load_app"])

    print("👆 Clicando em Adicionar (+)")
    tap(coords["btn_add_video"]["x"], coords["btn_add_video"]["y"])
    time.sleep(2)

    print("👆 Abrindo Galeria")
    tap(coords["btn_gallery"]["x"], coords["btn_gallery"]["y"])
    time.sleep(2)

    print("👆 Selecionando último vídeo")
    tap(coords["select_first_video"]["x"], coords["select_first_video"]["y"])
    time.sleep(2)

    print("👆 Avançar")
    tap(coords["btn_next"]["x"], coords["btn_next"]["y"])
    time.sleep(4)

    print("👆 Avançar (Novamente se houver edição)")
    tap(coords["btn_next"]["x"], coords["btn_next"]["y"])
    time.sleep(3)
    
    print("✍️ Escrevendo legenda...")
    tap(coords["input_title"]["x"], coords["input_title"]["y"])
    time.sleep(1)
    input_text(CONFIG["post_title"])
    run_adb(["shell", "input", "keyevent", "4"])
    time.sleep(1)

    print("🚀 PUBLICAR!")
    tap(coords["btn_publish"]["x"], coords["btn_publish"]["y"])
    
    print("✅ Processo finalizado. Aguardando upload.")

print("🤖 Robô Shopee Iniciado. Aguardando horários...")
for t in CONFIG["scheduled_times"]:
    schedule.every().day.at(t).do(post_routine)
    print(f"📅 Agendado para: {t}")

while True:
    schedule.run_pending()
    time.sleep(1)