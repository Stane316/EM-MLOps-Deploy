#!/usr/bin/env python3
"""R5 local-only baseline/evaluation using result codes as opaque labels.

No network access, download, package installation, row-level output, or cloud transfer.
Requires the user's existing NumPy installation. It refuses any CSV whose size,
SHA-256, audit counts, schema width, or raw target codes differ from the authorized
UCI API data.csv audited for R5-B.

Modes:
  --preview-only             inspect the deterministic group split and write only
                             aggregate split counts; no model is trained.
  --confirm-split-and-train  after a human has reviewed the split preview, pass
                             its JSON report; the script verifies same CSV, seed,
                             audit counts, split and script hash before training.

This file is prepared for the user to run locally. The assistant did not execute
it, access the user's PC, install dependencies, or compute any model result.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import random
from decimal import Decimal, ROUND_HALF_UP
import sys
from pathlib import Path
from typing import Any

try:
    import numpy as np
except ImportError:  # No automatic installation: fail closed.
    np = None  # type: ignore[assignment]

SCRIPT_VERSION = "0.1.1"
EXPECTED_SIZE_BYTES = 800_200
EXPECTED_SHA256 = "35dd9aa6870643c292d68343d926869095292a7406d198305cae7435069b59c2"
EXPECTED_ROWS = 11_055
EXPECTED_FEATURES = 30
EXPECTED_TARGET_COUNTS = {-1: 4_898, 1: 6_157}
EXPECTED_UNIQUE_FEATURE_GROUPS = 5_785
EXPECTED_UNIQUE_FULL_ROWS = 5_849
EXPECTED_REPEATED_FEATURE_GROUPS = 2_614
EXPECTED_REPEATED_FEATURE_ROWS = 7_884
EXPECTED_CONFLICT_GROUPS = 64
EXPECTED_DUPLICATE_EXCESS_ROWS = 5_206

TARGET_MAPPING_STATUS = "UNKNOWN"
LABEL_MODE = "RAW_CODE_ONLY"
RATIOS = (0.70, 0.15, 0.15)
LOGISTIC_C = 1.0
LOGISTIC_MAX_ITER = 100
LOGISTIC_TOLERANCE = 1e-7


class BlockedExecution(RuntimeError):
    """Raised when a prerequisite or split check fails closed."""


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def load_and_check_csv(path: Path) -> tuple[list[str], list[tuple[tuple[int, ...], int]], dict[tuple[int, ...], list[int]], dict[str, int]]:
    if not path.is_file():
        raise BlockedExecution("CSV introuvable. Aucune autre source/fichier ne sera téléchargé par ce script.")
    size_bytes = path.stat().st_size
    if size_bytes != EXPECTED_SIZE_BYTES:
        raise BlockedExecution(f"Taille différente de l'artefact R5 autorisé ({size_bytes} octets observés). Arrêt.")
    digest = sha256_file(path)
    if digest != EXPECTED_SHA256:
        raise BlockedExecution("SHA-256 différent de l'artefact R5 autorisé. Arrêt ; ne pas remplacer la source silencieusement.")

    rows: list[tuple[tuple[int, ...], int]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        try:
            header = [cell.strip() for cell in next(reader)]
        except StopIteration as exc:
            raise BlockedExecution("CSV vide. Arrêt.") from exc
        if len(header) != EXPECTED_FEATURES + 1:
            raise BlockedExecution("Largeur d'en-tête inattendue. Arrêt.")
        targets = [i for i, name in enumerate(header) if name.lower() == "result"]
        if len(targets) != 1:
            raise BlockedExecution("Le CSV doit contenir exactement une colonne nommée result. Arrêt.")
        target_index = targets[0]
        feature_indices = [i for i in range(len(header)) if i != target_index]
        if len(feature_indices) != EXPECTED_FEATURES or any(not header[i] for i in feature_indices):
            raise BlockedExecution("Schéma de caractéristiques inattendu. Arrêt.")

        for line_number, row in enumerate(reader, start=2):
            if len(row) != len(header) or any(cell.strip() == "" for cell in row):
                raise BlockedExecution(f"Ligne vide ou de largeur incorrecte (ligne {line_number}). Arrêt.")
            try:
                values = [int(cell.strip()) for cell in row]
            except ValueError as exc:
                raise BlockedExecution(f"Valeur non entière observée (ligne {line_number}). Arrêt.") from exc
            code = values[target_index]
            if code not in (-1, 1):
                raise BlockedExecution(f"Code result hors de -1/1 (ligne {line_number}). Arrêt.")
            features = tuple(values[i] for i in feature_indices)
            rows.append((features, code))

    if len(rows) != EXPECTED_ROWS:
        raise BlockedExecution(f"Nombre de lignes différent de l'audit R5-B ({len(rows)}). Arrêt.")

    target_counts = {-1: 0, 1: 0}
    grouped: dict[tuple[int, ...], list[int]] = {}
    full_rows: set[tuple[tuple[int, ...], int]] = set()
    for features, code in rows:
        target_counts[code] += 1
        grouped.setdefault(features, []).append(code)
        full_rows.add((features, code))

    repeated_groups = [codes for codes in grouped.values() if len(codes) > 1]
    conflict_groups = [codes for codes in grouped.values() if len(set(codes)) > 1]
    observed = {
        "rows": len(rows),
        "feature_groups": len(grouped),
        "unique_full_rows": len(full_rows),
        "duplicate_excess_rows": len(rows) - len(full_rows),
        "repeated_feature_groups": len(repeated_groups),
        "repeated_feature_rows": sum(len(codes) for codes in repeated_groups),
        "conflict_groups": len(conflict_groups),
        "target_minus_one": target_counts[-1],
        "target_plus_one": target_counts[1],
    }
    expected = {
        "rows": EXPECTED_ROWS,
        "feature_groups": EXPECTED_UNIQUE_FEATURE_GROUPS,
        "unique_full_rows": EXPECTED_UNIQUE_FULL_ROWS,
        "duplicate_excess_rows": EXPECTED_DUPLICATE_EXCESS_ROWS,
        "repeated_feature_groups": EXPECTED_REPEATED_FEATURE_GROUPS,
        "repeated_feature_rows": EXPECTED_REPEATED_FEATURE_ROWS,
        "conflict_groups": EXPECTED_CONFLICT_GROUPS,
        "target_minus_one": EXPECTED_TARGET_COUNTS[-1],
        "target_plus_one": EXPECTED_TARGET_COUNTS[1],
    }
    if observed != expected:
        raise BlockedExecution("Les contrôles structurels ne correspondent pas à l'audit R5-B. Arrêt.")
    return header, rows, grouped, observed


def rounded_count(n: int, ratio: float) -> int:
    # Decimal avoids a float-boundary underflow for 5,785 * 0.70 (4049.499999...).
    exact = Decimal(n) * Decimal(str(ratio))
    return int(exact.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def create_group_split(
    rows: list[tuple[tuple[int, ...], int]],
    grouped: dict[tuple[int, ...], list[int]],
    seed: int,
) -> tuple[dict[str, dict[str, Any]], dict[str, tuple[Any, Any]]]:
    groups = sorted(grouped)
    random.Random(seed).shuffle(groups)
    n_groups = len(groups)
    n_train = rounded_count(n_groups, RATIOS[0])
    n_validation = rounded_count(n_groups, RATIOS[1])
    n_test = n_groups - n_train - n_validation
    if min(n_train, n_validation, n_test) <= 0:
        raise BlockedExecution("Une partition serait vide. Arrêt.")

    group_sets = {
        "train": groups[:n_train],
        "validation": groups[n_train:n_train + n_validation],
        "test": groups[n_train + n_validation:],
    }
    assigned = {feature: name for name, keys in group_sets.items() for feature in keys}
    if len(assigned) != n_groups:
        raise BlockedExecution("Un groupe de caractéristiques n'a pas une partition unique. Arrêt.")

    arrays: dict[str, tuple[Any, Any]] = {}
    summaries: dict[str, dict[str, Any]] = {}
    for name, keys in group_sets.items():
        features_out: list[tuple[int, ...]] = []
        labels_out: list[int] = []
        conflicts = 0
        for feature in keys:
            labels = grouped[feature]
            features_out.extend([feature] * len(labels))
            labels_out.extend(labels)
            if len(set(labels)) > 1:
                conflicts += 1
        x = np.asarray(features_out, dtype=np.int64)
        y = np.asarray(labels_out, dtype=np.int64)
        arrays[name] = (x, y)
        supports = {str(code): int(np.count_nonzero(y == code)) for code in (-1, 1)}
        summaries[name] = {
            "group_count": len(keys),
            "group_share": len(keys) / n_groups,
            "row_count": int(y.size),
            "row_share": int(y.size) / len(rows),
            "raw_code_support": supports,
            "conflicting_groups": conflicts,
        }
        if supports["-1"] == 0 or supports["1"] == 0:
            raise BlockedExecution(f"La partition {name} ne contient pas les deux codes bruts. Arrêt avant modèle.")

    # Assert exact group containment and requested group ratios (integer rounding only).
    if set(group_sets["train"]) & set(group_sets["validation"]):
        raise BlockedExecution("Fuite de groupes entre train et validation. Arrêt.")
    if set(group_sets["train"]) & set(group_sets["test"]):
        raise BlockedExecution("Fuite de groupes entre train et test. Arrêt.")
    if set(group_sets["validation"]) & set(group_sets["test"]):
        raise BlockedExecution("Fuite de groupes entre validation et test. Arrêt.")
    if sum(len(v) for v in group_sets.values()) != n_groups:
        raise BlockedExecution("Tous les groupes ne sont pas assignés exactement une fois. Arrêt.")
    if sum(summaries[name]["row_count"] for name in summaries) != len(rows):
        raise BlockedExecution("Le split ne conserve pas toutes les lignes. Arrêt.")
    if sum(summaries[name]["conflicting_groups"] for name in summaries) != EXPECTED_CONFLICT_GROUPS:
        raise BlockedExecution("Les 64 groupes conflictuels ne sont pas conservés exactement une fois. Arrêt.")

    return summaries, arrays


def fit_category_maps(x_train: Any) -> list[list[int]]:
    return [sorted(int(v) for v in np.unique(x_train[:, column])) for column in range(x_train.shape[1])]


def one_hot_encode(x: Any, category_maps: list[list[int]]) -> tuple[Any, int]:
    if x.ndim != 2 or x.shape[1] != len(category_maps):
        raise BlockedExecution("Dimensions inattendues pour l'encodage. Arrêt.")
    blocks = []
    total_unseen = 0
    for column, categories in enumerate(category_maps):
        values = x[:, column]
        known = np.zeros(values.shape[0], dtype=bool)
        for category in categories:
            mask = values == category
            blocks.append(mask.astype(np.float64))
            known |= mask
        total_unseen += int(np.count_nonzero(~known))
    if not blocks:
        raise BlockedExecution("Aucune colonne one-hot à encoder. Arrêt.")
    return np.column_stack(blocks), total_unseen


def sigmoid(values: Any) -> Any:
    clipped = np.clip(values, -40.0, 40.0)
    return 1.0 / (1.0 + np.exp(-clipped))


def logistic_loss(theta: Any, design: Any, y: Any, l2_strength: float) -> float:
    logits = design @ theta
    penalty = 0.5 * l2_strength * float(theta[1:] @ theta[1:])
    return float(np.mean(np.logaddexp(0.0, logits) - y * logits) + penalty)


def fit_logistic_regression(x: Any, raw_codes: Any) -> tuple[Any, dict[str, Any]]:
    """Fit fixed L2 logistic regression; internal 0/1 encoding is not semantic."""
    y = (raw_codes == 1).astype(np.float64)
    n_rows, n_features = x.shape
    if n_rows == 0 or n_features == 0 or set(int(v) for v in np.unique(raw_codes)) != {-1, 1}:
        raise BlockedExecution("Training requires both raw codes and non-empty features. Arrêt.")
    design = np.column_stack((np.ones(n_rows, dtype=np.float64), x))
    theta = np.zeros(design.shape[1], dtype=np.float64)
    # Fixed C=1.0; objective is mean log-loss + L2 penalty / (2*C*n).
    l2_strength = 1.0 / (LOGISTIC_C * n_rows)
    converged = False
    final_gradient_norm = float("inf")
    iterations = 0

    for iteration in range(1, LOGISTIC_MAX_ITER + 1):
        logits = design @ theta
        probabilities = sigmoid(logits)
        gradient = (design.T @ (probabilities - y)) / n_rows
        gradient[1:] += l2_strength * theta[1:]
        final_gradient_norm = float(np.max(np.abs(gradient)))
        iterations = iteration
        if final_gradient_norm <= LOGISTIC_TOLERANCE:
            converged = True
            break

        curvature = probabilities * (1.0 - probabilities)
        hessian = (design.T @ (design * curvature[:, None])) / n_rows
        hessian[1:, 1:] += l2_strength * np.eye(n_features, dtype=np.float64)
        hessian[0, 0] += 1e-12
        try:
            direction = np.linalg.solve(hessian, gradient)
        except np.linalg.LinAlgError as exc:
            raise BlockedExecution("Le solveur logistique n'a pas pu résoudre le système. Arrêt.") from exc
        if not np.all(np.isfinite(direction)):
            raise BlockedExecution("Le solveur logistique a produit une direction non finie. Arrêt.")

        current_loss = logistic_loss(theta, design, y, l2_strength)
        slope = -float(gradient @ direction)
        step = 1.0
        accepted = False
        for _ in range(30):
            candidate = theta - step * direction
            candidate_loss = logistic_loss(candidate, design, y, l2_strength)
            if math.isfinite(candidate_loss) and candidate_loss <= current_loss + 1e-4 * step * slope:
                theta = candidate
                accepted = True
                break
            step *= 0.5
        if not accepted:
            # Recheck the gradient once; otherwise do not report unverified metrics.
            logits = design @ theta
            probabilities = sigmoid(logits)
            gradient = (design.T @ (probabilities - y)) / n_rows
            gradient[1:] += l2_strength * theta[1:]
            final_gradient_norm = float(np.max(np.abs(gradient)))
            if final_gradient_norm <= LOGISTIC_TOLERANCE:
                converged = True
                break
            raise BlockedExecution("La régression logistique n'a pas convergé; aucun score n'est publié.")

    if not converged:
        logits = design @ theta
        probabilities = sigmoid(logits)
        gradient = (design.T @ (probabilities - y)) / n_rows
        gradient[1:] += l2_strength * theta[1:]
        final_gradient_norm = float(np.max(np.abs(gradient)))
        converged = final_gradient_norm <= LOGISTIC_TOLERANCE
    if not converged or not np.all(np.isfinite(theta)):
        raise BlockedExecution("La régression logistique n'a pas convergé; aucun score n'est publié.")

    return theta, {
        "algorithm": "binary logistic regression with L2 regularization (NumPy Newton/IRLS)",
        "label_mode": LABEL_MODE,
        "target_mapping_status": TARGET_MAPPING_STATUS,
        "internal_code_encoding": {"-1": 0, "1": 1},
        "C_fixed": LOGISTIC_C,
        "max_iter": LOGISTIC_MAX_ITER,
        "tolerance_gradient_inf_norm": LOGISTIC_TOLERANCE,
        "iterations": iterations,
        "converged": True,
        "final_gradient_inf_norm": final_gradient_norm,
        "feature_encoding": "one-hot categories learned on train only; unknown categories map to all-zero for that feature",
    }


def classification_metrics(y_true: Any, y_pred: Any, p_raw_code_1: Any) -> dict[str, Any]:
    labels = (-1, 1)
    matrix = []
    by_code: dict[str, Any] = {}
    for true_code in labels:
        row = [int(np.count_nonzero((y_true == true_code) & (y_pred == pred_code))) for pred_code in labels]
        matrix.append(row)
    for code in labels:
        tp = int(np.count_nonzero((y_true == code) & (y_pred == code)))
        fp = int(np.count_nonzero((y_true != code) & (y_pred == code)))
        fn = int(np.count_nonzero((y_true == code) & (y_pred != code)))
        support = int(np.count_nonzero(y_true == code))
        precision = tp / (tp + fp) if tp + fp else None
        recall = tp / support if support else None
        f1 = (2 * precision * recall / (precision + recall)) if precision is not None and recall is not None and precision + recall else 0.0
        by_code[str(code)] = {"precision": precision, "recall": recall, "f1": f1, "support": support}
    clipped = np.clip(p_raw_code_1, 1e-15, 1.0 - 1e-15)
    y01 = (y_true == 1).astype(np.float64)
    log_loss = float(-np.mean(y01 * np.log(clipped) + (1.0 - y01) * np.log(1.0 - clipped)))
    return {
        "label_mode": LABEL_MODE,
        "target_mapping_status": TARGET_MAPPING_STATUS,
        "confusion_matrix": {"label_order": [-1, 1], "rows_true_columns_predicted": matrix},
        "per_raw_code": by_code,
        "accuracy": float(np.mean(y_true == y_pred)),
        "balanced_accuracy_over_raw_codes": float(np.mean([by_code[str(code)]["recall"] for code in labels])),
        "log_loss_for_raw_code_1_vs_raw_code_minus_1": log_loss,
        "predicted_raw_code_1_threshold": 0.5,
    }


def majority_raw_code(train_codes: Any) -> int:
    minus = int(np.count_nonzero(train_codes == -1))
    plus = int(np.count_nonzero(train_codes == 1))
    # Deterministic tie-break, without semantic interpretation.
    return -1 if minus >= plus else 1


def metrics_for_split(y_true: Any, majority_code: int, theta: Any, category_maps: list[list[int]], x_raw: Any) -> dict[str, Any]:
    x_encoded, unseen = one_hot_encode(x_raw, category_maps)
    design = np.column_stack((np.ones(x_encoded.shape[0], dtype=np.float64), x_encoded))
    p1 = sigmoid(design @ theta)
    predicted = np.where(p1 >= 0.5, 1, -1).astype(np.int64)
    majority_predictions = np.full(y_true.shape[0], majority_code, dtype=np.int64)
    return {
        "majority_raw_code_baseline": classification_metrics(y_true, majority_predictions, np.full(y_true.shape[0], 1.0 if majority_code == 1 else 0.0)),
        "logistic_regression": classification_metrics(y_true, predicted, p1),
        "unseen_feature_values_count": unseen,
    }


def new_output_directory(root: Path, prefix: str) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    base = f"{prefix}_{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}"
    candidate = root / base
    suffix = 1
    while candidate.exists():
        candidate = root / f"{base}_{suffix:02d}"
        suffix += 1
    candidate.mkdir()
    return candidate


def make_run_summary(source_digest: str, source_size: int, seed: int, audit: dict[str, int], split: dict[str, dict[str, Any]], script_digest: str) -> dict[str, Any]:
    return {
        "created_at_utc": utc_now(),
        "script_version": SCRIPT_VERSION,
        "script_sha256": script_digest,
        "source": {
            "source_ref": "UCI Machine Learning Repository dataset 327, API data.csv",
            "sha256": source_digest,
            "size_bytes": source_size,
        },
        "label_mode": LABEL_MODE,
        "target_mapping_status": TARGET_MAPPING_STATUS,
        "observed_target_codes": [-1, 1],
        "semantic_class_names": None,
        "split": {
            "strategy": "deterministic random shuffle of sorted exact 30-feature groups; no group is divided",
            "seed": seed,
            "requested_group_ratios": {"train": RATIOS[0], "validation": RATIOS[1], "test": RATIOS[2]},
            "partitions": split,
            "conflicting_groups_preserved": True,
        },
        "audit_counts": audit,
        "note": "Metrics, if any, compare only the opaque raw codes -1 and 1; no phishing/legitimate meaning is assigned.",
    }


def validate_preview_report(
    preview_path: Path,
    source_digest: str,
    source_size: int,
    seed: int,
    audit: dict[str, int],
    split_summary: dict[str, dict[str, Any]],
    script_digest: str,
) -> str:
    preview_path = preview_path.expanduser()
    try:
        preview = json.loads(preview_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise BlockedExecution("Prévisualisation introuvable ou JSON invalide. Relance d'abord --preview-only et ne contourne pas cette vérification.") from exc
    if not isinstance(preview, dict) or not isinstance(preview.get("source"), dict) or not isinstance(preview.get("split"), dict):
        raise BlockedExecution("Le preview ne contient pas la structure attendue. Relance --preview-only et arrête si l'erreur persiste.")
    checks = (
        preview.get("record_type") == "split_preview", 
        preview.get("model_run_status") == "NOT_RUN",
        preview.get("script_sha256") == script_digest,
        preview.get("source", {}).get("sha256") == source_digest,
        preview.get("source", {}).get("size_bytes") == source_size,
        preview.get("split", {}).get("seed") == seed,
        preview.get("split", {}).get("strategy") == "deterministic random shuffle of sorted exact 30-feature groups; no group is divided",
        preview.get("split", {}).get("requested_group_ratios") == {"train": RATIOS[0], "validation": RATIOS[1], "test": RATIOS[2]},
        preview.get("split", {}).get("conflicting_groups_preserved") is True,
        preview.get("split", {}).get("partitions") == split_summary,
        preview.get("audit_counts") == audit,
        preview.get("label_mode") == LABEL_MODE,
        preview.get("target_mapping_status") == TARGET_MAPPING_STATUS,
        preview.get("observed_target_codes") == [-1, 1],
        preview.get("semantic_class_names") is None,
    )
    if not all(checks):
        raise BlockedExecution("Le preview ne correspond pas au CSV, à la graine, aux comptes ou à la version actuelle du script. Arrêt.")
    return sha256_file(preview_path)


def run(args: argparse.Namespace) -> int:
    if np is None:
        raise BlockedExecution("NumPy n'est pas disponible dans l'environnement local. Aucune installation automatique ; demander une autorisation si nécessaire.")
    if args.seed < 0 or args.seed > 2**32 - 1:
        raise BlockedExecution("La graine doit être un entier entre 0 et 2^32-1.")

    csv_path: Path = args.csv.expanduser()
    source_digest = sha256_file(csv_path) if csv_path.is_file() else ""
    source_size = csv_path.stat().st_size if csv_path.is_file() else -1
    script_digest = sha256_file(Path(__file__).resolve())
    _, rows, grouped, audit = load_and_check_csv(csv_path)
    split_summary, arrays = create_group_split(rows, grouped, args.seed)
    summary = make_run_summary(source_digest, source_size, args.seed, audit, split_summary, script_digest)

    if args.preview_only:
        if args.preview_report is not None:
            raise BlockedExecution("--preview-report s'utilise uniquement avec --confirm-split-and-train.")
        output_dir = new_output_directory(args.output_root, "r5_split_preview")
        summary["record_type"] = "split_preview"
        summary["model_run_status"] = "NOT_RUN"
        write_json(output_dir / "split_preview.json", summary)
        print("Prévisualisation de split écrite (agrégats uniquement). Aucun modèle ou score calculé.")
        print(f"Répertoire de sortie local : {output_dir}")
        for name in ("train", "validation", "test"):
            item = split_summary[name]
            print(f"{name}: groupes={item['group_count']} ({item['group_share']:.4%}), lignes={item['row_count']} ({item['row_share']:.4%}), codes={item['raw_code_support']}, groupes conflictuels={item['conflicting_groups']}")
        print("Vérifie les supports et proportions avant de lancer le mode d'entraînement. Les codes restent sémantiquement inconnus.")
        return 0

    # Require the exact, same-version preview to gate training; the explicit flag is the user's local confirmation.
    if args.preview_report is None:
        raise BlockedExecution("Fournis --preview-report avec le split_preview.json revu avant d'entraîner.")
    preview_digest = validate_preview_report(args.preview_report, source_digest, source_size, args.seed, audit, split_summary, script_digest)

    x_train, y_train = arrays["train"]
    x_validation, y_validation = arrays["validation"]
    x_test, y_test = arrays["test"]
    category_maps = fit_category_maps(x_train)
    x_train_encoded, unseen_train = one_hot_encode(x_train, category_maps)
    theta, fit_info = fit_logistic_regression(x_train_encoded, y_train)
    majority_code = majority_raw_code(y_train)

    train_metrics = metrics_for_split(y_train, majority_code, theta, category_maps, x_train)
    validation_metrics = metrics_for_split(y_validation, majority_code, theta, category_maps, x_validation)
    test_metrics = metrics_for_split(y_test, majority_code, theta, category_maps, x_test)
    if unseen_train != 0:
        raise BlockedExecution("Encodage train inattendu. Arrêt.")

    output_dir = new_output_directory(args.output_root, "r5_raw_code_run")
    summary["record_type"] = "local_user_run"
    summary["model_run_status"] = "SUCCEEDED"
    summary["split_preview_validation"] = "PASS — supplied preview matches current CSV hash/size, seed, audit counts, split counts and script SHA-256"
    summary["split_preview_sha256"] = preview_digest
    summary["explicit_confirmation_argument"] = "--confirm-split-and-train"
    summary["environment"] = {"python_version": sys.version.split()[0], "numpy_version": np.__version__}
    summary["model"] = fit_info
    summary["majority_baseline_raw_code"] = majority_code
    summary["evaluation_metrics"] = {
        "train": train_metrics,
        "validation": validation_metrics,
        "test": test_metrics,
    }
    summary["limitations"] = [
        "The mapping of result to phishing/legitimate is UNKNOWN.",
        "All reported labels and metrics refer only to raw codes -1 and 1.",
        "The test partition must not be used to tune or select another model.",
        "This educational dataset does not establish real-world phishing detection performance or production readiness.",
    ]
    write_json(output_dir / "run_report.json", summary)
    model_payload = {
        "artifact_type": "linear_model_parameters",
        "serialization_format": "JSON numeric parameters; no pickle or executable serialization",
        "source_sha256": source_digest,
        "label_mode": LABEL_MODE,
        "target_mapping_status": TARGET_MAPPING_STATUS,
        "internal_code_encoding": {"-1": 0, "1": 1},
        "feature_category_maps_by_zero_based_index": category_maps,
        "intercept_then_weights": [float(v) for v in theta],
        "fit": fit_info,
        "warning": "No semantic mapping to phishing/legitimate is established.",
    }
    write_json(output_dir / "model_parameters.json", model_payload)
    print("Run local terminé ; rapport et paramètres ont été écrits localement.")
    print(f"Répertoire de sortie local : {output_dir}")
    print("Les résultats utilisent exclusivement les codes bruts -1/1 ; aucune signification phishing/légitime n'est assignée.")
    print("Ne retune pas à partir du test set. Partage seulement les agrégats autorisés, sans chemin local ni données ligne par ligne.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="R5 local — métriques de codes bruts uniquement, sans mapping sémantique.")
    parser.add_argument("--csv", type=Path, required=True, help="Chemin local du seul CSV UCI API data.csv autorisé.")
    parser.add_argument("--seed", type=int, required=True, help="Graine à choisir et consigner avant le split ; aucune valeur n'est présélectionnée.")
    parser.add_argument("--output-root", type=Path, default=Path("r5_outputs"), help="Dossier local relatif pour rapports agrégés/artefact JSON.")
    parser.add_argument("--preview-report", type=Path, help="Chemin du split_preview.json issu de la prévisualisation revue (obligatoire en mode entraînement).")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preview-only", action="store_true", help="Contrôler le group-split et écrire les seuls agrégats ; aucun entraînement.")
    mode.add_argument("--confirm-split-and-train", action="store_true", help="Après revue humaine de la prévisualisation, entraîner et évaluer les baselines raw-code-only.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return run(args)
    except BlockedExecution as exc:
        print(f"BLOCKED — {exc}", file=sys.stderr)
        return 2
    except OSError:
        print("BLOCKED — erreur d'accès fichier ou d'écriture ; vérifie localement les permissions et l'espace disque.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
