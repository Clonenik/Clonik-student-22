import random

class Particle:
    def __init__(self, bounds):
        self.position = [random.uniform(bounds[0], bounds[1]) for _ in range(2)]
        self.velocity = [random.uniform(-1, 1) for _ in range(2)]
        self.best_position = list(self.position)
        self.best_score = self.evaluate()

    def evaluate(self):
        return sum(x**2 for x in self.position)

    def update_velocity(self, global_best):
        w = 0.5
        c1 = c2 = 1.5
        for i in range(2):
            r1 = random.random()
            r2 = random.random()
            cognitive = c1 * r1 * (self.best_position[i] - self.position[i])
            social = c2 * r2 * (global_best[i] - self.position[i])
            self.velocity[i] = w * self.velocity[i] + cognitive + social

    def update_position(self, bounds):
        for i in range(2):
            self.position[i] += self.velocity[i]
            self.position[i] = max(bounds[0], min(self.position[i], bounds[1]))
        score = self.evaluate()
        if score < self.best_score:
            self.best_score = score
            self.best_position = list(self.position)

class PSO:
    def __init__(self, num_particles, bounds):
        self.particles = [Particle(bounds) for _ in range(num_particles)]
        self.global_best = min(self.particles, key=lambda p: p.best_score).best_position

    def optimize(self, iterations, bounds):
        for _ in range(iterations):
            for particle in self.particles:
                particle.update_velocity(self.global_best)
                particle.update_position(bounds)
            self.global_best = min(self.particles, key=lambda p: p.best_score).best_position
        return self.global_best

def main():
    bounds = (-10, 10)
    pso = PSO(30, bounds)
    best = pso.optimize(100, bounds)
    print(best)

if __name__ == "__main__":
    main()