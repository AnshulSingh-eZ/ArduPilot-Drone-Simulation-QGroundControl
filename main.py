import requests
from pymavlink import mavutil
id = "DroneAnshul"
def handlemsg(msg):
    # print("handling message code")
    # print(f"Lat: {msg.lat}, Lon: {msg.lon}, Alt: {msg.relative_alt/1000} m")
    # # print(f"Pitch: {msg.pitch}, Roll: {msg.roll}, Yaw: {msg.yaw}")
    # print(f"Velocity: vx={msg.vx}, vy={msg.vy}, vz={msg.vz}, Heading: {msg.hdg/100} degrees")
    # print("_______________________________________________________________________________________")
    
    sendtoweb(msg)

def sendtoweb(data):
    data = {"Lat" : data.lat/1e7, "Lon" : msg.lon/1e7, "Alt" : msg.relative_alt/1000, "DID":id}
    # response = requests.post("https://themetamaya.com/receive_data", json=data)
    # response = requests.post("http://themetamaya.com:9097/receive_data", json=data)
    response = requests.post("http://192.168.1.100:5000/receive_data", json=data)
    print(response.text)
    
drone = mavutil.mavlink_connection('udp:127.0.0.1:14550')   
drone.wait_heartbeat()
print("Connection Success!!")

while True:
    msg = drone.recv_match(type='GLOBAL_POSITION_INT', blocking=True)
    if msg:
        handlemsg(msg)
