import subprocess
import time
import re
import platform

def get_wifi_info():
    """Get comprehensive WiFi information"""
    try:
        result = subprocess.check_output("netsh wlan show interfaces", shell=True, universal_newlines=True)
        
        wifi_data = {}
        for line in result.split('\n'):
            line = line.strip()
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip()
                value = value.strip()
                
                if 'Name' in key and 'Description' not in key:
                    wifi_data['adapter'] = value
                elif 'SSID' in key and 'BSSID' not in key:
                    wifi_data['ssid'] = value
                elif 'State' in key:
                    wifi_data['state'] = value
                elif 'Channel' in key:
                    wifi_data['channel'] = value
                elif 'Band' in key:
                    wifi_data['band'] = value
                elif 'Signal' in key:
                    signal_match = re.search(r'(\d+)%', value)
                    wifi_data['signal'] = int(signal_match.group(1)) if signal_match else 0
                    wifi_data['signal_raw'] = value
                elif 'Receive rate' in key:
                    wifi_data['receive_rate'] = value
                elif 'Transmit rate' in key:
                    wifi_data['transmit_rate'] = value
                elif 'Authentication' in key:
                    wifi_data['auth'] = value
                elif 'Profile' in key:
                    wifi_data['profile'] = value
        
        # Add OS info
        wifi_data['os'] = f"{platform.system()}{platform.release()}"
        
        return wifi_data
    except:
        return {}

def main():
    print("WiFi Monitor - Format: (OS, Band, Channel, SSID, RX Rate, TX Rate, Auth, Profile, Adapter)")
    print("Press Ctrl+C to stop")
    
    try:
        while True:
            current_time = time.strftime("%H:%M:%S")
            wifi_info = get_wifi_info()
            
            if wifi_info.get('state') == 'connected' and wifi_info.get('ssid'):
                signal = wifi_info.get('signal', 0)
                signal_bars = "█" * int(signal * 0.8) + "░" * (80 - int(signal * 0.8))
                
                # Clean up rates to remove 'Mbps'
                rx_rate = wifi_info.get('receive_rate', 'N/A').replace(' Mbps', '')
                tx_rate = wifi_info.get('transmit_rate', 'N/A').replace(' Mbps', '')
                
                print(f"[{current_time}] Signal: {signal}% [{signal_bars}]")
                print(f"Checking Wi-Fi ✅ Connected to ('{wifi_info.get('os', 'N/A')}', '{wifi_info.get('band', 'N/A')}', '{wifi_info.get('channel', 'N/A')}', '{wifi_info.get('ssid', 'N/A')}', '{rx_rate}', '{tx_rate}', '{wifi_info.get('auth', 'N/A')}', '{wifi_info.get('profile', 'N/A')}', '{wifi_info.get('adapter', 'N/A')}')")
                print()
            else:
                print(f"[{current_time}] Checking Wi-Fi ❌ Not connected")
                print()
            
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\nWiFi monitor stopped")
        input("Press Enter to exit...")
    except Exception as e:
        print(f"\n❌ Error occurred: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
