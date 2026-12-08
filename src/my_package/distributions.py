import numpy as np

from .sources import Source


class Normal(Source):
    def __init__(self, mean: float, std: float):
        if std < 0:
            raise ValueError(f"Standard deviation must be positive, provided: {std}")
        self.mean = mean
        self.std = std

    def sample(self, rng: np.random.Generator) -> float:
        return rng.normal(self.mean, self.std)


class Poisson(Source):
    def __init__(self, lam: float):
        if lam < 0:
            raise ValueError(f"Lambda mean must be positive, provided: {lam}")
        self.lam = lam

    def sample(self, rng: np.random.Generator) -> int:
        return rng.poisson(self.lam)


class Uniform(Source):
    def __init__(self, low: float, high: float):
        if not high > low:
            raise ValueError(
                f"Upper bound must be larger than lower bound, provided (low, high): ({low}, {high})"
            )

        self.low = low
        self.high = high

    def sample(self, rng: np.random.Generator) -> float:
        return rng.uniform(self.low, self.high)
