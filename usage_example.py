from pathlib import Path

import networkx as nx
import osmnx as ox
import pandas as pd

HERE = Path(__file__).resolve().parent

G = ox.load_graphml(HERE / "rio_drive_graph.graphml")
pairs = pd.read_csv(HERE / "demo_pairs.csv")

# Pair 5: Gloria Marina to Urca, displayed as the coastal route on the preview map.
pair = pairs.loc[pairs["pair_id"] == 5].iloc[0]
source = int(pair["source_node"])
target = int(pair["target_node"])

route = nx.shortest_path(G, source, target, weight="travel_time")
route_gdf = ox.routing.route_to_gdf(G, route, weight="travel_time")

print("Pair:", pair["name"])
print("Nodes:", len(route))
print("Distance (m):", round(float(route_gdf["length"].sum()), 1))
print("Travel time (s):", round(float(route_gdf["travel_time"].sum()), 1))
print("First 10 nodes:", route[:10])
