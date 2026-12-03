"""Ideal torsional element; SI units; no specimen parameters."""
import math

def evaluate(theta, theta0, stiffness):
    """Constitutive torque (N*m), stored energy (J); restoring torque = -torque."""
    if not all(math.isfinite(x) for x in (theta, theta0, stiffness)) or stiffness < 0:
        raise ValueError("finite inputs and nonnegative stiffness required")
    delta = theta - theta0
    torque, energy = stiffness * delta, 0.5 * stiffness * delta * delta
    if not all(math.isfinite(x) for x in (torque, energy)):
        raise ValueError("nonfinite result")
    return torque, energy
