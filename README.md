# hohmann-transfer-estimator

Estimate the two impulse magnitudes and half-ellipse transfer time for a Hohmann transfer between circular, coplanar orbits around a point-mass body.

## Example

```python
from transfer import transfer

outbound = transfer(mu=3.986e14, r1=7.0e6, r2=14.0e6)
dv1, dv2, total_dv, time_s = outbound
print(f"Δv = {total_dv:.1f} m/s; coast = {time_s / 3600:.2f} h")
```

All quantities use SI units. Run `python -m unittest -v test_project.py` from the repository root.

The calculation assumes ideal instantaneous impulses, circular endpoint orbits, and a two-body environment. It excludes plane changes, finite burns, perturbations, operational margins, and propulsion performance. It is a first-order estimate, not a mission design or validated trajectory.

AI assistance contributed to parts of the implementation and documentation. Check the assumptions and independently validate any trajectory use. See [LICENSE](LICENSE).
