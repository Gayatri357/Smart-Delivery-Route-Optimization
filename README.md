# Smart Delivery Route Optimization

## Project Overview
This project focuses on optimizing delivery routes using graph algorithms and shortest-path techniques.

## Objectives
- Find the shortest route between delivery locations.
- Implement Dijkstra's shortest-path algorithm.
- Compare algorithm performance.
- Generate delivery schedules.
- Visualize the delivery network and benchmark results.

## Technologies Used
- Python
- NetworkX
- Pandas
- Matplotlib
- Git and GitHub

## Project Structure
- `src/` – Python source code
- `data/` – Project datasets
- `outputs/` – Generated graphs
- `results/` – Benchmark results
- `tests/` – Unit tests
- `docs/` – Project documentation

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python src/main.py
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

## Benchmark Results
The project compares shortest-path algorithm performance using benchmark graphs.

The benchmark comparison graph is saved in `outputs/benchmark_comparison.png`.

## Conclusion
This project demonstrates how graph algorithms can be used to identify efficient delivery routes and analyze algorithm performance.