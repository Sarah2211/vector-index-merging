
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


def separation_diagnostics(base, shard0, shard1, groundtruth=None, sample_per_shard=1000,
                           k=10, seed=0, log=None):
    """Measure how separated two shards actually are.

    The KMeans/projection partitioner only *intends* to separate the shards;
    these numbers quantify the result so it can be reported, not assumed.

    neighbour mixing: for a stratified sample of base points, the share of
    each point's exact k nearest neighbours (excluding itself) that lie in the
    *other* shard. Under a random partition the expected share for a shard-s
    point is |other shard| / (n - 1); `mixing_ratio` = observed / expected
    (1.0 = indistinguishable from random, 0.0 = no cross-shard neighbours).

    query homes: share of queries whose true top-k neighbours are all in shard
    0, all in shard 1, or split ("mixed"), from the exact ground truth.

    geometry: distance between shard centroids divided by the mean RMS radius
    of the shards (a scale-free separation index).
    """
    from .groundtruth import exact_topk

    rng = np.random.default_rng(seed)
    n = len(base)
    lookup = np.empty(n, dtype=np.int8)
    lookup[shard0] = 0
    lookup[shard1] = 1
    out = {"k": int(k)}

    sizes = {0: len(shard0), 1: len(shard1)}
    for s, ids in ((0, shard0), (1, shard1)):
        m = min(sample_per_shard, len(ids))
        pick = np.sort(rng.choice(ids, size=m, replace=False))
        nn = exact_topk(base, np.asarray(base[pick]), k=k, metric="l2", exclude_self_ids=pick)
        cross = (lookup[nn] != s).mean(axis=1)
        expected = sizes[1 - s] / (n - 1)
        out[f"shard{s}_sampled_points"] = int(m)
        out[f"shard{s}_cross_neighbor_fraction"] = float(cross.mean())
        out[f"shard{s}_cross_neighbor_fraction_random_expectation"] = float(expected)
        out[f"shard{s}_mixing_ratio"] = float(cross.mean() / expected) if expected > 0 else None
        out[f"shard{s}_points_with_any_cross_neighbor"] = float((cross > 0).mean())
        if log:
            log(f"    shard{s}: cross-neighbour share {cross.mean():.4f} "
                f"(random expectation {expected:.4f})")

    # Geometry on a sample (memmap-friendly).
    def _sample_rows(ids, m=20000):
        ids = ids if len(ids) <= m else np.sort(rng.choice(ids, size=m, replace=False))
        return np.asarray(base[ids], dtype=np.float64)

    x0, x1 = _sample_rows(shard0), _sample_rows(shard1)
    c0, c1 = x0.mean(axis=0), x1.mean(axis=0)
    r0 = np.sqrt(((x0 - c0) ** 2).sum(axis=1).mean())
    r1 = np.sqrt(((x1 - c1) ** 2).sum(axis=1).mean())
    dist = float(np.linalg.norm(c0 - c1))
    out["centroid_distance"] = dist
    out["shard0_rms_radius"] = float(r0)
    out["shard1_rms_radius"] = float(r1)
    out["separation_index"] = float(dist / ((r0 + r1) / 2)) if (r0 + r1) > 0 else None

    if groundtruth is not None:
        gt = np.asarray(groundtruth)[:, :k]
        frac1 = (lookup[gt] == 1).mean(axis=1)
        out["queries_home_shard0"] = float((frac1 == 0).mean())
        out["queries_home_shard1"] = float((frac1 == 1).mean())
        out["queries_mixed"] = float(((frac1 > 0) & (frac1 < 1)).mean())
        out["mean_share_of_true_neighbors_in_shard1"] = float(frac1.mean())
    return out
