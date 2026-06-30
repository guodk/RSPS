#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SIDECAR = ROOT / "inputs" / "core_band_transition_active_face_barrier_l8.sidecar.jsonl"
DEFAULT_CERT = ROOT / "research_outputs" / "exact_matrix_lp_fixed_projection_certificate.json"
EXPECTED_SIDECAR_SHA256 = "07578a015afb06eb6d4607347e102612d44467ea0bbed0c05fe21505dec5cbb8"


def parse_fraction(value: Any) -> F:
    return F(str(value))


def fmt(value: F) -> str:
    value = F(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_index(values: Iterable[Any]) -> tuple[int, ...]:
    return tuple(int(value) for value in values)


def load_fixed_coeffs(path: Path) -> list[tuple[str, tuple[F, ...]]]:
    rows: list[tuple[str, tuple[F, ...]]] = []
    with path.open("r", encoding="utf-8") as handle:
        cut_idx = 0
        for line_no, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("kind") != "face_cut":
                continue
            cut_idx += 1
            coeffs = tuple(parse_fraction(value) for value in row["coeffs_fixed_projection"])
            if len(coeffs) != 6:
                raise SystemExit(f"bad fixed coefficient length on line {line_no}")
            index = parse_index(row["index"])
            name = f"cut{cut_idx}:line{line_no}:{row['source']}:serial{row['serial']}:{row['vertex']}:{index}"
            rows.append((name, coeffs))
    if not rows:
        raise SystemExit(f"no face rows in {path}")
    return rows


def check_candidate(cert: dict[str, Any], sidecar: Path) -> None:
    candidate = cert.get("candidate")
    if not candidate:
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED missing candidate")
    variables = cert["metadata"].get("variables", ["p1", "p2", "p3", "p4", "p5", "t"])
    values_by_name = candidate["variables"]
    values = tuple(parse_fraction(values_by_name[name]) for name in variables)
    if len(values) != 6:
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED expected six fixed-projection variables")
    p_values = values[:5]
    t_value = values[5]

    bounds = cert["metadata"]["bounds"]
    lower = parse_fraction(bounds["lower"])
    max_main = parse_fraction(bounds["max_main_coeff"])
    max_p5 = parse_fraction(bounds["max_p5"])
    if any(value < lower for value in p_values):
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED lower bound")
    if any(value > max_main for value in p_values[:4]):
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED main upper bound")
    if p_values[4] > max_p5:
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED p5 upper bound")
    if t_value < 0:
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED t lower bound")
    if bounds.get("include_t_upper"):
        max_t = parse_fraction(bounds["max_t"])
        if t_value > max_t:
            raise SystemExit("CERTIFICATE_VERIFICATION_FAILED t upper bound")

    face_rows = load_fixed_coeffs(sidecar)
    min_slack: F | None = None
    for name, coeffs in face_rows:
        c0, c1, c2, c3, c4, c5 = coeffs
        slack = c0 + c1 * p_values[0] + c2 * p_values[1] + c3 * p_values[2] + c4 * p_values[3] + c5 * p_values[4] - t_value
        if slack < 0:
            raise SystemExit(f"CERTIFICATE_VERIFICATION_FAILED negative face slack {name} {fmt(slack)}")
        min_slack = slack if min_slack is None else min(min_slack, slack)
    if min_slack is None:
        raise SystemExit("CERTIFICATE_VERIFICATION_FAILED no face rows checked")
    if t_value > 0:
        print(f"VERIFIED_FEASIBLE_MATRIX_CERTIFICATE t_margin={fmt(t_value)} min_face_slack={fmt(min_slack)}")
    else:
        print(f"VERIFIED_NONNEGATIVE_MATRIX_CANDIDATE t_margin={fmt(t_value)} min_face_slack={fmt(min_slack)}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sidecar", type=Path, default=DEFAULT_SIDECAR)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERT)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sidecar = args.sidecar if args.sidecar.is_absolute() else ROOT / args.sidecar
    certificate = args.certificate if args.certificate.is_absolute() else ROOT / args.certificate
    sidecar_sha = sha256_file(sidecar)
    if sidecar_sha != EXPECTED_SIDECAR_SHA256:
        raise SystemExit(f"CERTIFICATE_VERIFICATION_FAILED sidecar sha mismatch {sidecar_sha}")
    cert = json.loads(certificate.read_text(encoding="utf-8"))
    status = cert.get("metadata", {}).get("status")
    if status != "feasible_candidate":
        print(f"NO_FEASIBLE_CERTIFICATE_TO_VERIFY status={status}")
        return
    check_candidate(cert, sidecar)


if __name__ == "__main__":
    main()
