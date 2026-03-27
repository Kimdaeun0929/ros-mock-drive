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

def get_twist(action):
    twist = {
        'linear':  {'x': 0.0, 'y': 0.0, 'z': 0.0},
        'angular': {'x': 0.0, 'y': 0.0, 'z': 0.0}
    }
    if action == "직진":
        twist['linear']['x'] = 1.0
    elif action == "좌회전":
        twist['angular']['z'] = 1.0
    elif action == "우회전":
        twist['angular']['z'] = -1.0
    elif action == "후진":
        twist['linear']['x'] = -0.5
    return twist

client = roslibpy.Ros(host='localhost', port=9090)
client.run()

cmd_pub = roslibpy.Topic(client, '/turtle1/cmd_vel', 'geometry_msgs/Twist')

def on_scan_received(message):
    ranges = message['ranges']
    action = decide_action(ranges)
    twist = get_twist(action)
    cmd_pub.publish(roslibpy.Message(twist))
    print(f"[발행] 액션: {action} → cmd_vel 전송")

listener = roslibpy.Topic(client, '/scan', 'sensor_msgs/LaserScan')
listener.subscribe(on_scan_received)

try:
    while client.is_connected:
        pass
except KeyboardInterrupt:
    listener.unsubscribe()
    client.terminate()
