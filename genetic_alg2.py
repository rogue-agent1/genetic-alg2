#!/usr/bin/env python3
"""genetic_alg2 - Genetic algorithm framework."""
import sys, random
def evolve(fitness_fn, gene_length, pop_size=100, generations=200, mutation_rate=0.01):
    pop = [[random.randint(0,1) for _ in range(gene_length)] for _ in range(pop_size)]
    for gen in range(generations):
        scored = [(fitness_fn(ind), ind) for ind in pop]
        scored.sort(key=lambda x: -x[0])
        if gen % 50 == 0 or gen == generations-1:
            print(f"Gen {gen:4d}: best={scored[0][0]:.4f} avg={sum(s for s,_ in scored)/pop_size:.4f}")
        parents = [ind for _,ind in scored[:pop_size//2]]
        pop = []
        while len(pop) < pop_size:
            p1, p2 = random.sample(parents, 2)
            cx = random.randint(0, gene_length-1)
            child = p1[:cx] + p2[cx:]
            for i in range(gene_length):
                if random.random() < mutation_rate: child[i] = 1-child[i]
            pop.append(child)
    return max(pop, key=fitness_fn)
if __name__=="__main__":
    target = "Hello World"
    gene_len = len(target) * 8
    def fitness(ind):
        chars = [chr(int("".join(map(str, ind[i*8:(i+1)*8])), 2) % 128) for i in range(len(target))]
        return sum(1 for a,b in zip(chars, target) if a==b)
    best = evolve(fitness, gene_len, pop_size=200, generations=500, mutation_rate=0.02)
    result = "".join(chr(int("".join(map(str, best[i*8:(i+1)*8])), 2) % 128) for i in range(len(target)))
    print(f"Target: {target}"); print(f"Result: {result}")
