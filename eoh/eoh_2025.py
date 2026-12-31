import numpy as np

def design_weights(elapsed, remaining, error, drift, incumbent, clearance):
    """Return (position, effort, slew) weights broadcastable to (K,N,3)."""
    inc = np.where(incumbent, 1.0, 0.0)
    new = 1.0 - inc
    gap = np.maximum(clearance, 0.0)
    barrier = 1.0 / (1.0 + np.log1p(gap / 0.30))
    rem_pos = np.maximum(remaining, 0.0)
    rem_neg = np.maximum(-remaining, 0.0)
    urgency = np.exp(-rem_pos / 0.80)
    hold = np.minimum(rem_neg, 2.5)
    err_sq = np.sum(np.square(error), axis=2, keepdims=True)
    drift_sq = np.sum(np.square(drift), axis=2, keepdims=True)
    err_mag = np.sqrt(err_sq)
    drift_mag = np.sqrt(drift_sq)
    err_n = np.tanh(err_mag / 1.25)
    drift_n = np.tanh(drift_mag / 0.32)
    axis_share = np.square(error) / (err_sq + 0.28)
    axis_factor = 0.82 + 0.36 * axis_share
    recovery = urgency * (0.55 + err_n) * (1.0 + 0.9 * barrier)
    wp_inc = 52.0 * np.exp(1.45 * recovery) * (1.0 + 0.30 * hold) * (1.0 + 0.55 * barrier)
    wp = inc * wp_inc * axis_factor
    wp = np.clip(wp, 0.0, 1000.0)
    wu_inc = 0.42 + 2.70 * barrier / (1.0 + 0.7 * urgency) + 0.85 * drift_n + 0.20 * err_n
    wu_new = 0.18 + 0.75 * barrier + 0.55 * drift_n + 0.16 * (1.0 - urgency)
    wu = inc * wu_inc + new * wu_new
    wu = np.clip(wu, 0.05, 20.0)
    ws_inc = 0.16 + 1.10 * barrier + 0.74 * drift_n + 0.22 * hold + 0.10 * err_n
    ws_new = 0.08 + 0.45 * barrier + 0.32 * drift_n + 0.11 * (1.0 - urgency)
    ws = inc * ws_inc + new * ws_new
    ws = np.clip(ws, 0.0, 10.0)
    wu_full = wu * np.ones_like(axis_factor)
    ws_full = ws * np.ones_like(axis_factor)
    return wp, wu_full, ws_full
