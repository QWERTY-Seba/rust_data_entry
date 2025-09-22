
import cv2
from detectar_inventario import detectar_inventario
import pyautogui
import win32gui
import win32ui
from ctypes import windll
import keyboard
import numpy as np 
import time
import mss
import subprocess
detector = detectar_inventario()


# for i in range(1,11):
#     img = cv2.imread(f"inventario_full_pantalla_{i}.png")
#     res = detector.loot_abierto(img)
#     print(res)    


import ctypes

# Constantes
INPUT_MOUSE = 0
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_ulong),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class INPUT(ctypes.Structure):
    class _INPUT(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT)]
    _anonymous_ = ("_input",)
    _fields_ = [("type", ctypes.c_ulong), ("_input", _INPUT)]

def click_fuerte_con_delay(delay=0.1):  # delay en segundos (15ms por defecto)
    extra = ctypes.c_ulong(0)

    # Mouse Down
    press = INPUT(
        type=INPUT_MOUSE,
        mi=MOUSEINPUT(0, 0, 0, MOUSEEVENTF_LEFTDOWN, 0, ctypes.pointer(extra))
    )

    # Mouse Up
    release = INPUT(
        type=INPUT_MOUSE,
        mi=MOUSEINPUT(0, 0, 0, MOUSEEVENTF_LEFTUP, 0, ctypes.pointer(extra))
    )

    # Enviar Mouse Down
    ctypes.windll.user32.SendInput(1, ctypes.byref(press), ctypes.sizeof(INPUT))
    time.sleep(delay)  # Mantener presionado un poco
    # Enviar Mouse Up
    ctypes.windll.user32.SendInput(1, ctypes.byref(release), ctypes.sizeof(INPUT))

def click_con_ahk(x=1437, y=676):
    ahk_path = r"C:\Program Files\AutoHotkey\v1.1.37.02\AutoHotkeyA32.exe"  # cambia esto si tienes AHK v2
    script_path = r"C:\Users\Seba\Documents\AutoHotkey\PYTHON_CLICK_LOOTALL.ahk"
    subprocess.run([ahk_path, script_path, str(x), str(y)])

def rust_tiene_focus(nombre_ventana='Rust'):
    hwnd = win32gui.GetForegroundWindow()
    titulo = win32gui.GetWindowText(hwnd)
    return nombre_ventana == titulo

def obtener_hwnd_rust(nombre_ventana='Rust'):
    def enum_callback(hwnd, resultado):
        if nombre_ventana == win32gui.GetWindowText(hwnd):
            resultado.append(hwnd)
    resultado = []
    win32gui.EnumWindows(enum_callback, resultado)
    return resultado[0] if resultado else None

def capturar_pantalla(hwnd):
    # Obtener captura completa de la ven    tana Rust
    left, top, right, bot = win32gui.GetWindowRect(hwnd)
    width = right - left
    height = bot - top

    hwndDC = win32gui.GetWindowDC(hwnd)
    mfcDC  = win32ui.CreateDCFromHandle(hwndDC)
    saveDC = mfcDC.CreateCompatibleDC()
    saveBitMap = win32ui.CreateBitmap()
    saveBitMap.CreateCompatibleBitmap(mfcDC, width, height)
    saveDC.SelectObject(saveBitMap)

    result = windll.user32.PrintWindow(hwnd, saveDC.GetSafeHdc(), 3)

    bmpinfo = saveBitMap.GetInfo()
    bmpstr = saveBitMap.GetBitmapBits(True)
    img = np.frombuffer(bmpstr, dtype=np.uint8).reshape((bmpinfo['bmHeight'], bmpinfo['bmWidth'], 4))[:, :, :3]

    win32gui.DeleteObject(saveBitMap.GetHandle())
    saveDC.DeleteDC()
    mfcDC.DeleteDC()
    win32gui.ReleaseDC(hwnd, hwndDC)

    return img

def on_key_event(event):
        if not event.event_type == 'down':
            return        
        if event.name.lower() == 'e':
            clickear_lootAll()


def capturar_pantalla():
    with mss.mss() as sct:
        bbox = {"top": 0, "left": 0, "width": 2560, "height": 1080}
        img = np.array(sct.grab(bbox))
        return img[:, :, :3]

def clickear_lootAll():
    if not rust_tiene_focus():
        print("sin focus")
        return
    tiempo_inicio = time.time()
    time.sleep(0.2)
    

    for _ in range(10):
        img = capturar_pantalla()
        res = detector.loot_abierto(img)
        if res[0]:
            tiempo_total = time.time() - tiempo_inicio
            print(f"Loot detectado en {tiempo_total:.3f} segundos")
            pyautogui.moveTo(x=1437, y=676)
            click_con_ahk()
            break

        time.sleep(0.05)
    
# keyboard.hook(on_key_event)
# keyboard.wait()



