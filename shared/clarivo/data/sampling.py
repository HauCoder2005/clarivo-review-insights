"""Chọn review để gắn nhãn: phân tầng theo số sao, thương hiệu, năm."""

from __future__ import annotations

import pandas as pd

from clarivo.config import SEED


def stratified_sample(
    df: pd.DataFrame,
    n: int,
    strata: tuple[str, ...] = ("rating", "brand", "year"),
    seed: int = SEED,
) -> pd.DataFrame:
    """Lấy n dòng, chia đều nhất có thể giữa các nhóm (thay vì tỉ lệ thuận), để nhóm ít (1-2 sao) không bị lấn át.

    Nếu tổng số dòng < n thì trả về toàn bộ.
    """
    if len(df) <= n:
        return df.sample(frac=1, random_state=seed).reset_index(drop=True)
    shuffled = df.sample(frac=1, random_state=seed)
    n_groups = shuffled.groupby(list(strata), dropna=False).ngroups
    quota = max(1, n // n_groups)
    picked = shuffled.groupby(list(strata), dropna=False).head(quota)
    if len(picked) < n:
        rest = shuffled.drop(index=picked.index)
        picked = pd.concat([picked, rest.head(n - len(picked))])
    return picked.sample(n=n, random_state=seed).reset_index(drop=True)


def split_overlap(df: pd.DataFrame, n_overlap: int = 200, seed: int = SEED) -> pd.DataFrame:
    """Thêm cột `assignee`: n_overlap câu chung (both) để đo đồng thuận, phần còn lại chia đôi A/B."""
    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)
    df["assignee"] = "both"
    rest = df.index[n_overlap:]
    df.loc[rest[::2], "assignee"] = "member-a"
    df.loc[rest[1::2], "assignee"] = "member-b"
    return df
