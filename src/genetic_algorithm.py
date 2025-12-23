import random
import copy

class GeneticAlgorithm:
    def __init__(self, jssp_instance, pop_size=50, p_cross=0.8, p_mut=0.2):
        self.jssp = jssp_instance
        self.pop_size = pop_size
        self.p_cross = p_cross
        self.p_mut = p_mut
        self.population = self.initialize_population()

    def initialize_population(self):
        base = []
        for j in range(self.jssp.num_jobs):
            base.extend([j] * self.jssp.num_machines)
        
        pop = []
        for _ in range(self.pop_size):
            chromosome = copy.copy(base)
            random.shuffle(chromosome)
            pop.append(chromosome)
        return pop

    def selection_tournament(self, k=3):
        participants = random.sample(self.population, k)
        return min(participants, key=lambda chromo: self.jssp.calculate_makespan(chromo))

    def selection_roulette(self):
        fitness_scores = [1.0 / self.jssp.calculate_makespan(c) for c in self.population]
        total_fit = sum(fitness_scores)
        pick = random.uniform(0, total_fit)
        current = 0
        for i, f in enumerate(fitness_scores):
            current += f
            if current > pick:
                return self.population[i]
        return self.population[-1]

    def crossover_simple(self, p1, p2):
        point = random.randint(1, len(p1) - 1)
        child = p1[:point] + p2[point:]
        
        job_count = {}
        for j in range(self.jssp.num_jobs):
            job_count[j] = 0
        
        for gene in child:
            job_count[gene] += 1
        
        for i in range(len(child)):
            if job_count[child[i]] > self.jssp.num_machines:
                for j in range(self.jssp.num_jobs):
                    if job_count[j] < self.jssp.num_machines:
                        job_count[child[i]] -= 1
                        job_count[j] += 1
                        child[i] = j
                        break
        
        return child

    def mutate_swap(self, chromosome):
        idx1, idx2 = random.sample(range(len(chromosome)), 2)
        chromosome[idx1], chromosome[idx2] = chromosome[idx2], chromosome[idx1]

    def mutate_inversion(self, chromosome):
        start, end = sorted(random.sample(range(len(chromosome)), 2))
        chromosome[start:end] = list(reversed(chromosome[start:end]))

    def evolve(self, generations=100, elitism=True):
        best_overall = min(self.population, key=lambda c: self.jssp.calculate_makespan(c))
        history = []

        for gen in range(generations):
            new_pop = []
            
            if elitism:
                new_pop.append(copy.deepcopy(best_overall))

            while len(new_pop) < self.pop_size:
                parent1 = self.selection_tournament()
                parent2 = self.selection_tournament()

                if random.random() < self.p_cross:
                    child = self.crossover_simple(parent1, parent2)
                else:
                    child = copy.deepcopy(parent1)

                if random.random() < self.p_mut:
                    self.mutate_swap(child)
                
                new_pop.append(child)

            self.population = new_pop
            current_best = min(self.population, key=lambda c: self.jssp.calculate_makespan(c))
            
            if self.jssp.calculate_makespan(current_best) < self.jssp.calculate_makespan(best_overall):
                best_overall = copy.deepcopy(current_best)
            
            history.append(self.jssp.calculate_makespan(best_overall))
            
        return best_overall, history