#!/usr/bin/env python3
import argparse
from simulate_ota_noise import simulate_noise
from plot_ota import plot_noise

if __name__ == "__main__":
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    ).parse_args()
    plot_noise(simulate_noise())

