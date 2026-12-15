"""Travel Application for the PRC — FastAPI backend.

Cross-platform: runs on Windows, macOS and Linux (Fedora / Ubuntu).
"""

import time
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

import uvicorn

from database import init_db, get_all_cities, save_route, get_saved_routes
from tsp_algorithms.distance import build_distance_matrix
from tsp_algorithms.ga import solve_ga
from tsp_algorithms.aco import solve_aco
from tsp_algorithms.two_opt import solve_two_opt

app = FastAPI(title="Travel Application for the PRC")


class OptimizeRequest(BaseModel):
    city_ids: List[int]
    algorithm: str = "ga"
    pop_size: int = 100
    generations: int = 300
    iterations: int = 200


class SaveRouteRequest(BaseModel):
    name: str
    route_ids: List[int]
    algorithm: str
    total_distance: float
    execution_time: float


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/api/cities")
def api_cities():
    return get_all_cities()


@app.get("/api/algorithms")
def api_algorithms():
    return [
        {"id": "ga", "name": "Genetic Algorithm (GA)"},
        {"id": "aco", "name": "Ant Colony Optimization (ACO)"},
        {"id": "two_opt", "name": "2-opt Local Search"},
    ]


def _city_map():
    return {c["id"]: c for c in get_all_cities()}


@app.post("/api/optimize")
def api_optimize(req: OptimizeRequest):
    if len(req.city_ids) < 2:
        raise HTTPException(status_code=400, detail="At least 2 cities are required.")

    cmap = _city_map()
    missing = [i for i in req.city_ids if i not in cmap]
    if missing:
        raise HTTPException(status_code=400, detail=f"Unknown city ids: {missing}")

    points = [(cmap[i]["lat"], cmap[i]["lng"]) for i in req.city_ids]
    dist = build_distance_matrix(points)

    t0 = time.time()

    if req.algorithm == "ga":
        order, total = solve_ga(dist, req.pop_size, req.generations)
    elif req.algorithm == "aco":
        order, total = solve_aco(dist, iterations=req.iterations)
    elif req.algorithm == "two_opt":
        order, total = solve_two_opt(dist)
    else:
        raise HTTPException(status_code=400, detail="Unknown algorithm.")

    elapsed = time.time() - t0

    route_ids = [req.city_ids[i] for i in order]
    route = [cmap[i] for i in route_ids]

    return {
        "algorithm": req.algorithm,
        "route": route,
        "route_ids": route_ids,
        "total_distance": round(float(total), 2),
        "execution_time": round(elapsed, 4),
        "num_cities": len(req.city_ids),
    }


@app.post("/api/save_route")
def api_save_route(req: SaveRouteRequest):
    save_route(
        req.name,
        ",".join(str(i) for i in req.route_ids),
        req.algorithm,
        req.total_distance,
        req.execution_time,
    )
    return {"status": "ok"}


@app.get("/api/saved_routes")
def api_saved_routes():
    return get_saved_routes()


@app.post("/api/export/gpx")
def api_export_gpx(req: OptimizeRequest):
    cmap = _city_map()
    points = [(cmap[i]["lat"], cmap[i]["lng"]) for i in req.city_ids]

    # 使用 2-opt 快速生成一条路线
    dist = build_distance_matrix(points)
    order, _ = solve_two_opt(dist)
    route = [cmap[req.city_ids[i]] for i in order]

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<gpx version="1.1" creator="travel-tsp">',
        "  <rte>",
    ]
    for c in route:
        lines.append(f'    <rtept lat="{c["lat"]}" lon="{c["lng"]}">')
        lines.append(f'      <name>{c["name_en"]}</name>')
        lines.append("    </rtept>")
    lines.append("  </rte>")
    lines.append("</gpx>")
    content = "\n".join(lines)

    return Response(
        content=content,
        media_type="application/gpx+xml",
        headers={"Content-Disposition": 'attachment; filename="route.gpx"'},
    )


@app.post("/api/export/geojson")
def api_export_geojson(req: OptimizeRequest):
    cmap = _city_map()
    points = [(cmap[i]["lat"], cmap[i]["lng"]) for i in req.city_ids]
    dist = build_distance_matrix(points)
    order, _ = solve_two_opt(dist)

    coords = [[cmap[req.city_ids[i]]["lng"], cmap[req.city_ids[i]]["lat"]] for i in order]

    geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": "optimal route"},
                "geometry": {"type": "LineString", "coordinates": coords},
            }
        ],
    }
    return JSONResponse(
        content=geojson,
        headers={"Content-Disposition": 'attachment; filename="route.geojson"'},
    )


@app.get("/")
def index():
    return FileResponse("static/index.html")


app.mount("/static", StaticFiles(directory="static"), name="static")


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1" , port=8000)