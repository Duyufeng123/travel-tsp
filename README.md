# Travel Application for the People's Republic of China

**Diploma project · Brest State Technical University · Department of Intelligent Information Technologies · 2026**

A web application that plans optimal multi-city travel routes across China. Given a selection of cities, it solves the Travelling Salesman Problem with three independent heuristics — **Genetic Algorithm**, **Ant Colony Optimization** and **2-opt local search** — then plots all three routes on an interactive map and reports total distance and runtime for comparison.

---

## Quick Start

No Python installation required. The application ships as a self-contained Windows executable.

| Step | Action |
| --- | --- |
| 1 | Click **Code → Download ZIP** at the top of this page, then extract to any folder |
| 2 | Double-click `main\main.exe` |
| 3 | Open **http://127.0.0.1:8000** in a browser |
| 4 | Select at least two cities, click **开始计算 / Start Calculation** |
| 5 | Stop the server with `Ctrl + C` in the console window |

> Keep `main.exe`, the `_internal` folder and `travel.db` **in the same directory** — the program will not start if `main.exe` is copied out on its own.
>
> Requires Windows 10/11 (64-bit) and an internet connection for the OpenStreetMap base layer. The algorithms run offline; only the map tiles are fetched remotely.

For a full walkthrough, troubleshooting and a source-deployment route, see [`docs/INSTALL.md`](./docs/INSTALL.md).

---

## Features

- **City selection** — searchable list of cities stored in SQLite, with category labels
- **Three solvers side by side** — GA, ACO and 2-opt run on the same instance, so results are directly comparable
- **Quantitative comparison** — visiting order, total great-circle distance (km) and execution time (ms) for each algorithm
- **Interactive map** — Leaflet rendering of all three routes in distinct colours, with city popups
- **Geo data export** — route output as GPX or GeoJSON for use in offline navigation devices
- **Route history** — save a solved route under a custom name and reload it later

Default dataset: Beijing, Shanghai, Xi'an, Chengdu, Hangzhou. As a correctness check, solving all five cities yields a route of approximately **4299.91 km** for every algorithm.

---

## Technology Stack

| Layer | Technology |
| --- | --- |
| Backend | Python 3 · FastAPI · Uvicorn |
| Database | SQLite (`sqlite3` standard library) |
| Algorithms | Genetic Algorithm, Ant Colony Optimization, 2-opt, Haversine distance (NumPy) |
| Frontend | HTML / JavaScript · Leaflet 1.9.4 · OpenStreetMap tiles |
| Packaging | PyInstaller (standalone Windows build) |

---

## Repository Contents

| Path | Description |
| --- | --- |
| [`main/`](./main) | Prebuilt Windows executable (`main.exe`, `_internal`, `travel.db`) — run directly, no dependencies |
| [`docs/thesis.pdf`](./docs/thesis.pdf) | **Diploma thesis, 52 pages — readable directly in the browser** |
| [`docs/main.doc`](./docs/main.doc) | Thesis source document (Word format, authoritative for typesetting) |
| [`docs/user.docx`](./docs/user.docx) | User manual — step-by-step operating guide for end users |
| [`docs/Appendix C Installation and Configuration Guide.docx`](<./docs/Appendix C Installation and Configuration Guide.docx>) | Appendix C — detailed installation and configuration guide |
| [`docs/INSTALL.md`](./docs/INSTALL.md) | Quick installation and run guide, including the verification checklist |
| [`docs/中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt`](<./docs/中国旅游 TSP 路线规划 Web 应用完整实现技术栈：Python.txt>) | Module-level source listing and project structure |

---

## Notes

- The application binds to `127.0.0.1:8000` and is **not exposed to the local network**.
- The port is fixed in the packaged build; only the source deployment route allows changing it.
- Deleting `travel.db` causes the database to be rebuilt with the five initial cities on next start.

---

<details>
<summary><b>中文说明</b></summary>

本项目为中国旅游多城市路线规划 Web 应用：用户勾选城市后，系统用遗传算法、蚁群算法、2-opt 局部搜索三种启发式方法分别求解旅行商问题（TSP），在地图上以三种颜色绘制路线，并给出总里程与运行耗时的对比，支持导出 GPX / GeoJSON 及保存历史路线。

**运行方式**：在仓库页面点 **Code → Download ZIP** 下载整个项目并解压，双击 `main\main.exe`，浏览器打开 `http://127.0.0.1:8000`。无需安装 Python，仅支持 Windows 10/11 64 位。注意 `main.exe`、`_internal` 目录与 `travel.db` 必须放在同一层目录下。

**文档**：论文正文以 `docs/thesis.pdf` 为准（可在网页直接阅读），`docs/main.doc` 为排版原件；其余文档见上表。详细安装步骤与故障排查见 [`docs/INSTALL.md`](./docs/INSTALL.md)。

</details>
