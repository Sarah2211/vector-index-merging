from pathlib import Path
import struct
import numpy as np

def read_fvecs(path):
    path = Path(path)
    rows = []
    with path.open("rb") as f:
        while True:
            head = f.read(4)
            if not head:
                break
            if len(head) != 4:
                raise ValueError(f"Truncated dimension header in {path}")
            dim = struct.unpack("<i", head)[0]
            if dim <= 0:
                raise ValueError(f"Invalid dimension {dim} in {path}")
            data = f.read(dim * 4)
            if len(data) != dim * 4:
                raise ValueError(f"Truncated vector in {path}")
            rows.append(np.frombuffer(data, dtype="<f4").copy())
    if not rows:
        raise ValueError(f"No vectors found in {path}")
    dims = {len(x) for x in rows}
    if len(dims) != 1:
        raise ValueError(f"Inconsistent dimensions in {path}: {dims}")
    return np.vstack(rows).astype(np.float32, copy=False)

def read_ivecs(path):
    path = Path(path)
    rows = []
    with path.open("rb") as f:
        while True:
            head = f.read(4)
            if not head:
                break
            if len(head) != 4:
                raise ValueError(f"Truncated dimension header in {path}")
            dim = struct.unpack("<i", head)[0]
            if dim <= 0:
                raise ValueError(f"Invalid dimension {dim} in {path}")
            data = f.read(dim * 4)
            if len(data) != dim * 4:
                raise ValueError(f"Truncated integer vector in {path}")
            rows.append(np.frombuffer(data, dtype="<i4").copy())
    if not rows:
        raise ValueError(f"No vectors found in {path}")
    dims = {len(x) for x in rows}
    if len(dims) != 1:
        raise ValueError(f"Inconsistent dimensions in {path}: {dims}")
    return np.vstack(rows).astype(np.int32, copy=False)

def read_fbin(path):
    with Path(path).open("rb") as f:
        header = f.read(8)
        if len(header) != 8:
            raise ValueError(f"Invalid fbin header: {path}")
        n, d = struct.unpack("<ii", header)
        arr = np.fromfile(f, dtype="<f4", count=n*d)
    if n <= 0 or d <= 0 or arr.size != n*d:
        raise ValueError(f"Invalid/truncated fbin matrix: {path}")
    return arr.reshape(n, d).astype(np.float32, copy=False)

def read_ibin(path):
    with Path(path).open("rb") as f:
        header = f.read(8)
        if len(header) != 8:
            raise ValueError(f"Invalid ibin header: {path}")
        n, d = struct.unpack("<ii", header)
        arr = np.fromfile(f, dtype="<i4", count=n*d)
    if n <= 0 or d <= 0 or arr.size != n*d:
        raise ValueError(f"Invalid/truncated ibin matrix: {path}")
    return arr.reshape(n, d).astype(np.int32, copy=False)

def load_matrix(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".npy":
        return np.load(path, mmap_mode=None)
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
    matrix = np.asarray(matrix, dtype=np.float32, order="C")
    with Path(path).open("wb") as f:
        for row in matrix:
            f.write(struct.pack("<i", matrix.shape[1]))
            f.write(row.astype("<f4", copy=False).tobytes())

def write_ivecs(path, matrix):
    matrix = np.asarray(matrix, dtype=np.int32, order="C")
    with Path(path).open("wb") as f:
        for row in matrix:
            f.write(struct.pack("<i", matrix.shape[1]))
            f.write(row.astype("<i4", copy=False).tobytes())
