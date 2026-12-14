"""The constant matrices of the quaternion helpers in filter.py (qrlib.aekf builds its batched Jacobians from them)."""
import numpy as np

from .filter import d_rot_times_a_dq, left_matrix, omega_matrix, quat_to_rot, xi_matrix


def _basis():
    """Linear, bilinear and quadratic forms of the helpers in filter.py.

    omega_matrix, xi_matrix and left_matrix are linear in their argument,
    d_rot_times_a_dq is bilinear in (q, a) and quat_to_rot is quadratic in q, so
    each is exactly one constant matrix applied to w, q, q (x) a or q (x) q.
    """
    e3, e4 = np.eye(3), np.eye(4)
    c_omega = np.stack([omega_matrix(e3[i]).ravel() for i in range(3)])          # 3 x 16
    c_xi = np.stack([xi_matrix(e4[i]).ravel() for i in range(4)])                # 4 x 12
    c_left = np.stack([left_matrix(e4[i]).ravel() for i in range(4)])            # 4 x 16
    c_dra = np.stack([d_rot_times_a_dq(e4[i], e3[j]).ravel()                     # 12 x 12
                      for i in range(4) for j in range(3)])
    c_rot = np.zeros((16, 9))                                                    # 16 x 9
    for i in range(4):
        c_rot[i * 4 + i] = quat_to_rot(e4[i]).ravel()
        for j in range(i + 1, 4):
            c_rot[i * 4 + j] = (quat_to_rot(e4[i] + e4[j]) - quat_to_rot(e4[i])
                                - quat_to_rot(e4[j])).ravel()
    return c_omega, c_xi, c_left, c_dra, c_rot
