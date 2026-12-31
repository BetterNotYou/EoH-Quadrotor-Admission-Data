import numpy as np

def design_weights(elapsed, remaining, error, drift, incumbent, clearance):
    """Return (position, effort, slew) weights broadcastable to (K,N,3)."""
    tnow = np.maximum(elapsed, 0.0)
    rem = np.maximum(remaining, 0.0)
    over = np.maximum(-remaining, 0.0)
    gap = np.maximum(clearance, 0.0)
    neg = np.where(clearance < 0.0, 1.0, 0.0)
    err = np.abs(error)
    drf = np.abs(drift)
    err_n = np.sqrt(np.sum(np.square(error), axis=2, keepdims=True))
    drift_n = np.sqrt(np.sum(np.square(drift), axis=2, keepdims=True))
    close = np.exp(-gap / 0.82)
    risk = np.clip(1.0 + 1.10 * close + 2.10 * neg, 1.0, 3.4)
    time_pressure = np.exp(-rem / 1.30) + 1.15 * np.tanh(over / 0.40) + 0.14 * np.tanh(tnow / 3.2)
    time_pressure = np.clip(time_pressure, 0.0, 2.6)
    axis_shape = 0.48 + 0.92 * np.tanh(err / 0.95) + 0.62 * np.tanh(drf / 0.26)
    axis_shape = np.clip(axis_shape, 0.22, 1.95)
    axis_bal = axis_shape / (0.55 + np.mean(axis_shape, axis=2, keepdims=True))
    axis_bal = np.clip(axis_bal, 0.30, 1.85)
    present = np.where(incumbent > 0.5, 1.0, 0.20)
    recovery = 0.65 + 1.25 * np.tanh(err_n / 1.30) + 0.85 * np.tanh(drift_n / 0.32)
    pressure = 0.60 + 1.35 * time_pressure + 0.25 * np.tanh(tnow / 5.0)
    wp = (9.0 + 66.0 * recovery * risk * pressure * present) * (0.58 + 0.48 * axis_bal)
    wp = np.clip(wp, 0.0, 1000.0)
    effort_barrier = 0.50 + 0.80 * np.tanh(err_n / 1.40) + 0.70 * np.tanh(drift_n / 0.30) + 0.95 * close + 0.55 * time_pressure
    wu = (0.14 + 0.78 * np.tanh(effort_barrier / 1.55)) * (0.78 + 0.30 * axis_bal) * (0.65 + 0.45 * present)
    wu = np.clip(wu, 0.05, 20.0)
    slew_barrier = 0.34 + 0.70 * time_pressure + 0.90 * close + 0.52 * np.tanh(drift_n / 0.28) + 0.35 * np.tanh(err_n / 2.1) + 0.35 * neg
    ws = (0.045 + 0.30 * np.tanh(slew_barrier / 1.45)) * (0.82 + 0.22 * axis_bal) * (0.68 + 0.40 * present)
    ws = np.clip(ws, 0.0, 10.0)
    return wp, wu, ws
