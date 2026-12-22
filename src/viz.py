"""Khối C - trực quan hóa (chủ: Huấn). Task T004 (khám phá), T009 (kết quả mô hình).

Mỗi hàm lưu hình vào config.FIG_DIR theo tên quy ước ở docs/CONVENTIONS.md và trả đường dẫn tệp.
Mỗi biểu đồ có tiêu đề, nhãn trục, đơn vị. Chỉ dùng Matplotlib, NumPy, Pandas (TEAM.md mục 9).
"""
from __future__ import annotations

from pathlib import Path
import re
import textwrap

from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import Patch
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score

from src import config

DPI = 150
WEEKDAY_ORDER = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEKDAY_LABELS_VI = ["Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7", "CN"]

LOAD_COLORS = {
    "Light_Load": "#2b83ba",
    "Medium_Load": "#fdae61",
    "Maximum_Load": "#d7191c",
}
LOAD_LABELS_VI = {
    "Light_Load": "Light_Load (Nhẹ)",
    "Medium_Load": "Medium_Load (Trung bình)",
    "Maximum_Load": "Maximum_Load (Cực đại)",
}
MODEL_LABELS_VI = {
    "decision_tree": "Cây quyết định (Decision Tree)",
    "knn": "k láng giềng gần nhất (k-NN)",
    "logistic_regression": "Hồi quy logistic (Logistic Regression)",
}
FEATURE_LABELS_VI = {
    "NSM": "Số giây từ nửa đêm (NSM)",
    "Lagging_Current_Reactive.Power_kVarh": "Công suất phản kháng trễ (kVarh)",
    "Leading_Current_Reactive_Power_kVarh": "Công suất phản kháng sớm (kVarh)",
    "Lagging_Current_Power_Factor": "Hệ số công suất trễ (%)",
    "Leading_Current_Power_Factor": "Hệ số công suất sớm (%)",
    "WeekStatus_Weekday": "Loại ngày: Ngày thường",
    "WeekStatus_Weekend": "Loại ngày: Cuối tuần",
    "Day_of_week_Monday": "Thứ trong tuần: Thứ 2",
    "Day_of_week_Tuesday": "Thứ trong tuần: Thứ 3",
    "Day_of_week_Wednesday": "Thứ trong tuần: Thứ 4",
    "Day_of_week_Thursday": "Thứ trong tuần: Thứ 5",
    "Day_of_week_Friday": "Thứ trong tuần: Thứ 6",
    "Day_of_week_Saturday": "Thứ trong tuần: Thứ 7",
    "Day_of_week_Sunday": "Thứ trong tuần: Chủ nhật",
}
FALLBACK_COLORS = ["#2b83ba", "#fdae61", "#d7191c", "#1b9e77", "#7570b3", "#e7298a", "#66a61e"]

# (nhãn đầy đủ trên trục, nhãn ngắn trên ma trận tương quan, đơn vị)
COLUMN_META: dict[str, tuple[str, str, str]] = {
    "Usage_kWh": ("Điện năng tiêu thụ Usage_kWh", "Usage_kWh\n(kWh)", "kWh"),
    "Lagging_Current_Reactive.Power_kVarh": (
        "Công suất phản kháng trễ",
        "CS PK trễ\n(kVarh)",
        "kVarh",
    ),
    "Leading_Current_Reactive_Power_kVarh": (
        "Công suất phản kháng sớm",
        "CS PK sớm\n(kVarh)",
        "kVarh",
    ),
    "CO2(tCO2)": ("Lượng phát thải CO2", "CO2\n(tCO2)", "tCO2"),
    "Lagging_Current_Power_Factor": ("Hệ số công suất trễ", "HSCS trễ\n(%)", "%"),
    "Leading_Current_Power_Factor": ("Hệ số công suất sớm", "HSCS sớm\n(%)", "%"),
    "NSM": ("Số giây từ nửa đêm NSM", "NSM\n(giây)", "giây"),
    "hour": ("Giờ trong ngày", "Giờ\n(h)", "giờ"),
    "month": ("Tháng trong năm", "Tháng", "tháng"),
    "WeekStatus": ("Loại ngày", "WeekStatus", ""),
    "Day_of_week": ("Thứ trong tuần", "Thứ", ""),
    "Load_Type": ("Chế độ phụ tải", "Load_Type", ""),
}


def _slug(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def _axis_label(col: str) -> str:
    if col in COLUMN_META:
        label, _, unit = COLUMN_META[col]
        return f"{label} ({unit})" if unit else label
    return col


def _short_label(col: str) -> str:
    if col in COLUMN_META:
        return COLUMN_META[col][1]
    return col


def _unit(col: str) -> str:
    return COLUMN_META[col][2] if col in COLUMN_META else ""


def _save_fig(fig: Figure, filename: str) -> Path:
    config.FIG_DIR.mkdir(parents=True, exist_ok=True)
    out = config.FIG_DIR / filename
    FigureCanvasAgg(fig)
    fig.savefig(out, dpi=DPI, bbox_inches="tight", facecolor="white")
    return out


def _ensure_hour(df: pd.DataFrame) -> pd.Series:
    if "hour" in df.columns:
        return df["hour"].astype(int)
    if config.TIME_COL in df.columns:
        dt = pd.to_datetime(df[config.TIME_COL], format=config.DATE_FORMAT, errors="coerce")
        if not dt.isna().all():
            return dt.dt.hour.astype(int)
    if "NSM" in df.columns:
        return (df["NSM"] // 3600).astype(int)
    raise ValueError("Cần cột 'hour', 'date' hoặc 'NSM' để vẽ bản đồ nhiệt theo giờ")


def _ordered_groups(series: pd.Series, col_name: str) -> list:
    present = list(pd.unique(series.dropna()))
    if col_name == config.TARGET_CLS:
        ordered = [g for g in config.LOAD_CLASSES if g in present]
        return ordered + [g for g in present if g not in ordered]
    if col_name == "Day_of_week":
        ordered = [g for g in WEEKDAY_ORDER if g in present]
        return ordered + [g for g in present if g not in ordered]
    return sorted(present, key=str)


def _group_display(val: object, col_name: str) -> str:
    text = str(val)
    if col_name == config.TARGET_CLS and text in LOAD_LABELS_VI:
        return LOAD_LABELS_VI[text]
    if col_name == "Day_of_week" and text in WEEKDAY_ORDER:
        return WEEKDAY_LABELS_VI[WEEKDAY_ORDER.index(text)]
    return text


def _group_color(val: object, idx: int) -> str:
    text = str(val)
    if text in LOAD_COLORS:
        return LOAD_COLORS[text]
    return FALLBACK_COLORS[idx % len(FALLBACK_COLORS)]


def _dist_filename(column: str, by: str | None) -> str:
    if column == config.TARGET_REG and by == config.TARGET_CLS:
        return "c_01_phan_bo_usage_kwh_theo_load_type.png"
    if column == config.TARGET_REG and by == "Day_of_week":
        return "c_02_phan_bo_usage_kwh_theo_thu.png"
    if by is None:
        return f"c_phan_bo_{_slug(column)}.png"
    return f"c_phan_bo_{_slug(column)}_theo_{_slug(by)}.png"


def _scatter_filename(x: str, y: str, hue: str | None) -> str:
    if x == "Lagging_Current_Reactive.Power_kVarh" and y == config.TARGET_REG:
        return "c_04_tan_xa_phan_khang_tre_dien_nang.png"
    if x == "Leading_Current_Reactive_Power_kVarh" and y == config.TARGET_REG:
        return "c_05_tan_xa_phan_khang_som_dien_nang.png"
    base = f"c_tan_xa_{_slug(x)}_{_slug(y)}"
    return f"{base}_theo_{_slug(hue)}.png" if hue else f"{base}.png"


def plot_distribution(df: pd.DataFrame, column: str, by: str | None = None) -> Path:
    """Phân bố một cột số, tùy chọn so sánh theo nhóm (ví dụ Usage_kWh theo Load_Type hoặc Day_of_week)."""
    if column not in df.columns:
        raise ValueError(f"Không thấy cột '{column}' trong dữ liệu")
    if by is not None and by not in df.columns:
        raise ValueError(f"Không thấy cột nhóm '{by}' trong dữ liệu")

    vals = df[column].dropna()
    x_lbl = _axis_label(column)
    unit = _unit(column)

    if by is None:
        fig = Figure(figsize=(9, 5))
        ax = fig.add_subplot(1, 1, 1)
        ax.hist(vals, bins=40, color="#2b83ba", edgecolor="white", alpha=0.85)
        mean_v, med_v = float(vals.mean()), float(vals.median())
        ax.axvline(mean_v, color="#d7191c", linestyle="--", linewidth=1.6,
                   label=f"Trung bình: {mean_v:.2f} {unit}".strip())
        ax.axvline(med_v, color="#1b9e77", linestyle="-", linewidth=1.6,
                   label=f"Trung vị: {med_v:.2f} {unit}".strip())
        ax.set_title(f"Phân bố {COLUMN_META.get(column, (column, column, ''))[0]}", fontsize=12, fontweight="bold")
        ax.set_xlabel(x_lbl)
        ax.set_ylabel("Số bản ghi (mốc 15 phút)")
        ax.grid(axis="y", alpha=0.3)
        ax.legend()
        fig.tight_layout()
        return _save_fig(fig, _dist_filename(column, by))

    groups = _ordered_groups(df[by], by)
    grouped_vals = [df.loc[df[by] == g, column].dropna().to_numpy() for g in groups]
    labels = [_group_display(g, by) for g in groups]
    colors = [_group_color(g, i) for i, g in enumerate(groups)]

    if len(groups) <= 4:
        fig = Figure(figsize=(8.8, 4.4))
        ax1 = fig.add_subplot(1, 2, 1)
        ax2 = fig.add_subplot(1, 2, 2)

        lo, hi = float(vals.min()), float(vals.max())
        bins = np.linspace(lo, hi if hi > lo else lo + 1.0, 36)
        for arr, lbl, col in zip(grouped_vals, labels, colors):
            ax1.hist(arr, bins=bins, alpha=0.55, color=col, edgecolor="white", linewidth=0.5, label=lbl)
        ax1.set_title("Biểu đồ tần suất (Histogram)", fontsize=11)
        ax1.set_xlabel(x_lbl)
        ax1.set_ylabel("Số bản ghi (mốc 15 phút)")
        ax1.grid(axis="y", alpha=0.3)
        ax1.legend(frameon=True, fontsize=9)

        bp = ax2.boxplot(grouped_vals, tick_labels=[s.replace(" (", "\n(") for s in labels], patch_artist=True, showmeans=True,
                         meanprops={"marker": "o", "markerfacecolor": "white", "markeredgecolor": "black",
                                    "markersize": 5},
                         medianprops={"color": "#222222", "linewidth": 1.6},
                         flierprops={"marker": ".", "markersize": 3, "alpha": 0.35})
        for patch, col in zip(bp["boxes"], colors):
            patch.set_facecolor(col)
            patch.set_alpha(0.75)
        ax2.set_title("Biểu đồ hộp (Boxplot) theo nhóm", fontsize=11)
        ax2.set_xlabel(_axis_label(by))
        ax2.set_ylabel(x_lbl)
        ax2.grid(axis="y", alpha=0.3)

        fig.suptitle(
            f"Phân bố {COLUMN_META.get(column, (column, column, ''))[0]} theo {COLUMN_META.get(by, (by, by, ''))[0]}",
            fontsize=13, fontweight="bold",
        )
        fig.tight_layout(rect=(0, 0, 1, 0.94))
        return _save_fig(fig, _dist_filename(column, by))

    fig = Figure(figsize=(10.5, 5.4))
    ax = fig.add_subplot(1, 1, 1)
    bp = ax.boxplot(grouped_vals, tick_labels=labels, patch_artist=True, showmeans=True,
                    meanprops={"marker": "o", "markerfacecolor": "white", "markeredgecolor": "#d7191c",
                               "markersize": 6},
                    medianprops={"color": "#111111", "linewidth": 1.6},
                    flierprops={"marker": ".", "markersize": 3, "alpha": 0.3})
    for idx, patch in enumerate(bp["boxes"]):
        is_weekend = str(groups[idx]) in ("Saturday", "Sunday")
        patch.set_facecolor("#fdae61" if is_weekend else "#2b83ba")
        patch.set_alpha(0.78)
    means = [float(np.mean(arr)) if len(arr) else np.nan for arr in grouped_vals]
    (mean_line,) = ax.plot(range(1, len(groups) + 1), means, color="#d7191c", linewidth=1.6, linestyle="--",
                           label="Đường trung bình")
    ax.set_title(
        f"So sánh {COLUMN_META.get(column, (column, column, ''))[0]} theo {COLUMN_META.get(by, (by, by, ''))[0]}",
        fontsize=12.5, fontweight="bold",
    )
    ax.set_xlabel(_axis_label(by))
    ax.set_ylabel(x_lbl)
    ax.grid(axis="y", alpha=0.3)
    handles = [
        Patch(facecolor="#2b83ba", alpha=0.78, edgecolor="#333333", label="Ngày thường (T2–T6)"),
        Patch(facecolor="#fdae61", alpha=0.78, edgecolor="#333333", label="Cuối tuần (T7–CN)"),
        mean_line,
    ]
    ax.legend(handles=handles if by == "Day_of_week" else [mean_line], loc="upper right", frameon=True)
    fig.tight_layout()
    return _save_fig(fig, _dist_filename(column, by))


def plot_heatmap_hour_weekday(df: pd.DataFrame) -> Path:
    """Bản đồ nhiệt giờ x thứ: điện năng trung bình (kWh) và tỉ lệ ba chế độ Load_Type (%)."""
    if "Day_of_week" not in df.columns:
        raise ValueError("Thiếu cột 'Day_of_week' trong dữ liệu")
    work = df.copy()
    work["_hour"] = _ensure_hour(work)

    hours = list(range(24))
    usage_piv = (
        work.pivot_table(index="Day_of_week", columns="_hour", values=config.TARGET_REG, aggfunc="mean")
        .reindex(index=WEEKDAY_ORDER, columns=hours)
    )

    has_cls = config.TARGET_CLS in work.columns
    if has_cls:
        fig = Figure(figsize=(8.8, 6.8))
        axes = [fig.add_subplot(2, 2, i) for i in range(1, 5)]
    else:
        fig = Figure(figsize=(11, 4.8))
        axes = [fig.add_subplot(1, 1, 1)]

    im0 = axes[0].imshow(usage_piv.to_numpy(dtype=float), aspect="auto", cmap="YlOrRd")
    axes[0].set_title("Điện năng tiêu thụ trung bình (kWh)", fontsize=11, fontweight="bold")
    cbar0 = fig.colorbar(im0, ax=axes[0], pad=0.02)
    cbar0.set_label("Điện năng TB (kWh)")

    if has_cls:
        cmaps = {"Light_Load": "Blues", "Medium_Load": "Oranges", "Maximum_Load": "Reds"}
        for ax, cls in zip(axes[1:], config.LOAD_CLASSES):
            share_piv = (
                work.assign(_flag=(work[config.TARGET_CLS] == cls).astype(float) * 100.0)
                .pivot_table(index="Day_of_week", columns="_hour", values="_flag", aggfunc="mean")
                .reindex(index=WEEKDAY_ORDER, columns=hours)
            )
            im = ax.imshow(share_piv.to_numpy(dtype=float), aspect="auto", cmap=cmaps[cls], vmin=0.0, vmax=100.0)
            ax.set_title(f"Tỉ lệ {LOAD_LABELS_VI[cls]} (%)", fontsize=11, fontweight="bold")
            cbar = fig.colorbar(im, ax=ax, pad=0.02)
            cbar.set_label("Tỉ lệ (%)")

    for ax in axes:
        ax.set_xticks(range(0, 24, 3))
        ax.set_xticklabels([f"{h:02d}" for h in range(0, 24, 3)])
        ax.set_yticks(range(len(WEEKDAY_ORDER)))
        ax.set_yticklabels(WEEKDAY_LABELS_VI)
        ax.set_xlabel("Giờ trong ngày (giờ)")
        ax.set_ylabel("Thứ trong tuần")

    fig.suptitle("Bản đồ nhiệt phụ tải điện theo giờ trong ngày và thứ trong tuần", fontsize=13.5, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    return _save_fig(fig, "c_03_heatmap_gio_thu.png")


def plot_scatter(df: pd.DataFrame, x: str, y: str, hue: str | None = None) -> Path:
    """Biểu đồ tán xạ hai biến số, tùy chọn tô màu theo biến phân loại `hue`."""
    for col in (x, y):
        if col not in df.columns:
            raise ValueError(f"Không thấy cột '{col}' trong dữ liệu")
    if hue is not None and hue not in df.columns:
        raise ValueError(f"Không thấy cột màu '{hue}' trong dữ liệu")

    fig = Figure(figsize=(7.0, 4.8))
    ax = fig.add_subplot(1, 1, 1)

    valid = df[[x, y] + ([hue] if hue else [])].dropna()
    r_val = float(valid[x].corr(valid[y])) if len(valid) >= 2 else float("nan")

    if hue is None:
        ax.scatter(valid[x], valid[y], s=10, alpha=0.35, color="#2b83ba", edgecolors="none", rasterized=True)
    else:
        groups = _ordered_groups(valid[hue], hue)
        for idx, g in enumerate(groups):
            sub = valid.loc[valid[hue] == g]
            ax.scatter(sub[x], sub[y], s=10, alpha=0.35, color=_group_color(g, idx),
                       edgecolors="none", label=_group_display(g, hue), rasterized=True)
        ax.legend(title=COLUMN_META.get(hue, (hue, hue, ""))[0], markerscale=2.5, frameon=True, fontsize=9)

    if not np.isnan(r_val):
        box_x = 0.36 if r_val < 0 else 0.02
        ax.text(box_x, 0.96, f"Pearson r = {r_val:.3f}".replace(".", ","), transform=ax.transAxes,
                va="top", ha="left", fontsize=10,
                bbox={"boxstyle": "round,pad=0.3", "facecolor": "white", "edgecolor": "#bbbbbb", "alpha": 0.9})

    x_name = COLUMN_META.get(x, (x, x, ""))[0]
    y_name = COLUMN_META.get(y, (y, y, ""))[0]
    title = f"Quan hệ giữa {x_name} và {y_name}"
    if hue is not None:
        title += f" theo {COLUMN_META.get(hue, (hue, hue, ''))[0]}"
    ax.set_title(textwrap.fill(title, 60), fontsize=12, fontweight="bold")
    ax.set_xlabel(_axis_label(x))
    ax.set_ylabel(_axis_label(y))
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return _save_fig(fig, _scatter_filename(x, y, hue))


def plot_corr_matrix(df: pd.DataFrame) -> Path:
    """Ma trận tương quan Pearson các thuộc tính số (khớp tập cột với src/assoc.correlation_columns)."""
    cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])
            and not pd.api.types.is_bool_dtype(df[c]) and c != "month"]
    if len(cols) < 2:
        raise ValueError("Cần ít nhất 2 cột số để vẽ ma trận tương quan")

    corr = df[cols].corr(method="pearson")
    mat = corr.to_numpy(dtype=float)
    n = len(cols)

    fig = Figure(figsize=(7.4, 6.6))
    ax = fig.add_subplot(1, 1, 1)
    im = ax.imshow(mat, cmap="RdBu_r", vmin=-1.0, vmax=1.0)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Hệ số tương quan Pearson r (không thứ nguyên)")

    tick_labels = [_short_label(c) for c in cols]
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(tick_labels, rotation=28, ha="right", fontsize=9.5)
    ax.set_yticklabels(tick_labels, fontsize=9.5)

    for i in range(n):
        for j in range(n):
            v = mat[i, j]
            if np.isnan(v):
                continue
            txt = f"{v:.2f}".replace(".", ",")
            ax.text(j, i, txt, ha="center", va="center", fontsize=9,
                    color="white" if abs(v) >= 0.55 else "#111111", fontweight="bold" if i != j and abs(v) >= 0.85 else "normal")

    ax.set_title("Ma trận tương quan Pearson giữa các thuộc tính số", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Thuộc tính số")
    ax.set_ylabel("Thuộc tính số")
    fig.tight_layout()
    return _save_fig(fig, "c_06_ma_tran_tuong_quan.png")


def _confusion_filename(name: str) -> str:
    known = {
        "decision_tree": "c_07_ma_tran_nham_lan_decision_tree.png",
        "knn": "c_08_ma_tran_nham_lan_knn.png",
        "logistic_regression": "c_09_ma_tran_nham_lan_logistic_regression.png",
    }
    key = _slug(name)
    return known.get(key, f"c_ma_tran_nham_lan_{key}.png")


def _importance_filename(name: str) -> str:
    known = {
        "cls": "c_10_do_quan_trong_phan_lop.png",
        "phan_lop": "c_10_do_quan_trong_phan_lop.png",
        "reg_no_physics": "c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png",
        "hoi_quy_bo_cot_vat_ly": "c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png",
    }
    key = _slug(name)
    return known.get(key, f"c_do_quan_trong_{key}.png")


def plot_confusion_matrix(y_true, y_pred, labels: list[str], name: str) -> Path:
    """Ma trận nhầm lẫn của một mô hình phân lớp (số lượng mẫu và tỉ lệ % theo lớp thực tế)."""
    if not labels:
        raise ValueError("Danh sách nhãn `labels` không được rỗng")
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    row_sums = cm.sum(axis=1, keepdims=True)
    row_pct = np.divide(cm.astype(float) * 100.0, row_sums, out=np.zeros_like(cm, dtype=float), where=row_sums > 0)

    acc = float(accuracy_score(y_true, y_pred))
    f1m = float(f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0))

    fig = Figure(figsize=(7.6, 6.4))
    ax = fig.add_subplot(1, 1, 1)
    im = ax.imshow(row_pct, cmap="Blues", vmin=0.0, vmax=100.0)
    cbar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Tỉ lệ trên lớp thực tế (%)")

    disp = [LOAD_LABELS_VI.get(str(lb), str(lb)) for lb in labels]
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(disp, rotation=14, ha="right", fontsize=9.5)
    ax.set_yticklabels(disp, fontsize=9.5)

    for i in range(len(labels)):
        for j in range(len(labels)):
            cnt = int(cm[i, j])
            pct = row_pct[i, j]
            cnt_txt = f"{cnt:,}".replace(",", ".")
            pct_txt = f"{pct:.1f}%".replace(".", ",")
            ax.text(
                j, i, f"{cnt_txt}\n({pct_txt})",
                ha="center", va="center", fontsize=10,
                fontweight="bold" if i == j else "normal",
                color="white" if pct >= 55.0 else "#111111",
            )

    model_title = MODEL_LABELS_VI.get(_slug(name), name)
    acc_txt = f"{acc:.3f}".replace(".", ",")
    f1_txt = f"{f1m:.3f}".replace(".", ",")
    n_txt = f"{len(y_true):,}".replace(",", ".")
    ax.set_title(
        f"Ma trận nhầm lẫn — {model_title}\n(Accuracy = {acc_txt}; F1 macro = {f1_txt}; n = {n_txt})",
        fontsize=11.5, fontweight="bold", pad=12,
    )
    ax.set_xlabel("Nhãn dự đoán (chế độ phụ tải)")
    ax.set_ylabel("Nhãn thực tế (chế độ phụ tải)")
    fig.tight_layout()
    return _save_fig(fig, _confusion_filename(name))


def plot_feature_importance(
    imp_df: pd.DataFrame,
    name: str,
    title: str | None = None,
    top_n: int = 10,
) -> Path:
    """Biểu đồ thanh ngang độ quan trọng thuộc tính từ bảng (dac_trung, do_quan_trong)."""
    required = {"dac_trung", "do_quan_trong"}
    if not required.issubset(imp_df.columns):
        raise ValueError(f"Bảng độ quan trọng phải có hai cột {sorted(required)}")

    work = (
        imp_df[["dac_trung", "do_quan_trong"]]
        .dropna()
        .sort_values("do_quan_trong", ascending=False, kind="stable")
        .head(max(1, int(top_n)))
        .iloc[::-1]
    )
    if work.empty:
        raise ValueError("Bảng độ quan trọng không có dòng hợp lệ")

    vals = work["do_quan_trong"].to_numpy(dtype=float)
    labels = [FEATURE_LABELS_VI.get(str(f), str(f)) for f in work["dac_trung"]]

    fig = Figure(figsize=(9.6, 5.4))
    ax = fig.add_subplot(1, 1, 1)
    bar_colors = ["#d7191c" if i == len(vals) - 1 else "#2b83ba" for i in range(len(vals))]
    bars = ax.barh(range(len(vals)), vals, color=bar_colors, alpha=0.85, edgecolor="#333333", linewidth=0.5)

    max_v = float(vals.max()) if len(vals) else 1.0
    x_lim = min(1.05, max_v * 1.24) if max_v > 0 else 1.0
    ax.set_xlim(0.0, x_lim)
    for bar, v in zip(bars, vals):
        val_txt = f"{v:.3f} ({v * 100.0:.1f}%)".replace(".", ",")
        ax.text(
            v + x_lim * 0.012,
            bar.get_y() + bar.get_height() / 2.0,
            val_txt,
            va="center", ha="left", fontsize=9,
        )

    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=9.5)
    key = _slug(name)
    default_titles = {
        "cls": "Độ quan trọng thuộc tính — Cây quyết định phân lớp Load_Type",
        "phan_lop": "Độ quan trọng thuộc tính — Cây quyết định phân lớp Load_Type",
        "reg_no_physics": "Độ quan trọng thuộc tính — Cây hồi quy Usage_kWh (bản bỏ 4 cột vật lý)",
        "hoi_quy_bo_cot_vat_ly": "Độ quan trọng thuộc tính — Cây hồi quy Usage_kWh (bản bỏ 4 cột vật lý)",
    }
    ax.set_title(title or default_titles.get(key, f"Độ quan trọng thuộc tính — {name}"), fontsize=12, fontweight="bold")
    ax.set_xlabel("Mức độ quan trọng thuộc tính (tỉ lệ không thứ nguyên, tổng = 1,00)")
    ax.set_ylabel("Thuộc tính đầu vào")
    ax.grid(axis="x", alpha=0.3)
    fig.tight_layout()
    return _save_fig(fig, _importance_filename(name))


def plot_cluster_selection(k_table: pd.DataFrame, name: str = "mốc 15 phút") -> Path:
    """Chọn k cho k-means: quán tính (khuỷu tay) và silhouette theo k; đánh dấu k có silhouette lớn nhất (bảng k, inertia, silhouette)."""
    required = {"k", "inertia", "silhouette"}
    if not required.issubset(k_table.columns):
        raise ValueError(f"Bảng chọn k phải có các cột {sorted(required)}")
    ks = k_table["k"].to_numpy()
    best_k = int(ks[int(np.argmax(k_table["silhouette"].to_numpy()))])

    fig = Figure(figsize=(11.0, 4.6))
    ax1, ax2 = fig.subplots(1, 2)
    ax1.plot(ks, k_table["inertia"], marker="o", color="#2b83ba")
    ax1.set_title("Quán tính theo số cụm (khuỷu tay)", fontsize=11.5, fontweight="bold")
    ax1.set_ylabel("Quán tính (tổng bình phương khoảng cách, không thứ nguyên)")
    ax2.plot(ks, k_table["silhouette"], marker="o", color="#d7191c")
    ax2.axvline(best_k, color="#333333", linestyle="--", linewidth=1.0)
    ax2.set_title(f"Hệ số silhouette theo số cụm (lớn nhất ở k = {best_k})", fontsize=11.5, fontweight="bold")
    ax2.set_ylabel("Hệ số silhouette (không thứ nguyên)")
    for ax in (ax1, ax2):
        ax.set_xlabel("Số cụm k")
        ax.set_xticks(ks)
        ax.grid(alpha=0.3)
    fig.suptitle(f"Chọn số cụm k-means ({name})", fontsize=12.5, fontweight="bold")
    fig.tight_layout()
    return _save_fig(fig, "c_12_chon_k_phan_cum.png")


def plot_rules_scatter(rules: pd.DataFrame) -> Path:
    """Trực quan luật kết hợp (mã 3.2): tán xạ support - confidence, màu theo vế phải, cỡ điểm theo lift.

    rules là bảng d_01 (ve_phai dạng "Load_Type=...", support, confidence, lift).
    """
    required = {"ve_phai", "support", "confidence", "lift"}
    if not required.issubset(rules.columns) or rules.empty:
        raise ValueError(f"Bảng luật phải khác rỗng và có các cột {sorted(required)}")
    classes = rules["ve_phai"].str.split("=").str[-1]

    fig = Figure(figsize=(10.0, 6.0))
    ax = fig.subplots()
    handles = []
    for cls in config.LOAD_CLASSES:
        sub = rules[classes == cls]
        if sub.empty:
            continue
        ax.scatter(sub["support"], sub["confidence"], s=30 * sub["lift"] ** 2, color=LOAD_COLORS[cls],
                   alpha=0.6, edgecolors="#333333", linewidths=0.6)
        handles.append(Patch(color=LOAD_COLORS[cls], label=f"{LOAD_LABELS_VI[cls]}: {len(sub)} luật"))
    ax.axhline(config.MIN_CONFIDENCE, color="#777777", linestyle="--", linewidth=1.0)
    ax.axvline(config.MIN_SUPPORT, color="#777777", linestyle="--", linewidth=1.0)
    ax.set_title(f"{len(rules)} luật kết hợp trên tập huấn luyện (cỡ điểm tỉ lệ với lift²)",
                 fontsize=12.5, fontweight="bold")
    ax.set_xlabel("Support (tỉ lệ số mốc 15 phút); đường đứt là ngưỡng tối thiểu")
    ax.set_ylabel("Confidence (tỉ lệ)")
    ax.grid(alpha=0.3)
    ax.legend(handles=handles, title="Vế phải của luật", loc="upper left", bbox_to_anchor=(1.01, 1.0))
    return _save_fig(fig, "c_13_luat_ket_hop_support_confidence.png")
