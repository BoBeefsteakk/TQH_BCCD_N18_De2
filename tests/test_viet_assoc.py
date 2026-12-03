"""Kiểm src/assoc.py (chủ: Việt, T005) trên dữ liệu tổng hợp nhỏ, không cần tệp UCI."""
import numpy as np
import pandas as pd

from src import assoc, config


def _fake(n=960):
    """Dữ liệu giả có một luật cài sẵn: khung giờ đầu tiên (đêm) luôn là Light_Load."""
    rng = np.random.default_rng(config.SEED)
    hour = np.tile(np.repeat(np.arange(24), 4), n // 96)
    night = hour < config.HOUR_BIN_EDGES[1]
    load = np.where(night, "Light_Load", rng.choice(config.LOAD_CLASSES, size=len(hour)))
    usage = rng.uniform(2, 150, len(hour))
    return pd.DataFrame({
        "Usage_kWh": usage,
        "CO2(tCO2)": usage * 0.0005,  # trùng thông tin với Usage_kWh, như dữ liệu thật
        "Lagging_Current_Power_Factor": rng.uniform(40, 100, len(hour)),
        "NSM": hour * 3600,
        "hour": hour,
        "month": rng.integers(1, 13, len(hour)),
        "is_outlier": rng.integers(0, 2, len(hour)).astype(bool),
        "WeekStatus": rng.choice(["Weekday", "Weekend"], size=len(hour)),
        config.TARGET_CLS: load,
    })


def test_discretize_one_item_per_attribute():
    df = _fake()
    t = assoc.discretize(df)
    assert len(t) == len(df) and (t.dtypes == bool).all()
    groups = {c.split(assoc.SEP)[0] for c in t.columns}
    assert groups == {"Khung_gio", *assoc.LEVEL_COLS, "WeekStatus", config.TARGET_CLS}
    for g in groups:
        cols = [c for c in t.columns if c.startswith(g + assoc.SEP)]
        assert (t[cols].sum(axis=1) == 1).all(), f"{g}: mỗi dòng phải có đúng một mục"


def test_discretize_uses_config_bins_and_tertiles():
    t = assoc.discretize(_fake())
    hour_items = sorted(c for c in t.columns if c.startswith("Khung_gio" + assoc.SEP))
    assert len(hour_items) == len(config.HOUR_BIN_EDGES) - 1
    for name in assoc.LEVEL_COLS:
        share = t[[f"{name}{assoc.SEP}{lv}" for lv in config.DISCRETIZE_LEVELS]].mean()
        np.testing.assert_allclose(share, 1 / len(config.DISCRETIZE_LEVELS), atol=0.01)


def test_mine_rules_finds_planted_rule_and_respects_thresholds():
    rules = assoc.mine_rules(assoc.discretize(_fake()), "Load_Type=")
    assert list(rules.columns) == ["ve_trai", "ve_phai", "so_muc_ve_trai", "support", "confidence", "lift"]
    assert rules["ve_phai"].str.startswith("Load_Type=").all()
    assert not rules["ve_trai"].str.contains("Load_Type=").any()
    assert (rules["support"] >= config.MIN_SUPPORT).all()
    assert (rules["confidence"] >= config.MIN_CONFIDENCE).all()
    assert (rules["lift"] >= config.MIN_LIFT).all()
    assert rules["lift"].is_monotonic_decreasing
    night = f"Khung_gio{assoc.SEP}{assoc.hour_bin_labels()[0]}"
    planted = rules[(rules["ve_trai"] == night) & (rules["ve_phai"] == "Load_Type=Light_Load")]
    assert len(planted) == 1 and planted["confidence"].iloc[0] == 1.0


def test_mine_rules_is_reproducible():
    t = assoc.discretize(_fake())
    pd.testing.assert_frame_equal(assoc.mine_rules(t), assoc.mine_rules(t))


def test_correlation_table_ranks_duplicate_pairs_first():
    df = _fake()
    table = assoc.correlation_table(df)
    cols = assoc.correlation_columns(df)
    assert "month" not in cols and "is_outlier" not in cols
    assert len(table) == len(cols) * (len(cols) - 1) // 2
    top = {frozenset(p) for p in table[["thuoc_tinh_1", "thuoc_tinh_2"]].head(2).itertuples(index=False)}
    assert top == {frozenset({"Usage_kWh", "CO2(tCO2)"}), frozenset({"NSM", "hour"})}
    assert table["pearson"].abs().is_monotonic_decreasing
