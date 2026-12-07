"""Kiểm src/clustering.py (chủ: Việt, T008) trên dữ liệu tổng hợp nhỏ, không cần tệp UCI."""
import numpy as np
import pandas as pd

from src import clustering, config


def _blobs(n=90):
    """Ba đám điểm tách rõ, mỗi đám một lớp Load_Type."""
    rng = np.random.default_rng(config.SEED)
    centers = np.array([[0, 0], [10, 0], [0, 10]])
    group = np.repeat(np.arange(3), n // 3)
    x = pd.DataFrame(centers[group] + rng.normal(scale=0.5, size=(len(group), 2)), columns=["a", "b"])
    return x, pd.Series(np.array(config.LOAD_CLASSES)[group])


def _days(n_days=6):
    """Dữ liệu 15 phút bắt đầu 00:15 như tệp UCI; ngày lẻ tiêu thụ gấp đôi ngày chẵn."""
    time = pd.date_range("2018-01-01 00:15", periods=n_days * 96, freq="15min")
    nsm = (time - time.normalize()).total_seconds().astype(int)
    level = np.where(time.normalize().day % 2 == 1, 2.0, 1.0)
    return pd.DataFrame({config.TIME_COL: time, "NSM": nsm, config.TARGET_REG: level * (1 + nsm / 86400)})


def test_choose_k_covers_range_and_finds_three_blobs():
    x, _ = _blobs()
    table = clustering.choose_k(x)
    assert list(table.columns) == ["k", "inertia", "silhouette"]
    assert table["k"].tolist() == list(range(config.KMEANS_K_MIN, config.KMEANS_K_MAX + 1))
    assert table["inertia"].is_monotonic_decreasing
    assert clustering.best_k(table) == 3


def test_fit_clusters_is_reproducible_and_matches_load_type():
    x, y = _blobs()
    labels = clustering.fit_clusters(x, 3)
    np.testing.assert_array_equal(labels, clustering.fit_clusters(x, 3))
    table = clustering.crosstab_with_load_type(labels, y)
    assert list(table.columns[1:4]) == config.LOAD_CLASSES
    assert table["so_mau"].sum() == len(x)
    assert (table["ti_le_lop_nhieu_nhat"] == 1.0).all()
    assert set(table["lop_nhieu_nhat"]) == set(config.LOAD_CLASSES)


def test_standardize_fits_on_train_only():
    x, _ = _blobs()
    train_z, test_z = clustering.standardize(x.iloc[:60], x.iloc[60:])
    np.testing.assert_allclose(train_z.mean().to_numpy(), 0, atol=1e-9)
    assert not np.allclose(test_z.mean().to_numpy(), 0)
    assert list(test_z.index) == list(x.index[60:])


def test_cluster_means_in_original_units():
    x, _ = _blobs()
    labels = clustering.fit_clusters(x, 3)
    means = clustering.cluster_means(x, labels, ["a", "b"])
    assert means["so_mau"].tolist() == [30, 30, 30]
    assert sorted(means["a"].round().tolist()) == [0, 0, 10]


def test_daily_profiles_drop_incomplete_days_and_split_levels():
    df = _days()
    profiles = clustering.daily_profiles(df)
    # Ngày đầu thiếu 00:00, ngày cuối chỉ còn mốc 00:00: cả hai bị bỏ
    assert profiles.shape == (5, 96)
    labels = clustering.fit_clusters(profiles, 2)
    odd = profiles.index.day % 2 == 1
    assert len(set(labels[odd])) == 1 and len(set(labels[~odd])) == 1 and labels[odd][0] != labels[~odd][0]
    by_hour = clustering.daily_profile_by_hour(profiles, labels)
    assert [str(h) for h in range(24)] == list(by_hour.columns[1:25])
    assert by_hour["so_mau"].sum() == len(profiles)


def test_every_analyze_table_has_a_configured_file_name():
    keys = {"chon_k", "cum_load_type", "tam_cum", "chon_k_ngay", "cum_ngay_theo_thang", "ho_so_cum_ngay"}
    assert set(config.TBL_CLUSTER) == keys
    assert len(set(config.TBL_CLUSTER.values())) == len(keys)
