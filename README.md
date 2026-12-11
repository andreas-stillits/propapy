# propapy - a python utility for monte carlo propagation of random variables

## Why this exists
This package facilitates handy propagation of uncertain variables through monte carlo simulation. Rather than repeatedly writing the core sampling algorithm between projects, a user can just define input distributions and a function to propagate them through. Using a class-oriented implementation, the user can easily invent new distributions that are compatible without altering source code.

## Installation
Clone this repository. Navigate to the folder on your machine, activate a designated environment and install into it using:
```bash
pip install -e .
```
The package is now available whenever this environment is active.

## Main API
The core abstration is the `Source` class exposing a sampling method with the signature `Source.sample(rng: np.random.Generator) -> Any`. All inputs must be specified as a `Source` such that the propagation function `propagate` knows how to draw random samples. The base class comes in three flavors:
- `Constant` for variables that are not random, i.e. always returns the same value
- `Empirical` for variables that follow a finite set of observations, e.g. a list of repeated measurements
- `Model` for variables whose distribution can be sampled as the output of any callable function with signature `model(rng: np.random.Generator) -> Any`

Since they appear extremely often in research the package also supply the following special cases of `Model`:
- `Normal` taking in a mean and std deviation (wraps `rng.normal`)
- `Poisson` taking in a mean (wraps `rng.poisson`)
- `Uniform` taking in low and high interval boundaries (wraps `rng.uniform`)

Any other standard NumPy distribution can be passed by wrapping it in model, e.g. for an exponentially distributed variable $X \sim \text{Exp}(\tau=10)$:
```python
X = Model(lambda rng: rng.exponential(10))
```

Users can create custom classes by inheriting from `Source` and implementing a suitable `sample` method.

## Minimal Example

Suppose we want to estimate the density $\rho$ of an object from its mass $m$ and volume $V$. We weigh the object and model the measurement using a normal distribution 
with mean $150$ g and uncertainty $2$ g. We also have repeated independent measurements of the volume $V = [19, 21, 20, 18, 22, 20]$ [cm³]. We can then propagate the uncertainty to a distribution of densities by:
```python
import matplotlib.pyplot as plt
import numpy as np

from propapy import Empirical, Normal, propagate


def density(mass: float, volume: float) -> float:
    """Compute the density as the ratio of mass and volume"""
    return mass / volume

# declare input distributions in the same order as density() takes them as arguments
inputs = [
    Normal(150, 2),                      # the statistical model for `m`
    Empirical([19, 21, 20, 18, 22, 20]), # the statistical model for `V`
]

rng = np.random.default_rng(42) # initialize a random number generator
densities = propagate(rng, density, inputs, n_samples=1_000) # propagate uncertainty through the function

# plot output distribution of densities
plt.hist(densities, bins=10, edgecolor="k", color="darkblue")
plt.xlabel("density [g/cm³]")
plt.ylabel("frequency []")
plt.show()

```
