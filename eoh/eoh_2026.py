import numpy as np

def design_weights(elapsed, remaining, error, drift, incumbent, clearance):
    """Return (position, effort, slew) weights broadcastable to (K,N,3)."""
    inc = np.where(incumbent > 0.5, 1.0, 0.0)
    new = 1.0 - inc
    rem_pos = np.maximum(remaining, 0.0)
    overdue = np.maximum(-remaining, 0.0)
    gap = np.maximum(clearance, 0.0)
    tight = np.exp(-gap / 0.55)
    slack = 1.0 - tight
    eabs = np.abs(error)
    dabs = np.abs(drift)
    eterm = np.tanh(eabs / 1.2)
    dterm = np.tanh(dabs / 0.4)
    demand_axis = 0.55 + 0.55 * eterm + 0.35 * dterm
    dn = np.sqrt(np.sum(np.square(drift), axis=2, keepdims=True) + 1e-6)
    en = np.sqrt(np.sum(np.square(error), axis=2, keepdims=True) + 1e-6)
    drift_term = np.tanh(dn / 0.5)
    close = np.exp(-rem_pos / 0.55)
    late = np.exp(-overdue / 0.3)
    terminal = np.clip(0.30 + 0.85 * close + 0.55 * late, 0.0, 1.4)
    yield_factor = np.clip(0.20 + 0.80 * slack, 0.05, 1.0)
    safety_demand = np.clip(0.45 + 0.55 * yield_factor + 0.30 * drift_term, 0.05, 1.3)
    wp_body = (7.0 + 42.0 * terminal) * demand_axis * safety_demand * (0.65 + 0.35 * inc)
    wp = np.where(inc > 0.5, np.clip(wp_body, 0.0, 1000.0), 0.0)
    effort_core = 0.06 + 0.10 * inc + 0.12 * tight + 0.08 * drift_term + 0.04 * np.tanh(en / 1.5)
    effort_new = 0.05 + 0.03 * tight + 0.04 * drift_term
    wu_body = np.where(inc > 0.5, effort_core, effort_new)
    wu = np.clip(wu_body, 0.05, 20.0)
    slew_core = 0.006 + 0.035 * inc + 0.055 * tight + 0.045 * drift_term + 0.015 * np.tanh(en / 2.0)
    slew_new = 0.004 + 0.025 * tight + 0.025 * drift_term
    ws_body = np.where(inc > 0.5, slew_core, slew_new)
    ws = np.clip(ws_body, 0.0, 10.0)
    return wp, wu, ws
