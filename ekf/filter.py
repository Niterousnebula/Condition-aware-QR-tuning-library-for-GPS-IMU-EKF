"""Initial state of the 16-state GPS-IMU EKF and the quaternion helpers behind it (the filter itself is qrlib.aekf).

State x = [p (3), v (3), q (4), b_a (3), b_g (3)], ENU navigation frame,
Hamilton scalar-first quaternion q mapping body vectors into the navigation frame.
"""
import numpy as np

N_STATES = 16
GRAVITY = 9.80665
G_NAV = np.array([0.0, 0.0, -GRAVITY])

# Initial covariance diagonal: p, v, q, b_a, b_g
P0_DIAG = np.r_[np.full(3, 25.0), np.full(3, 2.25), np.full(4, 0.07),
                np.full(3, 0.25), np.full(3, 0.0027)]
INIT_ATTITUDE_WINDOW = 1.0      # s of accelerometer data averaged for roll and pitch
HEADING_MOVE_M = 8.0            # the course is taken once the position is this far from its start
HEADING_REST_M = 2.0            # ... measured from the last fix still within this distance (the start)
MAX_POSITION = 1e6              # m; any position beyond this counts as diverged

SL_P, SL_V, SL_Q = slice(0, 3), slice(3, 6), slice(6, 10)


def skew(v):
    return np.array([[0.0, -v[2], v[1]],
                     [v[2], 0.0, -v[0]],
                     [-v[1], v[0], 0.0]])


def quat_to_rot(q):
    """Rotation matrix R(q), body to navigation."""
    qw, qx, qy, qz = q
    return np.array([
        [qw * qw + qx * qx - qy * qy - qz * qz, 2 * (qx * qy - qw * qz), 2 * (qx * qz + qw * qy)],
        [2 * (qx * qy + qw * qz), qw * qw - qx * qx + qy * qy - qz * qz, 2 * (qy * qz - qw * qx)],
        [2 * (qx * qz - qw * qy), 2 * (qy * qz + qw * qx), qw * qw - qx * qx - qy * qy + qz * qz]])


def omega_matrix(w):
    """Right-multiplication matrix: q ⊗ [0, w] = omega_matrix(w) @ q."""
    wx, wy, wz = w
    return np.array([[0.0, -wx, -wy, -wz],
                     [wx, 0.0, wz, -wy],
                     [wy, -wz, 0.0, wx],
                     [wz, wy, -wx, 0.0]])


def xi_matrix(q):
    """q ⊗ [0, w] = xi_matrix(q) @ w."""
    qw, qx, qy, qz = q
    return np.array([[-qx, -qy, -qz],
                     [qw, -qz, qy],
                     [qz, qw, -qx],
                     [-qy, qx, qw]])


def d_rot_times_a_dq(q, a):
    """Jacobian of R(q) @ a with respect to q (3 x 4)."""
    qw, e = q[0], q[1:]
    J = np.empty((3, 4))
    J[:, 0] = qw * a + np.cross(e, a)
    J[:, 1:] = (e @ a) * np.eye(3) + np.outer(e, a) - np.outer(a, e) - qw * skew(a)
    return 2.0 * J


def quat_step_matrix(w, dt):
    """Exact transition for constant body rate: q_k = quat_step_matrix(w, dt) @ q_{k-1}."""
    angle = np.linalg.norm(w) * dt
    half = 0.5 * angle
    if angle < 1e-9:
        return np.eye(4) + 0.5 * omega_matrix(w) * dt
    return np.cos(half) * np.eye(4) + (np.sin(half) / np.linalg.norm(w)) * omega_matrix(w)


def left_matrix(q):
    """Left-multiplication matrix: q ⊗ p = left_matrix(q) @ p."""
    qw, qx, qy, qz = q
    return np.array([[qw, -qx, -qy, -qz],
                     [qx, qw, -qz, qy],
                     [qy, qz, qw, -qx],
                     [qz, -qy, qx, qw]])


def rot_to_quat(R_nb):
    """Unit quaternion from a rotation matrix."""
    trace = np.trace(R_nb)
    s = np.array([1 + trace, 1 + R_nb[0, 0] - R_nb[1, 1] - R_nb[2, 2],
                  1 - R_nb[0, 0] + R_nb[1, 1] - R_nb[2, 2], 1 - R_nb[0, 0] - R_nb[1, 1] + R_nb[2, 2]])
    i = int(np.argmax(s))
    q = np.zeros(4)
    q[i] = np.sqrt(s[i]) / 2
    if i == 0:
        q[1:] = np.array([R_nb[2, 1] - R_nb[1, 2], R_nb[0, 2] - R_nb[2, 0], R_nb[1, 0] - R_nb[0, 1]]) / (4 * q[0])
    elif i == 1:
        q[[0, 2, 3]] = np.array([R_nb[2, 1] - R_nb[1, 2], R_nb[0, 1] + R_nb[1, 0], R_nb[0, 2] + R_nb[2, 0]]) / (4 * q[1])
    elif i == 2:
        q[[0, 1, 3]] = np.array([R_nb[0, 2] - R_nb[2, 0], R_nb[0, 1] + R_nb[1, 0], R_nb[1, 2] + R_nb[2, 1]]) / (4 * q[2])
    else:
        q[[0, 1, 2]] = np.array([R_nb[1, 0] - R_nb[0, 1], R_nb[0, 2] + R_nb[2, 0], R_nb[1, 2] + R_nb[2, 1]]) / (4 * q[3])
    return q / np.linalg.norm(q)


def measurement_channels(data):
    """Which of the six GPS channels [e, n, u, ve, vn, vu] a dataset provides.

    A channel is used when it is finite at every fix; NaN in the processed data means the
    source has no such channel (an F9P .pos file has no velocity, a phone has no altitude).
    The filter then updates with just those channels. Position e and n are always needed.
    """
    z = np.hstack([data["p_gps"], data["v_gps"]])
    channels = np.flatnonzero(np.isfinite(z).all(axis=0))
    if not {0, 1} <= set(channels.tolist()):
        raise ValueError("the dataset has no usable GPS east/north position")
    return channels


def _heading(R_nb):
    """Heading of body x from north, clockwise, in radians, for a body-to-ENU rotation."""
    return float(np.arctan2(R_nb[0, 0], R_nb[1, 0]))


def gnss_departure(data):
    """First GNSS motion: (course, time of the course, time the vehicle left its start), or None.

    The course is the direction of the displacement from the last fix near the start to the first
    fix HEADING_MOVE_M away, as a heading (radians from north, clockwise). The GNSS error is slow, so
    the offset cancels in a displacement and the course is good to about 10 degrees.
    """
    t, p = data["t_gps"], data["p_gps"][:, :2]
    dist = np.hypot(p[:, 0] - p[0, 0], p[:, 1] - p[0, 1])
    moved = np.flatnonzero(dist > HEADING_MOVE_M)
    if not len(moved):
        return None
    i = int(moved[0])
    still = np.flatnonzero(dist[:i] < HEADING_REST_M)
    j = int(still[-1]) if len(still) else 0
    course = float(np.arctan2(p[i, 0] - p[j, 0], p[i, 1] - p[j, 1]))
    return course, 0.5 * (t[i] + t[j]), float(t[j])


def initial_heading_correction(data, R0):
    """Rotation (about up) that turns the initial yaw guess into the GNSS course, or None.

    The vehicle is assumed to move along its body x axis (true for a ground vehicle). The attitude is
    propagated from the start to the middle of the first leg with the gyro (bias taken from the
    stationary part before the vehicle leaves, when there is one), and the yaw offset that makes body x
    point along the GNSS course there is returned as a heading change in radians.
    """
    dep = gnss_departure(data)
    if dep is None:
        return None
    course, t_c, t_leave = dep
    t_imu, gyro = data["t_imu"], data["gyro"]
    k_end = int(np.searchsorted(t_imu, t_c))
    if k_end < 2 or k_end >= len(t_imu):
        return None
    rest = t_imu < t_leave - 1.0
    bias = gyro[rest].mean(axis=0) if t_leave - t_imu[0] > 3.0 and rest.sum() > 10 else np.zeros(3)
    q = rot_to_quat(R0)
    for k in range(1, k_end + 1):
        q = quat_step_matrix(gyro[k - 1] - bias, t_imu[k] - t_imu[k - 1]) @ q
        q = q / np.linalg.norm(q)
    return float((course - _heading(quat_to_rot(q)) + np.pi) % (2 * np.pi) - np.pi)


def init_state(data):
    """Initial state and covariance.

    Position and velocity come from the first GPS fix; a channel the dataset lacks
    (NaN) starts at 0, so a dataset without GPS velocity assumes a start at rest. Roll and
    pitch come from the mean specific force over the first second; yaw starts at 0 (body x
    pointing east) and is corrected from GPS once the vehicle moves. With GPS velocity that
    correction is fast. Without it (position only) yaw is only weakly observable, so when
    the initial yaw is turned to the GNSS course of the first leg
    (initial_heading_correction); if the vehicle never moves far enough, yaw stays at east.
    """
    t_imu, accel = data["t_imu"], data["accel"]
    up = accel[t_imu < t_imu[0] + INIT_ATTITUDE_WINDOW].mean(axis=0)
    up = up / np.linalg.norm(up)
    x_axis = np.array([1.0, 0.0, 0.0])
    east = x_axis - (x_axis @ up) * up
    east = east / np.linalg.norm(east)
    north = np.cross(up, east)

    x0 = np.zeros(N_STATES)
    x0[SL_P] = np.nan_to_num(data["p_gps"][0], nan=0.0)
    x0[SL_V] = np.nan_to_num(data["v_gps"][0], nan=0.0)
    R0 = np.vstack([east, north, up])
    has_velocity = {3, 4} <= set(measurement_channels(data).tolist())
    if not has_velocity:
        delta = initial_heading_correction(data, R0)
        if delta is not None:               # a heading change of delta is a rotation of -delta about up
            c, s_ = np.cos(-delta), np.sin(-delta)
            R0 = np.array([[c, -s_, 0.0], [s_, c, 0.0], [0.0, 0.0, 1.0]]) @ R0
    x0[SL_Q] = rot_to_quat(R0)
    return x0, np.diag(P0_DIAG)
