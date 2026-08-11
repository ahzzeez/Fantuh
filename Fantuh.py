import subprocess
import animation
import time
import webbrowser
import pyautogui
print('''
                                              ▄▄        
▀███▀▀▀███                    ██             ███        
  ██    ▀█                    ██              ██        
  ██   █  ▄█▀██▄ ▀████████▄ ██████▀███  ▀███  ███████▄  
  ██▀▀██ ██   ██   ██    ██   ██    ██    ██  ██    ██  _  ,--()
  ██   █  ▄█████   ██    ██   ██    ██    ██  ██    ██ ( )-'-.------|>
  ██     ██   ██   ██    ██   ██    ██    ██  ██    ██  "     `--[]
▄████▄   ▀████▀██▄████  ████▄ ▀████ ▀████▀███▄███  ████▄  

8BitDo Xbox 3-Mode Controller Bluetooth-USB Connection Automation Tool       
2026 Ahzzeez All Rights Reserved                                                 
-----------------------------------------------------------------------
''') 
target = input("What is the name of the target USB device? ")
def find_connection(connection_target):
    '''Checks to see if target device is present in data received from PowerShell command'''
    data = str(subprocess.check_output(f"powershell Get-PnpDevice -PresentOnly | Where-Object {{ $_.FriendlyName -match '^{connection_target}' }}"))
    return data

unconnected = True;
wait = animation.Wait('bar')
wait.start()
while True:
    while unconnected:
        time.sleep(1)
        x = find_connection(target)
        if x != "b''":
            wait.stop()
            print("Connection established!")
            unconnected = False;
            webbrowser.open("https://www.xbox.com/en-US/play/consoles/launch/F4001D7729CDF2F0")
            while not unconnected:
                time.sleep(1)
                x = find_connection(target);
                if x == "b''":
                    unconnected = True;
                    pyautogui.click()
                    pyautogui.hotkey('ctrl', 'w')
                    print("Disconnected!")
