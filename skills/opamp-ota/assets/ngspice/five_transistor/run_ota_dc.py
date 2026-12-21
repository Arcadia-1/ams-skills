#!/usr/bin/env python3
import argparse
from simulate_ota_dc import simulate_dc
from plot_ota import plot_dc

if __name__ == "__main__":
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    ).parse_args()
    plot_dc(simulate_dc())

