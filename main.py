"""Main entry point for the Autonomous SAR Robot Intelligent Agent System.

Usage:
    python main.py                  # Launch interactive Desktop GUI
    python main.py --cli            # Run headless CLI mission summary
    python main.py --experiments    # Run all benchmark experiments and save charts/results
"""

from __future__ import annotations

import argparse
from pathlib import Path

from src.environment import DisasterEnvironment
from src.genetic_algorithm import GAConfig
from src.mission_planner import SARMissionPlanner

DEFAULT_CONFIG = Path(__file__).resolve().parent / "config" / "environment.json"


def run_cli(config_path: Path, algorithm: str, use_brute_force: bool) -> None:
    env = DisasterEnvironment.from_json(config_path)
    planner = SARMissionPlanner(env)
    cfg = GAConfig(**env.ga_defaults)
    plan = planner.plan_mission(algorithm=algorithm, ga_config=cfg, use_brute_force=use_brute_force)

    print("=" * 64)
    print("SISTEM AGEN CERDAS TERPADU — ROBOT SAR OTONOM")
    print("=" * 64)
    print(f"Algoritma Pencarian : {plan.algorithm}")
    print(f"Metode Optimasi     : {plan.optimization.method}")
    print(f"Urutan Kunjungan    : Start -> {' -> '.join(plan.ordered_target_ids)}")
    print(f"Total Langkah       : {plan.total_steps} sel")
    print(f"Total Biaya Jalur   : {plan.total_path_cost:.1f}")
    print(f"Total Penalti J(pi) : {plan.optimization.best_penalty:.2f}")
    print(f"Fitness Terbaik     : {plan.optimization.best_fitness:.4f}")
    print(f"Simpul Diperiksa    : {plan.total_nodes_expanded}")
    print(f"Waktu Pencarian     : {plan.total_search_time_ms:.3f} ms")
    print(f"Waktu Optimasi      : {plan.optimization.execution_time_ms:.3f} ms")
    print("-" * 64)
    for tid in plan.ordered_target_ids:
        ev = plan.fuzzy_evaluations[tid]
        print(
            f"  {tid}: Sinyal={ev.life_signal:5.1f} | Bahaya={ev.structural_hazard:5.1f} "
            f"| Urgensi Fuzzy={ev.urgency_score:5.2f} ({ev.urgency_label})"
        )
    print("=" * 64)


def main() -> None:
    parser = argparse.ArgumentParser(description="Robot SAR Otonom — Tugas Besar Praktikum Kecerdasan Buatan")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="Path ke berkas konfigurasi JSON")
    parser.add_argument("--cli", action="store_true", help="Jalankan dalam mode terminal (tanpa GUI)")
    parser.add_argument("--algo", choices=["A*", "BFS", "DFS", "Greedy"], default="A*", help="Algoritma pencarian")
    parser.add_argument("--brute-force", action="store_true", help="Gunakan Brute Force untuk optimasi urutan")
    parser.add_argument("--experiments", action="store_true", help="Jalankan seluruh skrip eksperimen & simpan grafik")
    args = parser.parse_args()

    if args.experiments:
        from experiments.run_experiments import run_all_experiments

        run_all_experiments(args.config)
    elif args.cli:
        run_cli(args.config, args.algo, args.brute_force)
    else:
        from src.gui import launch_gui

        launch_gui(args.config)


if __name__ == "__main__":
    main()
