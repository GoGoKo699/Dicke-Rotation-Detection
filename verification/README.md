# Reproducing the finite checks

Python 3.10 or later, standard library. Run from the project root.

```sh
python3 verification/check.py
```

Each row gives k and the exact finite Fisher sum scaled by k³ᐟ²/n² and rounded. This check uses the missing-spin distribution directly. Finite-angle detectability uses the separate affinity proof.

Expected output, allowing rounding in the last digits where applicable

```text
8 0.378493
16 0.413284
32 0.431975
64 0.441665
```

[Read the argument](../science/finite-angles.md) · [Overview](../README.md)
