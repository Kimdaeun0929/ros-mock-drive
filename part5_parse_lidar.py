import mysql.connector
import pandas as pd
import json

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="ros_drive",
    auth_plugin="mysql_native_password"
)

df_raw = pd.read_sql("SELECT id, ranges, action FROM lidardata", con=db)
db.close()

ranges_expanded = df_raw['ranges'].apply(json.loads).apply(pd.Series)
ranges_expanded.columns = [f"range_{i}" for i in range(360)]

df_final = pd.concat([ranges_expanded, df_raw['action']], axis=1)

print(f"최종 shape: {df_final.shape}")  
print(df_final.head())
