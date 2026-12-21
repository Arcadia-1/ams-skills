#!/usr/bin/env python3
import argparse
from simulate_ota_ac import simulate_ac
from plot_ota import plot_ac

if __name__ == "__main__":
    argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    ).parse_args()
    plot_ac(simulate_ac())

