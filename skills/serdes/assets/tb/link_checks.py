"""Eye and bit-error helpers shared by the SerDes analyzers.

`symbol_eye` sorts every UI by the symbol that was really sent. An eye that sorts
by the sign of its own waveform reports a small opening even when the eye is closed.
"""

from __future__ import annotations

import math

import numpy as np


def ber_upper_bound(errors: int, bits: int, confidence: float = 0.95) -> float:
    """Upper confidence bound on BER (Poisson); zero errors in N bits gives about 3/N."""
    lo, hi = 0.0, 10.0 * (errors + 5.0)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        term = total = math.exp(-mid)
        for k in range(1, errors + 1):
            term *= mid / k
            total += term
        lo, hi = (mid, hi) if total > 1.0 - confidence else (lo, mid)
    return min(hi / max(bits, 1), 1.0)


def count_errors(
    tx: np.ndarray, rx: np.ndarray, *, max_lag: int, min_lag: int = 0, min_overlap: int = 40
) -> tuple[int, int, int]:
    """Best alignment of two symbol streams. Returns (lag, symbols checked, errors)."""
    n = min(len(tx), len(rx))
    best = (0, 0, n)
    for lag in range(min_lag, max_lag + 1):
        a = tx[max(-lag, 0) : n - max(lag, 0)]
        b = rx[max(lag, 0) : n - max(-lag, 0)]
        if len(a) < min_overlap:
            continue
        errors = int(np.sum(a != b))
        if best[1] == 0 or errors < best[2]:
            best = (lag, len(a), errors)
    if best[1] == 0:
        raise ValueError(f"Too few symbols ({n}) to align the two streams")
    return best


def symbol_eye(
    t: np.ndarray,
    v: np.ndarray,
    symbols: np.ndarray,
    *,
    ui_s: float,
    t_skip: float,
    max_latency_ui: int = 80,
    n_phase: int = 64,
    clk_phase_ui: float | None = None,
) -> dict[str, object]:
    """Eye opening between adjacent levels, with each UI sorted by its sent symbol.

    `symbols[k]` (0..n_levels-1) is the symbol sent during UI k, which starts at k*ui_s.
    Heights are signed: a negative height is the overlap of a closed eye. When
    `clk_phase_ui` (sampling edge modulo 1 UI) is given, the opening at that edge is added.
    """
    n_levels = int(np.max(symbols)) + 1
    k0 = int(math.ceil(t_skip / ui_s))
    n_ui = int(math.floor(float(t[-1]) / ui_s)) - k0
    if n_ui < 40:
        raise ValueError(f"Need at least 40 UI after t_skip, got {n_ui}")
    grid = (k0 + np.arange(n_ui)[:, None] + np.arange(n_phase)[None, :] / n_phase) * ui_s
    traces = np.interp(grid, t, v)

    # Latency: the lag and phase with the strongest correlation to the sent symbols
    centered = traces - np.mean(traces, axis=0)
    best = (-1.0, 0, 0)
    for lag in range(0, max_latency_ui + 1):
        ks = k0 + np.arange(n_ui) - lag
        ok = (ks >= 0) & (ks < len(symbols))
        if np.sum(ok) < 40:
            continue
        s = symbols[ks[ok]] - np.mean(symbols[ks[ok]])
        corr = s @ centered[ok]
        j = int(np.argmax(corr))
        if corr[j] > best[0]:
            best = (float(corr[j]), lag, j)
    _, lag, j_pk = best

    # One UI of phases centered on the correlation peak, all tied to the same symbol
    offsets = np.arange(j_pk - n_phase // 2, j_pk + n_phase // 2)
    m = np.arange(1, n_ui - 1)
    ks = k0 + m - lag
    ok = (ks >= 0) & (ks < len(symbols))
    m, sym = m[ok], symbols[ks[ok]]
    flat = traces.reshape(-1)
    waves = flat[m[:, None] * n_phase + offsets[None, :]]
    opening = np.stack([
        np.min(waves[sym == i + 1], axis=0) - np.max(waves[sym == i], axis=0) for i in range(n_levels - 1)
    ])
    worst = np.min(opening, axis=0)
    c = int(np.argmax(worst))

    def width(row: np.ndarray) -> float:
        if row[c] <= 0.0:
            return 0.0
        lo = hi = c
        while lo > 0 and row[lo - 1] > 0.0:
            lo -= 1
        while hi < n_phase - 1 and row[hi + 1] > 0.0:
            hi += 1
        return (hi - lo + 1) / n_phase

    widths = [width(row) for row in opening]
    res: dict[str, object] = {
        "n_ui": int(len(m)),
        "latency_ui": int(lag),
        "eye_open": bool(worst[c] > 0.0),
        "eye_height_mv": float(worst[c]) * 1e3,
        "eye_width_ui": min(widths),
        "eye_width_ps": min(widths) * ui_s * 1e12,
        "best_phase_ui": float((offsets[c] % n_phase) / n_phase),
        "swing_pp_mv": float(np.max(waves) - np.min(waves)) * 1e3,
    }
    if clk_phase_ui is not None:
        idx = int(round((clk_phase_ui - offsets[0] / n_phase) % 1.0 * n_phase)) % n_phase
        res["eye_height_at_clk_mv"] = float(worst[idx]) * 1e3
    if n_levels > 2:
        levels = [float(np.median(waves[sym == i, c])) for i in range(n_levels)]
        res["levels_mv"] = [x * 1e3 for x in levels]
        res["eye_heights_mv"] = [float(x) * 1e3 for x in opening[:, c]]
        res["eye_widths_ui"] = widths
    return res


def sent_symbols(t: np.ndarray, monitor: np.ndarray, *, ui_s: float, threshold: float | None = 0.5) -> np.ndarray:
    """Symbols on a transmitter monitor, read in mid-UI. `threshold=None` rounds PAM4 levels 0..3."""
    n = int(math.floor(float(t[-1]) / ui_s - 0.5))
    x = np.interp((np.arange(n) + 0.5) * ui_s, t, monitor)
    if threshold is None:
        return np.clip(np.rint(x), 0, 3).astype(int)
    return (x >= threshold).astype(int)
