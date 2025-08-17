import subprocess

# Start the websocket server in a separate process
websocket_server = subprocess.Popen(['python3', 'dataManagement/websocketServer.py'])

# Start the data pipeline in a separate process
data_pipeline = subprocess.Popen(['python3', 'dataManagement/dataForwarder.py'])

# Wait for both processes to complete
websocket_server.wait()
data_pipeline.wait()