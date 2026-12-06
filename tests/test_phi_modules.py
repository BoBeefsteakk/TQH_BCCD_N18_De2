"""Kiểm data_prep, models, evaluate (chủ: Phi) trên dữ liệu tổng hợp nhỏ, không cần tệp UCI."""
import numpy as np
import pandas as pd
import pytest

from src import config, data_prep, evaluate, models


def _fake(n=240):
    rng = np.random.default_rng(config.SEED)
    t = pd.date_range("2018-01-01 00:15", periods=n, freq="15min")
    usage = rng.gamma(2.0, 10.0, n)
    return pd.DataFrame({
        "date": t.strftime(config.DATE_FORMAT),
        "Usage_kWh": usage,
        "Lagging_Current_Reactive.Power_kVarh": usage * 0.5 + rng.random(n),
        "Leading_Current_Reactive_Power_kVarh": rng.random(n),
        "CO2(tCO2)": usage * 0.0004,
        "Lagging_Current_Power_Factor": rng.uniform(50, 100, n),
        "Leading_Current_Power_Factor": rng.uniform(90, 100, n),
        "NSM": ((t.hour * 3600) + t.minute * 60).to_numpy(),
        "WeekStatus": "Weekday",
        "Day_of_week": t.day_name().to_numpy(),
        "Load_Type": np.where(usage < 10, "Light_Load", np.where(usage < 25, "Medium_Load", "Maximum_Load")),
    })


def test_clean_keeps_order_and_adds_features():
    raw = _fake()
    out = data_prep.clean(raw)
    assert len(out) == len(raw)
    assert out["date"].is_monotonic_increasing
    assert {"hour", "month", "is_outlier"} <= set(out.columns)


def test_clean_drops_duplicates_and_nonsense():
    raw = _fake()
    bad = raw.iloc[[0]].copy()
    bad["Lagging_Current_Power_Factor"] = 150.0
    out = data_prep.clean(pd.concat([raw, raw.iloc[[5]], bad], ignore_index=True))
    assert len(out) == len(raw)


def test_time_split_is_ordered_and_sized():
    out = data_prep.clean(_fake())
    train, test = data_prep.time_split(out)
    assert len(train) + len(test) == len(out)
    assert abs(len(test) / len(out) - config.TEST_FRACTION) < 0.01
    assert train["date"].max() < test["date"].min()


def test_features_exclude_leaky_and_targets():
    out = data_prep.clean(_fake())
    train, test = data_prep.time_split(out)
    for task in ("cls", "reg"):
        xtr, xte = data_prep.make_features(train, test, task)
        assert list(xtr.columns) == list(xte.columns)
        assert not (set(config.LEAKY_COLS) | {config.TARGET_CLS, config.TARGET_REG}) & set(xtr.columns)


def test_models_cover_config_and_beat_chance():
    out = data_prep.clean(_fake(400))
    train, test = data_prep.time_split(out)
    x_tr, x_te = data_prep.make_features(train, test, "cls")
    clfs = models.train_classifiers(x_tr, train[config.TARGET_CLS])
    assert set(clfs) == set(config.CLASSIFIER_GRID) and len(clfs) >= 3
    regs = models.train_regressors(*data_prep.make_features(train, test, "reg")[:1], train[config.TARGET_REG])
    assert set(regs) == set(config.REGRESSOR_GRID)


def test_tune_rejects_unknown_model():
    out = data_prep.clean(_fake())
    x, _ = data_prep.make_features(out, out, "cls")
    with pytest.raises((ValueError, KeyError)):
        models.tune("khong_ton_tai", x, out[config.TARGET_CLS])


def test_classification_report_table_and_confusions():
    y = ["a", "a", "b", "b", "b", "c"]
    p = ["a", "b", "b", "b", "a", "c"]
    t = evaluate.classification_report_table(y, p, ["a", "b", "c"])
    assert t.loc[t.lop == "c", "f1"].item() == 1.0
    assert t.loc[t.lop == "accuracy", "f1"].item() == pytest.approx(4 / 6)
    c = evaluate.top_confusions(y, p, ["a", "b", "c"])
    assert c.so_luong.iloc[0] == 1 and c.so_luong.sum() == 2


def test_regression_report_perfect_and_offset():
    y = np.array([1.0, 2.0, 3.0])
    assert evaluate.regression_report(y, y) == {"mae": 0.0, "rmse": 0.0, "r2": 1.0}
    r = evaluate.regression_report(y, y + 1)
    assert r["mae"] == pytest.approx(1.0) and r["rmse"] == pytest.approx(1.0)


def test_reg_no_physics_drops_reactive_and_pf():
    out = data_prep.clean(_fake())
    train, test = data_prep.time_split(out)
    xtr, _ = data_prep.make_features(train, test, "reg_no_physics")
    assert not set(config.REG_NO_PHYSICS_COLS) & set(xtr.columns)
    assert "NSM" in xtr.columns


def test_lag_features_look_backward_only():
    out = data_prep.add_lag_features(data_prep.clean(_fake()))
    col = config.LAG_COLS[0]
    assert out[f"{col}_hieu1"].iloc[0] == 0.0
    assert out[f"{col}_tb{config.LAG_WINDOW}"].iloc[0] == out[col].iloc[0]
    assert out[f"{col}_hieu1"].iloc[5] == pytest.approx(out[col].iloc[5] - out[col].iloc[4])
    assert len(data_prep.lag_feature_names()) == 2 * len(config.LAG_COLS)


def test_hour_not_used_as_feature_but_kept_in_data():
    out = data_prep.clean(_fake())
    train, test = data_prep.time_split(out)
    assert "hour" in out.columns
    for task in ("cls", "reg", "reg_no_physics"):
        assert "hour" not in data_prep.make_features(train, test, task)[0].columns


def test_class_share_rows_sum_to_one():
    out = data_prep.clean(_fake(400))
    for by in ("hourbin", "WeekStatus", "Day_of_week"):
        t = data_prep.class_share(out, by)
        assert (t[config.LOAD_CLASSES].sum(axis=1).round(9) == 1.0).all()
        assert t["so_mau"].sum() == len(out)


def test_class_share_by_month_hourbin_rows_sum_to_one():
    out = data_prep.clean(_fake(400))
    t = data_prep.class_share_by_month_hourbin(out)
    assert (t[config.LOAD_CLASSES].sum(axis=1).round(9) == 1.0).all()
    assert t["so_mau"].sum() == len(out)
    assert {"thang", "khung_gio"} <= set(t.columns)


def test_class_share_true_pred_and_confusions_by_group():
    y, p, g = ["a", "a", "b", "b"], ["a", "b", "b", "a"], ["x", "x", "y", "y"]
    t = evaluate.class_share_true_pred(y, p, g, ["a", "b"]).set_index("nhom")
    assert t.loc["x", "that_a"] == 1.0 and t.loc["x", "doan_a"] == pytest.approx(0.5)
    assert t.loc["y", "accuracy"] == pytest.approx(0.5)
    c = evaluate.confusions_by_group(y, p, g)
    assert c.so_luong.sum() == 2 and set(c.nhom) == {"x", "y"}


def test_fold_scores_and_out_of_fold_match_search():
    out = data_prep.clean(_fake(400))
    x, _ = data_prep.make_features(out, out, "cls")
    y = out[config.TARGET_CLS]
    search = models.tune("decision_tree", x, y)
    folds = models.fold_scores(search, x, y, out[config.TIME_COL])
    assert len(folds) == config.CV_FOLDS and folds.so_mau.sum() == len(x)
    assert folds.diem.mean() == pytest.approx(search.best_score_)
    assert len(models.out_of_fold_predict(search, x, y)) == len(x)


def test_assoc_test_transactions_and_rule_recheck():
    import run_all
    from src import assoc
    out = data_prep.clean(_fake(960))
    train, test = data_prep.time_split(out)
    same = run_all._transactions_with_train_cuts(train, train)
    pd.testing.assert_frame_equal(same.sort_index(axis=1), assoc.discretize(train).sort_index(axis=1))
    rules = assoc.mine_rules(assoc.discretize(train))
    back = run_all._rules_on(same, rules)
    np.testing.assert_allclose(back.support_test, rules.support)
    np.testing.assert_allclose(back.confidence_test, rules.confidence)
    assert len(run_all._transactions_with_train_cuts(train, test)) == len(test)


def test_describe_numeric_matches_pandas():
    raw = _fake()
    t = data_prep.describe_numeric(raw).set_index("cot")
    assert "hour" not in t.index and "Usage_kWh" in t.index
    u = raw["Usage_kWh"]
    assert t.loc["Usage_kWh", "trung_binh"] == pytest.approx(u.mean())
    assert t.loc["Usage_kWh", "trung_vi"] == pytest.approx(u.median())
    assert t.loc["NSM", "so_gia_tri_0"] == (raw["NSM"] == 0).sum()
    assert (t["so_mau"] == len(raw)).all()


def test_drop_column_trials_one_row_per_variant_and_model():
    out = data_prep.clean(_fake(400))
    x, _ = data_prep.make_features(out, out, "cls")
    y = out[config.TARGET_CLS]
    t = models.drop_column_trials(x, y, x, y, config.CORR_HIGH_PAIR, lambda a, b: float(np.mean(a == b)))
    assert len(t) == (1 + len(config.CORR_HIGH_PAIR)) * len(config.CLASSIFIER_GRID)
    full = t.loc[t.bien_the == "giu_du", "so_cot"].iloc[0]
    assert (t.loc[t.bien_the != "giu_du", "so_cot"] == full - 1).all()


def test_predictions_table_columns_and_rows():
    t = evaluate.predictions_table(["t1", "t2"], ["a", "b"], {"m1": ["a", "a"], "m2": ["b", "b"]})
    assert list(t.columns) == ["thoi_gian", "that", "doan_m1", "doan_m2"] and len(t) == 2
