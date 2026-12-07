"""Kiểm src/reduce.py (chủ: Việt, T006) trên dữ liệu tổng hợp nhỏ, không cần tệp UCI."""
import numpy as np
import pandas as pd

from src import config, reduce


def _fake(n=400):
    rng = np.random.default_rng(config.SEED)
    signal = rng.normal(size=n)
    x = pd.DataFrame({
        "tin_hieu": signal,
        "nhieu": rng.normal(size=n),
        "lon": rng.uniform(0, 85500, n),  # thang đo lớn như NSM
        "one_hot": rng.integers(0, 2, n).astype(float),
    })
    y_cls = pd.Series(np.where(signal > 0, "Medium_Load", "Light_Load"))
    y_reg = pd.Series(3 * signal + rng.normal(scale=0.1, size=n))
    return x, y_cls, y_reg


def test_pca_keeps_variance_and_shapes():
    x, _, _ = _fake()
    x_train, x_test = x.iloc[:300], x.iloc[300:]
    train_z, test_z, model = reduce.pca_reduce(x_train, x_test)
    assert train_z.shape[0] == len(x_train) and test_z.shape[0] == len(x_test)
    assert train_z.shape[1] == test_z.shape[1] <= x.shape[1]
    assert reduce.pca_summary(model)["ti_le_luy_ke"].iloc[-1] >= config.PCA_VARIANCE


def test_pca_fits_on_train_only():
    x, _, _ = _fake()
    x_train, x_test = x.iloc[:300], x.iloc[300:]
    _, _, model = reduce.pca_reduce(x_train, x_test)
    np.testing.assert_allclose(model.named_steps["scale"].mean_, x_train.mean().to_numpy())


def test_rank_features_puts_signal_first():
    x, y_cls, y_reg = _fake()
    for y in (y_cls, y_reg):
        table = reduce.rank_features(x, y)
        assert list(table.columns) == ["feature", "score"]
        assert set(table["feature"]) == set(x.columns)
        assert table["feature"].iloc[0] == "tin_hieu"
        assert table["score"].is_monotonic_decreasing


def test_rank_features_is_reproducible():
    x, y_cls, _ = _fake()
    pd.testing.assert_frame_equal(reduce.rank_features(x, y_cls), reduce.rank_features(x, y_cls))


def _fake_frame(n=200):
    """Bảng có đủ cột mà data_prep.make_features cần; Load_Type và Usage_kWh phụ thuộc NSM."""
    rng = np.random.default_rng(config.SEED)
    nsm = rng.integers(0, 96, n) * 900
    df = pd.DataFrame({c: rng.uniform(0, 100, n) for c in config.FEATURE_COLS_NUMERIC})
    df["NSM"] = nsm
    df["WeekStatus"] = rng.choice(["Weekday", "Weekend"], n)
    df["Day_of_week"] = rng.choice(["Monday", "Sunday"], n)
    df[config.TARGET_CLS] = np.array(config.LOAD_CLASSES)[nsm * len(config.LOAD_CLASSES) // (96 * 900)]
    df[config.TARGET_REG] = nsm / 900 + rng.normal(size=n)
    return df


def test_compare_with_reduction_table_shape():
    df = _fake_frame()
    train, test = df.iloc[:150], df.iloc[150:]
    table = reduce.compare_with_reduction(train, test)
    n_cls, n_reg = len(config.CLASSIFIER_GRID), len(config.REGRESSOR_GRID)
    assert len(table) == 2 * (n_cls + n_reg)
    assert set(table["dau_vao"]) == {reduce.INPUT_RAW, reduce.INPUT_PCA}
    cls, reg = table[table["bai_toan"] == "cls"], table[table["bai_toan"] == "reg"]
    assert cls[["f1_macro_cv", "f1_macro", "accuracy"]].notna().all().all()
    assert cls[["rmse", "mae", "r2"]].isna().all().all()
    assert reg[["rmse_cv", "mae", "rmse", "r2"]].notna().all().all()
    raw, pca = table[table["dau_vao"] == reduce.INPUT_RAW], table[table["dau_vao"] == reduce.INPUT_PCA]
    assert (pca["so_cot"].to_numpy() <= raw["so_cot"].to_numpy()).all()
