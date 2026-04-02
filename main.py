import subprocess
import os
import time

# ADB y logica

def adb_call(cmd):
    """Ejecuta comandos de forma segura y limpia."""
    try:
        run = subprocess.run(f"adb {cmd}", shell=True, capture_output=True, text=True)
        return run.stdout.strip()
    except:
        return ""

def connect_logic():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("="*50)
    print("   Xne Optimizador | Xne")
    print("="*50)
    
    # Resetear el motor
    print("[*] Reiniciando puente de comunicación...")
    adb_call("kill-server")
    adb_call("start-server")
    
    # Bucle de detección infinita
    while True:
        devices = adb_call("devices")
        # ID real
        lineas_con_dispositivo = [l for l in devices.splitlines() if "device" in l and "List" not in l]
    
        if lineas_con_dispositivo:
            # Tomamos la primera línea válida
            device_info = lineas_con_dispositivo[0].split('\t')[0]
            device_id = adb_call("get-serialno")
            modelo = adb_call("shell getprop ro.product.model")
        
            print(f"\n✅ DETECTADO: {modelo} [{device_id}]")
            return modelo
    
        elif "unauthorized" in devices:
            print("[!] ERROR DE AUTORIZACION: Acepta el permiso en pantalla", end='\r')
        else:
            print("[*] Buscando puerto USB...", end='\r')
    
        time.sleep(1.5)

# --- PROGRAMA PRINCIPAL ---

if __name__ == "__main__":
    dispositivo = connect_logic()
    
    # Menú
    
    while True:
        print(f"\n--- MENÚ: {dispositivo} ---")
        print("1. Optimizar RAM\n2. Baja Resolución a 720x1605\n3. Obtener resolución actual\n4. Restablecer de fabrica la configuración de resolución\n0. Salir")
        opc = input("\nXne_Terminal >> ")
        
        if opc == "1":
            print("[*] Purgando procesos...")
            adb_call("shell am kill-all")
            print("Listo.")
            time.sleep(2)
            print("\n" * 50)
            time.sleep(2)
            
        elif opc == "2":
            adb_call("shell wm size 720x1605")
            print("Resolución ajustada.")
            time.sleep(2)
            print("\n" * 50)
            time.sleep(2)
            
        elif opc == "3":
            print("Obteniendo resolución actual...")
            resolucion = adb_call("shell wm size")
            print(f"Resolución Detectada: {resolucion}")
            time.sleep(2)
            print("\n" * 50)
            time.sleep(2)
            
        elif opc == "4":
            print("\n---Restauración de fabrica---")
            adb_call("shell wm size reset")
            adb_call("shell wm density reset")
            time.sleep(2)
            print("\n" * 50)
            time.sleep(2)
            
        elif opc == "0":
            break