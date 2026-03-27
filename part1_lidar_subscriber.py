import roslibpy
import json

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

def on_scan_received(message):
    ranges = message['ranges']
    action = decide_action(ranges)
    print(f"[수신] ranges 길이: {len(ranges)} | 결정 액션: {action}")

client = roslibpy.Ros(host='localhost', port=9090)
client.run()

listener = roslibpy.Topic(client, '/scan', 'sensor_msgs/LaserScan')
listener.subscribe(on_scan_received)

try:
    while client.is_connected:
        pass
except KeyboardInterrupt:
    listener.unsubscribe()
    client.terminate()
