import roslibpy
import mysql.connector
import json
from datetime import datetime

def decide_action(ranges):
    THRESHOLD = 1.0
    front = ranges[0:30] + ranges[330:360]
    left  = ranges[60:120]
    right = ranges[240:300]
    front_clear = all(r > THRESHOLD for r in front)
    left_clear  = all(r > THRESHOLD for r in left)
    right_clear = all(r > THRESHOLD for r in right)
    if front_clear:
        return "직진"
    elif left_clear:
        return "좌회전"
    elif right_clear:
        return "우회전"
    else:
        return "후진"

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",        
    database="ros_drive",
    auth_plugin="mysql_native_password"
)
cursor = db.cursor()

client = roslibpy.Ros(host='localhost', port=9090)
client.run()

def on_scan_received(message):
    ranges = message['ranges']
    action = decide_action(ranges)
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    sql = "INSERT INTO lidardata (ranges, `when`, action) VALUES (%s, %s, %s)"
    cursor.execute(sql, (json.dumps(ranges), now, action))
    db.commit()
    print(f"[DB 저장] action={action}, when={now}")

listener = roslibpy.Topic(client, '/scan', 'sensor_msgs/LaserScan')
listener.subscribe(on_scan_received)

try:
    while client.is_connected:
        pass
except KeyboardInterrupt:
    listener.unsubscribe()
    client.terminate()
    cursor.close()
    db.close()
