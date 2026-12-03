# Installation and User Guide

> Travel Application for the People's Republic of China
>
> Supported system: Windows 10 / 11 (64-bit)

This document describes two ways to run the application. **Method 1 runs the prebuilt executable and requires no environment setup — this is the recommended route.** Method 2 deploys from source code, for cases where the implementation itself needs to be read or modified.

---

## 1. System Requirements

| Item | Requirement |
| --- | --- |
| Operating system | Windows 10 / 11, 64-bit |
| Disk space | Approx. 120 MB (59 MB after extraction, plus working space) |
| Memory | 2 GB or more |
| Browser | Any modern browser such as Chrome or Edge (internet access needed for map tiles) |
| Network | Access to `unpkg.com` and `openstreetmap.org` for the Leaflet base map |

> The base map is loaded from the OpenStreetMap online service. **When offline the page still opens and all algorithms still run, but the map area stays blank.**

---

## 2. Method 1: Run the Prebuilt Executable (Recommended)

### 2.1 Obtain the program

On the repository page, click the green **Code** button → **Download ZIP**, then extract the archive. The runnable program is the `main\` folder inside the extracted directory.

### 2.2 Locate the program folder

Enter the `main` folder, for example `C:\travel-tsp-main\main`. It should contain:

```
main\
├── main.exe          Main executable
├── travel.db         SQLite database (5 initial cities)
└── _internal\        Runtime dependencies (approx. 100 files)
```

> **Important:** `main.exe`, the `_internal` folder and `travel.db` **must stay in the same directory**. Copying `main.exe` out on its own will prevent the application from starting.

### 2.3 Start the server

Double-click `main.exe`. A console window appears; the following output indicates a successful start:

```
INFO:     Started server process [xxxx]
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

The first start takes about 3–8 seconds. Wait for these lines before opening the browser.

> If Windows shows a firewall prompt, either allow access or dismiss it — the service only listens on `127.0.0.1` and is not exposed to the network.

### 2.4 Open the application

In a browser, navigate to:

```
http://127.0.0.1:8000
```

### 2.5 Stop the server

Press `Ctrl + C` in the console window, or simply close it. The browser will then report that the connection is refused, which is expected.

---

## 3. Method 2: Deploy from Source

> This repository is delivered as a **prebuilt executable**. To deploy from source, reconstruct the `travel_tsp` project directory according to [`中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt`](<./中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt>), then follow this section.

### 3.1 Install Python

Install Python 3.10 or later, ticking **Add Python to PATH** during setup. Verify in a terminal:

```powershell
python --version
```

### 3.2 Create a virtual environment

```powershell
cd C:\travel_tsp
python -m venv venv
venv\Scripts\activate
```

The prompt is prefixed with `(venv)` once activation succeeds.

### 3.3 Install dependencies

```powershell
pip install fastapi uvicorn numpy
```

### 3.4 Project layout

```
travel_tsp\
├── main.py              FastAPI application entry point
├── database.py          SQLite access layer
├── tsp_algorithms\      Three route optimisation algorithms
│   ├── distance.py      Haversine great-circle distance
│   ├── ga.py            Genetic algorithm
│   ├── aco.py           Ant colony optimisation
│   └── two_opt.py       2-opt local search
├── static\
│   └── index.html       Front end (Leaflet map)
└── travel.db            SQLite database (created on first run)
```

### 3.5 Start the server

```powershell
python main.py
```

Once `Uvicorn running on http://127.0.0.1:8000` appears, open `http://127.0.0.1:8000` in a browser. Press `Ctrl + C` to stop.

---

## 4. Post-Deployment Verification Checklist

Run the following five checks in order. All five passing means the deployment is correct.

| # | Action | Expected result |
| --- | --- | --- |
| 1 | Open `http://127.0.0.1:8000` | The page renders; the left panel lists the five cities Beijing, Shanghai, Xi'an, Chengdu and Hangzhou; the map of China appears on the right |
| 2 | Select at least two cities and click **开始计算 / Start Calculation** | Three closed routes appear on the map, drawn in red, blue and green |
| 3 | Inspect the results panel | Each algorithm reports its visiting order, total distance (km) and runtime (ms) |
| 4 | Enter a route name and click **保存路线 / Save Route** | A success message appears and the saved-route list gains the new entry |
| 5 | Click any **导出 GPX / Export GPX** or **导出 GeoJSON / Export GeoJSON** button | The browser downloads `route.gpx` or `route.geojson` |

> Reference value: when **all five cities** are selected, every algorithm should report a total distance of approximately **4299.91 km** (differences under 1 km). Use this figure to confirm the results are correct.

---

## 5. Troubleshooting

**Q1: The console window flashes and closes immediately after double-clicking `main.exe`**

Most likely only `main.exe` was copied, without the `_internal` folder or `travel.db`. Extract the repository archive again completely, keeping `main.exe`, `_internal` and `travel.db` in the same directory.

**Q2: Port already in use (`[Errno 10048]`)**

Port 8000 is occupied by another process. Identify and terminate it:

```powershell
netstat -ano | findstr :8000
taskkill /F /PID <PID from the previous command>
```

> The port is fixed at 8000 in the prebuilt build and cannot be changed by a parameter. In the source deployment route, edit `port=8000` on the last line of `main.py`.

**Q3: The page opens but the map area is blank**

Map tiles come from the OpenStreetMap online service, so the current network cannot reach `tile.openstreetmap.org`. Algorithm execution and result display are unaffected; only the base map is missing.

**Q4: The city list is empty**

`travel.db` is missing or corrupted. Delete the file and restart the application; the database is rebuilt automatically with the five initial cities.

**Q5: Adding more cities**

Open `travel.db` with any SQLite tool (for example DB Browser for SQLite) and insert rows into the `city` table with the fields `name`, `lat`, `lon`, `desc` and `category`. Refresh the page to see the new cities.

---

## 6. Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python · FastAPI · Uvicorn |
| Database | SQLite (`sqlite3` standard library) |
| Algorithms | Genetic algorithm, ant colony optimisation, 2-opt local search, Haversine distance |
| Front end | Vanilla HTML/JS · Leaflet 1.9.4 · OpenStreetMap tiles |
| Packaging | PyInstaller (standalone Windows executable) |

---

## 7. Document Index

| Document | Description |
| --- | --- |
| [`thesis.pdf`](./thesis.pdf) | Diploma thesis, 52 pages — renders in the browser, **use this one for reading** |
| [`main.doc`](./main.doc) | Thesis source document (authoritative for typesetting; download and open in Word) |
| [`user.docx`](./user.docx) | Step-by-step user manual |
| [`Appendix C Installation and Configuration Guide.docx`](<./Appendix C Installation and Configuration Guide.docx>) | Appendix C — detailed installation and configuration guide |
| [`中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt`](<./中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt>) | Module-level source listing and project structure |
| This document | Quick installation and run guide |
