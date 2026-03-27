# 🤖 ROS Mock Drive

ROS lidar 모의 데이터 생성 및 turtlesim 주행 제어 프로젝트

## 📌 프로젝트 개요
랜덤 Lidar 센서 데이터를 생성하여 ROS 토픽으로 발행하고,
수신된 데이터를 기반으로 주행 액션을 결정하여 거북이를 제어합니다.
MySQL에 데이터를 저장하고 DataFrame으로 파싱합니다.

## 🛠️ 개발 환경
- OS: Ubuntu 20.04 (WSL2)
- ROS: Noetic
- Python: 3.8
- MySQL: 8.0

## 📁 파일 구조
```
ros-mock-drive/
├── part1_lidar_subscriber.py  # lidar 토픽 수신 & 주행 액션 결정
├── part3_turtle_publisher.py  # 거북이 주행 명령 publish
├── part4_mysql_insert.py      # MySQL lidar 데이터 저장
└── part5_parse_lidar.py       # MySQL 데이터 DataFrame 파싱
```

## 🚀 실행 방법

### 1. rosbridge 실행
```bash
roslaunch rosbridge_server rosbridge_websocket.launch
```

### 2. lidar publisher 실행
```bash
rosrun lidar_simulator lidar_publisher.py
```

### 3. MySQL insert 실행
```bash
python3 part4_mysql_insert.py
```

### 4. DataFrame 파싱
```bash
python3 part5_parse_lidar.py
```

## 🗄️ DB 스키마
```sql
CREATE TABLE lidardata (
    id      INT AUTO_INCREMENT PRIMARY KEY,
    ranges  JSON        NOT NULL,
    `when`  DATETIME    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    action  VARCHAR(20) NOT NULL
);
```

## 🚗 주행 액션 결정 로직
| 상황 | 액션 |
|------|------|
| 전방 장애물 없음 | 직진 |
| 전방 막힘 + 좌측 여유 | 좌회전 |
| 전방 막힘 + 우측 여유 | 우회전 |
| 전방/좌/우 모두 막힘 | 후진 |
