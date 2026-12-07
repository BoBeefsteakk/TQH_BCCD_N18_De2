"""Khối F - phân cụm k-means (chủ: Việt). Task T008.

Hai cách nhìn, cùng dùng k-means (config.SEED, config.N_KMEANS_INIT lần khởi tạo):
- Theo mốc 15 phút: đặc trưng số config.FEATURE_COLS_NUMERIC, chuẩn hóa khớp trên train (docs/CONVENTIONS.md
  mục 6), đối chiếu cụm với Load_Type.
- Theo ngày: mỗi ngày là hồ sơ Usage_kWh của đủ các mốc trong ngày, để xem cụm có tách được hai kiểu lịch phụ tải
  theo giai đoạn trong năm (bảng b_08) hay không.

Cách chọn k (Chương 5 chưa có tài liệu nên ghi rõ): thử k trong [config.KMEANS_K_MIN, config.KMEANS_K_MAX], lấy k có
silhouette lớn nhất; inertia (khuỷu tay) để đối chiếu, không dùng làm luật chọn vì điểm gãy phải nhìn bằng mắt.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

from src import config

CLUSTER_COL = "cum"
DAY_COL = "ngay"
SIZE_COL = "so_mau"


def _kmeans(k: int) -> KMeans:
    return KMeans(n_clusters=k, n_init=config.N_KMEANS_INIT, random_state=config.SEED)


def standardize(x_train: pd.DataFrame, x_test: pd.DataFrame | None = None) -> tuple[pd.DataFrame, pd.DataFrame | None]:
    """Chuẩn hóa (trung bình 0, độ lệch chuẩn 1) khớp chỉ trên train rồi áp sang test; giữ tên cột và chỉ số dòng.

    Phải chuẩn hóa vì NSM lên tới 85.500 còn công suất phản kháng chỉ vài chục: không chuẩn hóa thì khoảng cách
    Euclid của k-means gần như chỉ đo NSM.
    """
    scaler = StandardScaler().fit(x_train)
    train_z = pd.DataFrame(scaler.transform(x_train), columns=x_train.columns, index=x_train.index)
    if x_test is None:
        return train_z, None
    return train_z, pd.DataFrame(scaler.transform(x_test), columns=x_test.columns, index=x_test.index)


def choose_k(x: pd.DataFrame) -> pd.DataFrame:
    """Khuỷu tay và silhouette cho k trong [config.KMEANS_K_MIN, config.KMEANS_K_MAX]; trả bảng (k, inertia, silhouette).

    Silhouette tính trên toàn bộ các dòng (không lấy mẫu con) để không phải thêm thông số cỡ mẫu.
    """
    rows = []
    for k in range(config.KMEANS_K_MIN, config.KMEANS_K_MAX + 1):
        model = _kmeans(k).fit(x)
        rows.append({"k": k, "inertia": model.inertia_, "silhouette": silhouette_score(x, model.labels_)})
    return pd.DataFrame(rows)


def best_k(table: pd.DataFrame) -> int:
    """k có silhouette lớn nhất trong bảng của choose_k (bằng nhau thì lấy k nhỏ hơn)."""
    return int(table.loc[table["silhouette"].idxmax(), "k"])


def fit_clusters(x: pd.DataFrame, k: int) -> np.ndarray:
    """k-means với config.SEED; trả nhãn cụm."""
    return _kmeans(k).fit_predict(x)


def crosstab_with_groups(labels: np.ndarray, groups: pd.Series) -> pd.DataFrame:
    """Số mẫu theo (cụm, nhóm): mỗi cụm một dòng, mỗi giá trị của `groups` một cột, thêm cột tổng số mẫu."""
    table = pd.crosstab(np.asarray(labels), np.asarray(groups))
    table.index.name, table.columns.name = CLUSTER_COL, None
    table[SIZE_COL] = table.sum(axis=1)
    return table.reset_index()


def crosstab_with_load_type(labels: np.ndarray, load_type: pd.Series) -> pd.DataFrame:
    """Đối chiếu cụm với Load_Type.

    Mỗi cụm: số mẫu của từng lớp (thứ tự config.LOAD_CLASSES), tổng, lớp chiếm nhiều nhất và tỉ lệ của nó (độ thuần).
    """
    table = crosstab_with_groups(labels, load_type)
    table = table.reindex(columns=[CLUSTER_COL, *config.LOAD_CLASSES, SIZE_COL], fill_value=0)
    counts = table[config.LOAD_CLASSES]
    table["lop_nhieu_nhat"] = counts.idxmax(axis=1)
    table["ti_le_lop_nhieu_nhat"] = counts.max(axis=1) / table[SIZE_COL]
    return table


def cluster_means(df: pd.DataFrame, labels: np.ndarray, columns: list[str]) -> pd.DataFrame:
    """Trung bình từng cột (đơn vị gốc, chưa chuẩn hóa) theo cụm và số mẫu mỗi cụm: để đặt tên, diễn giải cụm."""
    means = df[columns].groupby(np.asarray(labels)).mean()
    means.index.name = CLUSTER_COL
    means[SIZE_COL] = pd.Series(np.asarray(labels)).value_counts().sort_index().to_numpy()
    return means.reset_index()


def daily_profiles(df: pd.DataFrame, value: str = config.TARGET_REG) -> pd.DataFrame:
    """Hồ sơ theo ngày: mỗi dòng một ngày, mỗi cột một mốc NSM, giá trị là cột `value`.

    Bỏ ngày không đủ mốc (ngày đầu tệp bắt đầu từ 00:15, ngày cuối của một đoạn chia theo thời gian có thể bị cắt dở).
    Không chuẩn hóa từng cột: các cột cùng đơn vị kWh, chuẩn hóa sẽ phóng đại các mốc ban đêm vốn gần như không đổi.
    """
    day = df[config.TIME_COL].dt.normalize().rename(DAY_COL)
    profiles = df.assign(**{DAY_COL: day}).pivot(index=DAY_COL, columns="NSM", values=value)
    profiles.columns.name = None
    return profiles.dropna()


def daily_profile_by_hour(profiles: pd.DataFrame, labels: np.ndarray) -> pd.DataFrame:
    """Hồ sơ trung bình theo giờ của từng cụm ngày: mỗi cụm một dòng, mỗi giờ (0-23) một cột, thêm số ngày."""
    hours = profiles.columns.to_numpy() // 3600  # cùng cách tính cột giờ trong data_prep (NSM là số giây)
    by_hour = profiles.T.groupby(hours).mean().T.groupby(np.asarray(labels)).mean()
    by_hour.index.name = CLUSTER_COL
    by_hour.columns = [str(h) for h in by_hour.columns]
    by_hour[SIZE_COL] = pd.Series(np.asarray(labels)).value_counts().sort_index().to_numpy()
    return by_hour.reset_index()


def analyze(train: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Toàn bộ phân tích khối F trên tập huấn luyện; trả các bảng theo tên mô tả (Phi đặt tên tệp ở config).

    - chon_k / cum_load_type / tam_cum: phân cụm mốc 15 phút trên đặc trưng số đã chuẩn hóa.
    - chon_k_ngay / cum_ngay_theo_thang / ho_so_cum_ngay: phân cụm hồ sơ Usage_kWh của ngày thường (bỏ cuối tuần, vì
      khác biệt ngày thường và cuối tuần đã rõ ở b_07 và sẽ lấn át mọi khác biệt theo giai đoạn).
    """
    x, _ = standardize(train[config.FEATURE_COLS_NUMERIC])
    k_table = choose_k(x)
    labels = fit_clusters(x, best_k(k_table))
    weekdays = train[train["WeekStatus"] == config.CLUSTER_DAY_WEEKSTATUS]
    profiles = daily_profiles(weekdays)
    day_k_table = choose_k(profiles)
    day_labels = fit_clusters(profiles, best_k(day_k_table))
    return {
        "chon_k": k_table,
        "cum_load_type": crosstab_with_load_type(labels, train[config.TARGET_CLS]),
        "tam_cum": cluster_means(train, labels, config.FEATURE_COLS_NUMERIC),
        "chon_k_ngay": day_k_table,
        "cum_ngay_theo_thang": crosstab_with_groups(day_labels, profiles.index.month.rename("thang")),
        "ho_so_cum_ngay": daily_profile_by_hour(profiles, day_labels),
    }
