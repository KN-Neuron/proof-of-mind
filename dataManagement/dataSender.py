import socket
import base64
import requests

def udp_send(destination_ip, destination_port, message):

    sender_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


    message_bytes = message.encode('utf-8')
    encoded_message = base64.b64encode(message_bytes)


    sender_socket.sendto(encoded_message, (destination_ip, destination_port))
    sender_socket.close()
   # print(f"Sent message to {destination_ip}:{destination_port}")





import websocket
import json

def send_data_via_websocket(destination_ip, destination_port, message):
    ws_url = f'ws://{destination_ip}:{destination_port}'
    ws = websocket.create_connection(ws_url)
    

    if isinstance(message, dict):
        message = json.dumps(message)  
    
    ws.send(message)
    print(f"Sent message to {ws_url}")
    ws.close()

def connectToWebsocket(destination_ip, destination_port):
    ws_url = f'ws://{destination_ip}:{destination_port}'
    ws = websocket.create_connection(ws_url)
    return ws

def send_data_with_websocket(ws, message):
    if isinstance(message, dict):
        message = json.dumps(message)  
    
    ws.send(message)
    print(f"Sent message to {ws.url}")


# send_data_via_websocket("192.168.192.1", 8000, "Hello, World!")


# udp_send("192.168.192.1", 7000, "Hello, World!")