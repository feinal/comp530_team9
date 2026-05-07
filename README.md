## Temporal Path Explorer

**GROUP 9** course project: a **Streamlit** temporal network application (data loading, path exploration, What-if analysis, bottlenecks, and snapshots).

### Team


| Code | Name         | Main responsibility                                                |
| ---- | ------------ | ------------------------------------------------------------------ |
| A    | Yiqing Liu   | Integration, Streamlit UI（`app, data_adj, visualizer_plotly)`      |
| B    | Ranjan Ankit | Data loading and cleaning (`data_provider`)                        |
| C    | Xiaohan Xu   | Earliest-arrival paths (`algorithm_C`)                             |
| D    | Bowen Li     | Sensitivity and What-if (`algorithm_D`)                            |
| E    | Zixuan Tang  | Bottlenecks and related analysis (`algorithm_E`)                   |
| F    | Ce Wang      | Matplotlib temporal snapshots (`visualizer_F`)                     |
| G    | Wenbin Zeng  | Path highlight and scenario-compare visualization (`visualizer_G`) |


### How to run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Stop the server with **Ctrl+C** in that terminal.

### Code layout (by teammate)

Each root module starts with three header lines: **Credit** (B/C/D/E/F + A) / **Integrated from** (`teammate_deliverables/` path → root module) / **Role**.

- `teammate_deliverables/`: Original teammate deliverables (notebooks / `.py`);mapping to modules is in each file’s **Integrated from** line.
- `app.py`: Streamlit **tabs** (Data / Explore / Analyze / Advanced).
- `data_provider.py`: `load_temporal_upload` / `clean_temporal_data`, `load_example_canonical_cleaned` (built-in sample graph, e.g. `demo_data.csv`).
- `data_adj.py`: DataFrame → `adj`.
- `algorithm_C.py`: `calculate_earlist_arrival`, `extract_path_sequence`, `earliest_path`, etc.
- `algorithm_D.py`: `nodes_set`, `Arrive_time_and_Latency`, `sensitive`, `modify`, etc.
- `algorithm_E.py`: Bottlenecks and `TemporalGraphOptimized`, etc. ; graph build uses `algorithm_D` / `data_adj`.
- `visualizer_plotly.py`: Main Plotly network view and layout.
- `visualizer_F.py`: `load_json_data`, `TemporalVisualizer`.
- `visualizer_G.py`: `build_graph`, `highlight_active_elements`, `compare_scenarios_visual`.

### Time model (as in the current app)

The main chart and tab controls use **cumulative Unix cutoff (edges with time ≤ t)** or F-style snapshot modes where applicable; see on-screen copy and `app.py` for details.