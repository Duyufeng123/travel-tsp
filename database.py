"""SQLite database helpers (standard library only)."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "travel.db"

# 预置城市数据（经纬度）
TEST_CITIES = [
    ("Beijing", "北京", 39.9042, 116.4074, "historical"),
    ("Shanghai", "上海", 31.2304, 121.4737, "modern"),
    ("Guangzhou", "广州", 23.1291, 113.2644, "commercial"),
    ("Shenzhen", "深圳", 22.5431, 114.0579, "modern"),
    ("Chengdu", "成都", 30.5728, 104.0668, "historical"),
    ("Chongqing", "重庆", 29.4316, 106.9123, "modern"),
    ("Xi'an", "西安", 34.3416, 108.9398, "historical"),
    ("Wuhan", "武汉", 30.5928, 114.3055, "modern"),
    ("Nanjing", "南京", 32.0603, 118.7969, "historical"),
    ("Hangzhou", "杭州", 30.2741, 120.1551, "historical"),
    ("Changsha", "长沙", 28.2282, 112.9388, "modern"),
    ("Zhengzhou", "郑州", 34.7466, 113.6254, "modern"),
    ("Tianjin", "天津", 39.3434, 117.3616, "modern"),
    ("Qingdao", "青岛", 36.0671, 120.3826, "coastal"),
    ("Dalian", "大连", 38.9140, 121.6147, "coastal"),
    ("Xiamen", "厦门", 24.4798, 118.0894, "coastal"),
    ("Sanya", "三亚", 18.2528, 109.5119, "coastal"),
    ("Kunming", "昆明", 25.0389, 102.7183, "nature"),
    ("Lijiang", "丽江", 26.8721, 100.2299, "nature"),
    ("Lhasa", "拉萨", 29.6520, 91.1721, "nature"),
    ("Urumqi", "乌鲁木齐", 43.8256, 87.6168, "nature"),
    ("Lanzhou", "兰州", 36.0611, 103.8343, "nature"),
    ("Xining", "西宁", 36.6171, 101.7782, "nature"),
    ("Yinchuan", "银川", 38.4872, 106.2309, "nature"),
    ("Hohhot", "呼和浩特", 40.8424, 111.7490, "nature"),
    ("Harbin", "哈尔滨", 45.8038, 126.5349, "northern"),
    ("Changchun", "长春", 43.8171, 125.3235, "northern"),
    ("Shenyang", "沈阳", 41.8057, 123.4315, "northern"),
    ("Guiyang", "贵阳", 26.6470, 106.6302, "nature"),
    ("Nanning", "南宁", 22.8170, 108.3665, "southern"),
]


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS cities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name_en TEXT NOT NULL,
            name_zh TEXT NOT NULL,
            lat REAL NOT NULL,
            lng REAL NOT NULL,
            category TEXT
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS saved_routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            route_ids TEXT,
            algorithm TEXT,
            total_distance REAL,
            execution_time REAL,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    cur.execute("SELECT COUNT(*) FROM cities")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO cities (name_en, name_zh, lat, lng, category) VALUES (?,?,?,?,?)",
            TEST_CITIES,
        )

    conn.commit()
    conn.close()


def get_all_cities():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM cities ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def save_route(name, route_ids, algorithm, total_distance, execution_time):
    conn = get_conn()
    conn.execute(
        "INSERT INTO saved_routes (name, route_ids, algorithm, total_distance, execution_time) VALUES (?,?,?,?,?)",
        (name, route_ids, algorithm, total_distance, execution_time),
    )
    conn.commit()
    conn.close()


def get_saved_routes():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM saved_routes ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]