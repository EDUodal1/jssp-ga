import matplotlib.pyplot as plt
from jssp import JSSP
from genetic_algorithm import GeneticAlgorithm
import os

def run_experiment(file_path, pop_size, p_cross, p_mut, generations):
    problem = JSSP(file_path)
    ga = GeneticAlgorithm(problem, pop_size=pop_size, p_cross=p_cross, p_mut=p_mut)
    best_chromo, history = ga.evolve(generations=generations)
    best_makespan = problem.calculate_makespan(best_chromo)
    return best_makespan, history

def main():
    datasets = [
        ("data/la01.txt", "la01"),
        ("data/la16.txt", "la16"),
        ("data/abz7.txt", "abz7")
    ]

    configs = [
        {"pop": 50,  "pc": 0.7, "pm": 0.1, "gen": 100},
        {"pop": 100, "pc": 0.8, "pm": 0.2, "gen": 150},
        {"pop": 150, "pc": 0.9, "pm": 0.3, "gen": 200},
        {"pop": 200, "pc": 0.8, "pm": 0.1, "gen": 250},
        {"pop": 100, "pc": 0.6, "pm": 0.4, "gen": 150},
        {"pop": 300, "pc": 0.85, "pm": 0.05, "gen": 300}
    ]

    all_results = {}

    for data_path, name in datasets:
        if not os.path.exists(data_path):
            print(f"\nWARNING: File not found {data_path}")
            continue

        print(f"\n--- Starting analysis: {name} ---")
        best_overall_makespan = float('inf')
        best_overall_history = []
        best_config = None
        
        results = []
        
        for i, cfg in enumerate(configs):
            makespan, history = run_experiment(
                data_path, cfg["pop"], cfg["pc"], cfg["pm"], cfg["gen"]
            )
            print(f"Config {i+1} (Pop:{cfg['pop']}, Gen:{cfg['gen']}, Cross:{cfg['pc']}, Mut:{cfg['pm']}): {makespan}")
            
            results.append({
                'config': cfg,
                'makespan': makespan,
                'history': history
            })
            
            if makespan < best_overall_makespan:
                best_overall_makespan = makespan
                best_overall_history = history
                best_config = cfg

        all_results[name] = {
            'best_makespan': best_overall_makespan,
            'best_config': best_config,
            'all_results': results
        }

        plt.figure(figsize=(10, 6))
        plt.plot(best_overall_history, linewidth=2)
        plt.title(f'{name} - Best Solution Evolution')
        plt.xlabel("Generation")
        plt.ylabel("Makespan")
        plt.grid(True, alpha=0.3)
        
        graph_name = f"plot_{name}.png"
        plt.savefig(graph_name, dpi=300)
        plt.close()
        print(f"--- Completed {name}. Best: {best_overall_makespan}. Graph saved as {graph_name} ---")

    print("\n" + "="*60)
    print("FINAL SUMMARY")
    print("="*60)
    for name, result in all_results.items():
        print(f"\n{name}:")
        print(f"  Best makespan: {result['best_makespan']}")
        print(f"  Best config: {result['best_config']}")

if __name__ == "__main__":
    main()