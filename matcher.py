
import re
import pandas as pd
from rapidfuzz import fuzz

def normalize_title(title):
    title = str(title).lower()
    return title


def extract_specs(title):
    text = normalize_title(title)

    specs = {}

    # Important product specifications
    patterns = {
        "storage": r"\b\d+\s*(?:gb|tb)\b",
        "model": r"\b[a-z]{1,5}[- ]?\d{2,5}[a-z0-9]*\b"
    }

    for key, pattern in patterns.items():
        values = set(re.findall(pattern, text))
        specs[key] = values

    return specs


def compare_products(title1, title2):
    a = normalize_title(title1)
    b = normalize_title(title2)

    if not a or not b:
        return 0

    specs_a = extract_specs(a)
    specs_b = extract_specs(b)

    for key in ["storage", "model"]:
        if specs_a[key] and specs_b[key]:
            if specs_a[key] != specs_b[key]:
                return 0

    score = fuzz.token_sort_ratio(a, b)

    return round(score, 2)


def find_duplicates(df, title_column, threshold=90):
    df = df.copy().reset_index(drop=True)

    titles = df[title_column].fillna("").astype(str).tolist()

    scores = {}

    for i in range(len(titles)):
        for j in range(i + 1, len(titles)):
            scores[(i, j)] = compare_products(
                titles[i], titles[j]
            )

    groups = []

    for i in range(len(titles)):
        placed = False

        for group in groups:
            group_scores = [
                scores[(min(i, member), max(i, member))]
                for member in group
            ]

            if all(score >= threshold for score in group_scores):
                group.append(i)
                placed = True
                break

        if not placed:
            groups.append([i])

    group_ids = [""] * len(titles)
    confidence = [""] * len(titles)

    for number, group in enumerate(groups, start=1):
        group_id = f"GROUP_{number:03d}"

        if len(group) > 1:
            pair_scores = [
                scores[(min(a, b), max(a, b))]
                for position, a in enumerate(group)
                for b in group[position + 1:]
            ]

            group_confidence = round(
                sum(pair_scores) / len(pair_scores), 2
            )
        else:
            group_confidence = "Not applicable"

        for index in group:
            group_ids[index] = group_id
            confidence[index] = group_confidence

    df["group_id"] = group_ids
    df["group_size"] = df["group_id"].map(
        df["group_id"].value_counts()
    )
    df["confidence_score"] = confidence

    df["is_duplicate"] = df["group_size"] > 1

    distinct_products = len(groups)

    duplicate_groups = sum(
        1 for group in groups if len(group) > 1
    )

    duplicate_confidences = [
        float(confidence[group[0]])
        for group in groups if len(group) > 1
    ]

    average_confidence = (
        round(sum(duplicate_confidences) /
              len(duplicate_confidences), 2)
        if duplicate_confidences else 0
    )

    summary = {
        "total_listings": len(df),
        "distinct_products": distinct_products,
        "duplicate_groups": duplicate_groups,
        "average_confidence": average_confidence
    }

    return df, summary
