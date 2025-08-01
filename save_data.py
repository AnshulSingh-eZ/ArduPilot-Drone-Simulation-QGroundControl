import json

points = [[28.73740000, 77.09096000, 50],[28.73740000, 77.09106000, 50],[28.73730000, 77.09106000, 50],[28.73730000, 77.09096000, 50]]

path = r'C:\Users\anshu\OneDrive\Documents\QGroundControl\Missions\testflight4.plan'
jumpid = 1
landing_location = [28.73739221, 77.09096489, 216]
init_points = [28.73739221, 77.09096489, 0]
def getwp(lat, lon, alt, jumpid, command=16):
    mission = {
                "AMSLAltAboveTerrain": None,
                "Altitude": 25,
                "AltitudeMode": 1,
                "autoContinue": True,
                "command": command,
                "doJumpId": jumpid,
                "frame": 3,
                "params": [
                    0,
                    0,
                    0,
                    None,
                    lat,
                    lon,
                    alt
                ],
                "type": "SimpleItem"
            }
    return mission

items = [getwp(init_points[0], init_points[1], init_points[2], jumpid, 22)]
jumpid += 1

for i in points:
    items.append(getwp(i[0],i[1],i[2],jumpid))
    jumpid += 1
    
items.append({
                "autoContinue": True,
                "command": 20,
                "doJumpId": 6,
                "frame": 2,
                "params": [
                    0,
                    0,
                    0,
                    0,
                    0,
                    0,
                    0
                ],
                "type": "SimpleItem"
            }
)

waypoints = {
    "fileType": "Plan",
    "geoFence": {
        "circles": [
        ],
        "polygons": [
        ],
        "version": 2
    },
    "groundStation": "QGroundControl",
    "mission": {
        "cruiseSpeed": 15,
        "firmwareType": 3,
        "globalPlanAltitudeMode": 0,
        "hoverSpeed": 277.77777777777777,
        "items": items,
        "plannedHomePosition": landing_location,
        "vehicleType": 2,
        "version": 2
    },
    "rallyPoints": {
        "points": [
        ],
        "version": 2
    },
    "version": 1
}

f = open(path, "w")
# data = json.load(f)
json.dump(waypoints, f)

