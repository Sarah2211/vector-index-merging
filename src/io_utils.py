"""Vector/ID file readers and writers.

Formats
-------
fvecs / ivecs : per row, int32 dimension followed by that many float32/int32
fbin / ibin   : int32 rows, int32 dim, then the row-major matrix
.npy          : NumPy arrays
i64bin        : int64 n, then n int64 values (ID arrays passed to the drivers)
i64mat        : int64 rows, int64 cols, then int64 matrix (driver search output)
graph csr     : see read_graph_csr (driver level-0 graph export)
"""
from pathlib import Path
import struct

import numpy as np


# --------------------------------------------------------------------- vecs
def _read_vecs(path, dtype):
    """Vectorised fvecs/ivecs reader with full validation."""
    path = Path(path)
    raw = np.fromfile(path, dtype="<i4")
    if raw.size == 0:
        raise ValueError(f"No vectors found in {path}")
    dim = int(raw[0])
    if dim <= 0:
        raise ValueError(f"Invalid dimension {dim} in {path}")
    row_len = dim + 1
    if raw.size % row_len != 0:
        raise ValueError(f"Truncated vector or inconsistent dimensions in {path}")
    rows = raw.reshape(-1, row_len)
    if not np.all(rows[:, 0] == dim):
        dims = set(np.unique(rows[:, 0]).tolist())
        raise ValueError(f"Inconsistent dimensions in {path}: {dims}")
    body = np.ascontiguousarray(rows[:, 1:])
    return body.view(dtype).astype(dtype, copy=False)


def read_fvecs(path):
    return _read_vecs(path, np.float32)


def read_ivecs(path):
    return _read_vecs(path, np.int32)


def read_fbin(path, mmap=False):
    path = Path(path)
    with path.open("rb") as f:
        header = f.read(8)
    if len(header) != 8:
        raise ValueError(f"Invalid fbin header: {path}")
    n, d = struct.unpack("<ii", header)
    if n <= 0 or d <= 0:
        raise ValueError(f"Invalid fbin header in {path}: n={n} d={d}")
    expected = 8 + 4 * n * d
    if path.stat().st_size != expected:
        raise ValueError(f"Invalid/truncated fbin matrix: {path}")
    if mmap:
        return np.memmap(path, dtype="<f4", mode="r", offset=8, shape=(n, d))
    return np.fromfile(path, dtype="<f4", count=n * d, offset=8).reshape(n, d)


def read_ibin(path):
    with Path(path).open("rb") as f:
        header = f.read(8)
        if len(header) != 8:
            raise ValueError(f"Invalid ibin header: {path}")
        n, d = struct.unpack("<ii", header)
        arr = np.fromfile(f, dtype="<i4", count=n * d)
    if n <= 0 or d <= 0 or arr.size != n * d:
        raise ValueError(f"Invalid/truncated ibin matrix: {path}")
    return arr.reshape(n, d).astype(np.int32, copy=False)


def load_matrix(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".npy":
        return np.load(path)
    if suffix == ".fvecs":
        return read_fvecs(path)
    if suffix == ".ivecs":
        return read_ivecs(path)
    if suffix == ".fbin":
        return read_fbin(path)
    if suffix == ".ibin":
        return read_ibin(path)
    raise ValueError(f"Unsupported file format: {path}")


def write_fvecs(path, matrix):
    matrix = np.ascontiguousarray(matrix, dtype="<f4")
    n, d = matrix.shape
    out = np.empty((n, d + 1), dtype="<i4")
    out[:, 0] = d
    out[:, 1:] = matrix.view("<i4")  # bit-exact copy of the float payload
    out.tofile(Path(path))


def write_ivecs(path, matrix):
    matrix = np.asarray(matrix, dtype="<i4")
    n, d = matrix.shape
    out = np.empty((n, d + 1), dtype="<i4")
    out[:, 0] = d
    out[:, 1:] = matrix
    out.tofile(Path(path))


def write_fbin(path, matrix, chunk_rows=200_000):
    """Write float32 fbin, streaming in chunks (works with memmaps)."""
    n, d = matrix.shape
    if n > np.iinfo(np.int32).max:
        raise ValueError("fbin supports at most 2^31-1 rows")
    with Path(path).open("wb") as f:
        np.array([n, d], dtype="<i4").tofile(f)
        for s in range(0, n, chunk_rows):
            np.ascontiguousarray(matrix[s:s + chunk_rows], dtype="<f4").tofile(f)


# ------------------------------------------------------------ driver files
def write_i64bin(path, values):
    values = np.ascontiguousarray(values, dtype="<i8")
    with Path(path).open("wb") as f:
        np.array([values.size], dtype="<i8").tofile(f)
        values.tofile(f)


def read_i64bin(path):
    raw = np.fromfile(path, dtype="<i8")
    n = int(raw[0])
    if raw.size != n + 1:
        raise ValueError(f"Invalid/truncated i64bin: {path}")
    return raw[1:]


def read_i64mat(path):
    raw = np.fromfile(path, dtype="<i8")
    rows, cols = int(raw[0]), int(raw[1])
    if raw.size != 2 + rows * cols:
        raise ValueError(f"Invalid/truncated i64mat: {path}")
    return raw[2:].reshape(rows, cols)


def read_graph_csr(path):
    """Level-0 graph exported by the drivers, already in original-ID space.

    Returns dict(node_ids[int64 n], offsets[int64 n+1], neighbors[int64 e],
    entry_id[int], upper_src/upper_dst[int64 u] = edges of all layers >= 1). Node u (original ID node_ids[u]) has out-neighbours
    neighbors[offsets[u]:offsets[u+1]] (original IDs).
    """
    with Path(path).open("rb") as f:
        n, e, entry = np.fromfile(f, dtype="<i8", count=3)
        node_ids = np.fromfile(f, dtype="<i4", count=n).astype(np.int64)
        offsets = np.fromfile(f, dtype="<i8", count=n + 1)
        neighbors = np.fromfile(f, dtype="<i4", count=e).astype(np.int64)
        nu = np.fromfile(f, dtype="<i8", count=1)
        nu = int(nu[0]) if nu.size else 0
        upper_src = np.fromfile(f, dtype="<i4", count=nu).astype(np.int64)
        upper_dst = np.fromfile(f, dtype="<i4", count=nu).astype(np.int64)
    if upper_src.size != nu or upper_dst.size != nu:
        raise ValueError(f"Invalid/truncated upper-layer edges in graph export: {path}")
    if node_ids.size != n or offsets.size != n + 1 or neighbors.size != e or offsets[-1] != e:
        raise ValueError(f"Invalid/truncated graph export: {path}")
    return {"node_ids": node_ids, "offsets": offsets, "neighbors": neighbors, "entry_id": int(entry),
            "upper_src": upper_src, "upper_dst": upper_dst}
