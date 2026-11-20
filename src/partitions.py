
from pathlib import Path
import json
import csv

import numpy as np
from sklearn.cluster import MiniBatchKMeans


SCENARIOS = {
    "A": {
        "name": "equal_size_strongly_separated",
        "ratio": (0.5, 0.5),
        "distribution": "strongly_separated",
        "seed": 59401,
    },
    "B": {
        "name": "unequal_size_random",
        "ratio": (0.9, 0.1),
        "distribution": "random",
        "seed": 59402,
    },
    "C": {
        "name": "unequal_size_strongly_separated",
        "ratio": (0.9, 0.1),
        "distribution": "strongly_separated",
        "seed": 59403,
    },
}


def _sizes(n, ratio):
    n0 = int(round(n * ratio[0]))
    n0 = min(max(n0, 1), n - 1)
    return n0, n - n0


def make_partition(vectors, scenario_id, seed=None, sample_size=100000):
    if scenario_id not in SCENARIOS:
        raise ValueError(f"Unknown scenario: {scenario_id}")

    cfg = SCENARIOS[scenario_id]
    n = len(vectors)

    if n < 2:
        raise ValueError("At least two vectors are required")

    n0, n1 = _sizes(n, cfg["ratio"])
    seed = cfg["seed"] if seed is None else int(seed)
    rng = np.random.default_rng(seed)

    if cfg["distribution"] == "random":
        perm = rng.permutation(n)
        shard0 = perm[:n0]
        shard1 = perm[n0:]

        diagnostics = {
            "partition_method": "seeded_random_permutation"
        }

    else:
        sample_idx = np.arange(n)

        if n > sample_size:
            sample_idx = np.sort(
                rng.choice(n, size=sample_size, replace=False)
            )

        sample = np.asarray(
            vectors[sample_idx], dtype=np.float32
        )

        km = MiniBatchKMeans(
            n_clusters=2,
            random_state=seed,
            batch_size=4096,
            n_init=5,
            max_iter=100,
            reassignment_ratio=0.0,
        )

        km.fit(sample)

        centers = km.cluster_centers_.astype(np.float32)

        # Direction connecting the two cluster centroids.
        direction = centers[1] - centers[0]
        centroid_distance = float(np.linalg.norm(direction))

        if centroid_distance < 1e-12:
            raise ValueError(
                "KMeans produced effectively identical centroids; "
                "cannot construct a separated partition."
            )

        direction /= centroid_distance
        midpoint = (centers[0] + centers[1]) / 2.0

        # Project every vector onto the centroid-separation axis.
        projections = np.empty(n, dtype=np.float32)

        chunk_size = 50000

        for start in range(0, n, chunk_size):
            end = min(start + chunk_size, n)

            x = np.asarray(
                vectors[start:end], dtype=np.float32
            )

            projections[start:end] = (
                (x - midpoint) @ direction
            )

        # Determine which side corresponds to the smaller
        # KMeans cluster.
        sample_labels = km.predict(sample)
        cluster_counts = np.bincount(
            sample_labels, minlength=2
        )

        if n0 == n1:
            # A: divide at the projection median.
            order = np.argsort(
                projections, kind="stable"
            )

            shard0 = order[:n0]
            shard1 = order[n0:]

        else:
            # C: choose the 10% tail on the side of the
            # smaller KMeans cluster.
            if cluster_counts[1] < cluster_counts[0]:
                order = np.argsort(
                    projections, kind="stable"
                )
                shard1 = order[-n1:]

            else:
                order = np.argsort(
                    projections, kind="stable"
                )
                shard1 = order[:n1]

            mask = np.ones(n, dtype=bool)
            mask[shard1] = False
            shard0 = np.flatnonzero(mask)

        mean0 = float(np.mean(projections[shard0]))
        mean1 = float(np.mean(projections[shard1]))

        diagnostics = {
            "partition_method": "kmeans_centroid_axis_projection",
            "centroids": centers.tolist(),
            "centroid_distance_l2": centroid_distance,
            "sample_cluster_counts": cluster_counts.tolist(),
            "shard0_mean_projection": mean0,
            "shard1_mean_projection": mean1,
            "absolute_projection_gap": abs(mean0 - mean1),
            "projection_axis": direction.tolist(),
        }

    shard0 = np.sort(
        np.asarray(shard0, dtype=np.int64)
    )

    shard1 = np.sort(
        np.asarray(shard1, dtype=np.int64)
    )

    if len(shard0) != n0 or len(shard1) != n1:
        raise RuntimeError("Incorrect partition sizes")

    if np.intersect1d(shard0, shard1).size:
        raise RuntimeError("Partitions overlap")

    if len(np.union1d(shard0, shard1)) != n:
        raise RuntimeError("Partitions do not cover all vectors")

    metadata = {
        "scenario_id": scenario_id,
        "scenario_name": cfg["name"],
        "distribution": cfg["distribution"],
        "ratio_requested": list(cfg["ratio"]),
        "ratio_actual": [len(shard0) / n, len(shard1) / n],
        "seed": seed,
        "num_vectors": n,
        "shard_sizes": [len(shard0), len(shard1)],
        **diagnostics,
    }

    return shard0, shard1, metadata


def save_partition(out_dir, shard0, shard1, metadata):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    np.save(out / "shard0.npy", shard0)
    np.save(out / "shard1.npy", shard1)

    with (out / "metadata.csv").open(
        "w", newline=""
    ) as f:
        writer = csv.writer(f)
        writer.writerow(["original_id", "shard_id"])

        writer.writerows(
            (int(i), 0) for i in shard0
        )

        writer.writerows(
            (int(i), 1) for i in shard1
        )

    (out / "partition.json").write_text(
        json.dumps(metadata, indent=2)
    )
