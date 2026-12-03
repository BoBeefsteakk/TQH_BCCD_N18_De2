"""Khối D - mẫu thường xuyên, luật kết hợp, tương quan (chủ: Việt). Task T005.

Rời rạc hóa bằng tam phân vị nên chỉ được khớp trên tập huấn luyện (docs/CONVENTIONS.md mục 2): truyền
tập train vào `discretize`. Ngưỡng support, confidence, lift lấy từ src/config.py.
"""
from __future__ import annotations

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

from src import config

HOUR_COL = "hour"  # cột giờ do data_prep.clean tạo; chỉ dùng ở đây và cho biểu đồ, không làm đặc trưng mô hình
LEVEL_COLS = {
    "Muc_tieu_thu": config.TARGET_REG,
    # Chỉ dùng hệ số công suất TRỄ: hệ số công suất sớm bằng đúng 100 ở khoảng 72% số dòng train,
    # tam phân vị trùng nhau nên không chia được ba mức.
    "Muc_HSCS_tre": "Lagging_Current_Power_Factor",
}
SEP = "="  # tên mục dạng "<thuộc tính>=<giá trị>", ví dụ "Khung_gio=06-12h"
JOIN = " & "  # nối các mục của vế trái khi xuất bảng


def hour_bin_labels() -> list[str]:
    """Nhãn khung giờ theo config.HOUR_BIN_EDGES, cùng định dạng với data_prep.class_share (ví dụ '06-12h')."""
    edges = list(config.HOUR_BIN_EDGES)
    return [f"{a:02d}-{b:02d}h" for a, b in zip(edges[:-1], edges[1:])]


def discretize(df: pd.DataFrame) -> pd.DataFrame:
    """Rời rạc hóa khung giờ, mức tiêu thụ, mức hệ số công suất; trả bảng giao dịch one-hot (bool).

    Mỗi dòng là một mốc 15 phút, gồm các mục: khung giờ (config.HOUR_BIN_EDGES), mức tiêu thụ `Usage_kWh` và mức
    hệ số công suất trễ (chia theo tam phân vị của chính `df`, nhãn config.DISCRETIZE_LEVELS), loại ngày
    (`WeekStatus`) và nhãn `Load_Type`. Ngưỡng tam phân vị tính trên `df`, nên phải truyền tập train.
    """
    edges = list(config.HOUR_BIN_EDGES)
    items = pd.DataFrame(index=df.index)
    items["Khung_gio"] = pd.cut(df[HOUR_COL], bins=edges, right=False, labels=hour_bin_labels())
    for name, col in LEVEL_COLS.items():
        items[name] = pd.qcut(df[col], q=len(config.DISCRETIZE_LEVELS), labels=list(config.DISCRETIZE_LEVELS))
    items["WeekStatus"] = df["WeekStatus"]
    items[config.TARGET_CLS] = df[config.TARGET_CLS]
    if items.isna().any().any():
        raise ValueError("Có giá trị không rơi vào khung giờ hay mức nào; kiểm HOUR_BIN_EDGES và dữ liệu")
    return pd.get_dummies(items.astype(str), prefix_sep=SEP).astype(bool)


def _itemset_str(itemset: frozenset) -> str:
    return JOIN.join(sorted(itemset))


def mine_rules(transactions: pd.DataFrame, consequent_prefix: str = "Load_Type=") -> pd.DataFrame:
    """Apriori hoặc FP-growth rồi sinh luật có vế phải là Load_Type (support, confidence, lift theo config).

    Dùng Apriori (mlxtend). Giữ luật có vế phải đúng một mục bắt đầu bằng `consequent_prefix`, support
    >= config.MIN_SUPPORT, confidence >= config.MIN_CONFIDENCE, lift >= config.MIN_LIFT. Sắp theo lift giảm dần.
    """
    frequent = apriori(transactions, min_support=config.MIN_SUPPORT, use_colnames=True)
    rules = association_rules(frequent, num_itemsets=len(transactions), metric="confidence",
                              min_threshold=config.MIN_CONFIDENCE)
    single = rules["consequents"].map(len) == 1
    to_target = rules["consequents"].map(lambda s: next(iter(s)).startswith(consequent_prefix))
    rules = rules.loc[single & to_target & (rules["lift"] >= config.MIN_LIFT)]
    out = pd.DataFrame({
        "ve_trai": rules["antecedents"].map(_itemset_str),
        "ve_phai": rules["consequents"].map(_itemset_str),
        "so_muc_ve_trai": rules["antecedents"].map(len),
        "support": rules["support"],
        "confidence": rules["confidence"],
        "lift": rules["lift"],
    })
    # Sắp ổn định để bảng giống nhau trên mọi máy khi hai luật bằng lift
    return out.sort_values(["lift", "confidence", "ve_trai"], ascending=[False, False, True],
                           kind="stable", ignore_index=True)


def correlation_columns(df: pd.DataFrame) -> list[str]:
    """Các cột số dùng cho bảng tương quan: mọi cột số trừ cột cờ (bool) và cột tháng (không phải đại lượng đo)."""
    return [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])
            and not pd.api.types.is_bool_dtype(df[c]) and c != "month"]


def correlation_table(df: pd.DataFrame) -> pd.DataFrame:
    """Bảng tương quan giữa các thuộc tính số; đánh dấu cặp trùng thông tin.

    Trả mỗi cặp thuộc tính một dòng với hệ số Pearson (quan hệ tuyến tính) và Spearman (quan hệ đơn điệu, kể cả
    phi tuyến), sắp theo |Pearson| giảm dần. Cặp có |hệ số| gần 1 là trùng thông tin.
    Ngưỡng để tự đánh dấu "trùng" chưa có trong config (đã báo Phi ở T005), nên chưa có cột cờ.
    """
    cols = correlation_columns(df)
    pearson = df[cols].corr(method="pearson")
    spearman = df[cols].corr(method="spearman")
    rows = [{"thuoc_tinh_1": a, "thuoc_tinh_2": b, "pearson": pearson.loc[a, b], "spearman": spearman.loc[a, b]}
            for i, a in enumerate(cols) for b in cols[i + 1:]]
    out = pd.DataFrame(rows)
    order = out["pearson"].abs().sort_values(ascending=False, kind="stable").index
    return out.loc[order].reset_index(drop=True)
