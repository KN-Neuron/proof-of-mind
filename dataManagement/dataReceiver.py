import socket
import base64

async def udp_receive(listen_port):

    receiver_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    receiver_socket.bind(("", listen_port))

    print(f"Listening for incoming UDP packets on port {listen_port}...")


    while True:
        data, addr = receiver_socket.recvfrom(1024) 
    
        decoded_data = data.decode('utf-8')

    

        # Split the decoded string by commas to get each float value
        float_values = decoded_data.strip().split(',')

        # Convert the split strings to float
        float_values = [float(value) for value in float_values if value]

        print(f"Received message from {addr}: {float_values}")

        return data
    


import csv

def udp_receive_solo(listen_port):
    receiver_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    receiver_socket.bind(("", listen_port))

    print(f"Listening for incoming UDP packets on port {listen_port}...")

    # Open or create a CSV file to save the float values
    with open('received_data.csv', 'a', newline='') as file:
        writer = csv.writer(file)

        while True:
            data, addr = receiver_socket.recvfrom(1024)
            decoded_data = data.decode('utf-8')

            # Split the decoded string by commas to get each float value
            float_values = decoded_data.strip().split(',')

            # Convert the split strings to float
            float_values = [float(value) for value in float_values if value]

            print(f"Received message from {addr}: {float_values}")

            # Write the list of float values to the CSV file
            writer.writerow(float_values)


def main():
    udp_receive_solo(7000)

if __name__ == "__main__":
    main()

        


# udp_receive(7000)