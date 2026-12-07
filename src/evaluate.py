"""Khối G - độ đo và phân tích lỗi (chủ: Phi). Task T007."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, mean_absolute_error, mean_squared_error, precision_recall_fscore_support,
                             r2_score)


def classification_report_table(y_true, y_pred, labels: list[str]) -> pd.DataFrame:
    """Precision, recall, F1, support theo từng lớp, thêm dòng accuracy và trung bình macro."""
    p, r, f, s = precision_recall_fscore_support(y_true, y_pred, labels=labels, zero_division=0)
    table = pd.DataFrame({"lop": labels, "precision": p, "recall": r, "f1": f, "support": s})
    macro = {"lop": "macro_avg", "precision": p.mean(), "recall": r.mean(), "f1": f.mean(), "support": int(s.sum())}
    acc = {"lop": "accuracy", "precision": np.nan, "recall": np.nan, "f1": accuracy_score(y_true, y_pred),
           "support": int(s.sum())}
    return pd.concat([table, pd.DataFrame([macro, acc])], ignore_index=True)


def regression_report(y_true, y_pred) -> dict[str, float]:
    """MAE, RMSE, R2."""
    return {"mae": float(mean_absolute_error(y_true, y_pred)),
            "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
            "r2": float(r2_score(y_true, y_pred))}


def top_confusions(y_true, y_pred, labels: list[str]) -> pd.DataFrame:
    """Các cặp (lớp thật -> lớp đoán) sai, sắp theo số lượng giảm dần, kèm tỉ lệ trên lớp thật."""
    t, p = np.asarray(y_true), np.asarray(y_pred)
    rows = []
    for a in labels:
        n_a = int((t == a).sum())
        for b in labels:
            if a != b:
                n = int(((t == a) & (p == b)).sum())
                rows.append({"that": a, "doan": b, "so_luong": n, "ti_le_tren_lop_that": n / n_a if n_a else 0.0})
    return pd.DataFrame(rows).sort_values("so_luong", ascending=False, ignore_index=True)


def error_by_group(y_true, y_pred, groups) -> pd.DataFrame:
    """Accuracy và số mẫu theo từng nhóm (ví dụ giờ trong ngày, loại ngày), để xem lỗi tập trung ở đâu."""
    df = pd.DataFrame({"nhom": np.asarray(groups), "dung": np.asarray(y_true) == np.asarray(y_pred)})
    g = df.groupby("nhom")["dung"].agg(["mean", "size"]).reset_index()
    return g.rename(columns={"mean": "accuracy", "size": "so_mau"})


def class_share_true_pred(y_true, y_pred, groups, labels: list[str]) -> pd.DataFrame:
    """Theo từng nhóm: số mẫu, accuracy, tỉ lệ mỗi lớp theo nhãn thật (`that_*`) và theo dự đoán (`doan_*`)."""
    df = pd.DataFrame({"nhom": np.asarray(groups), "that": np.asarray(y_true), "doan": np.asarray(y_pred)})
    rows = []
    for name, g in df.groupby("nhom"):
        row = {"nhom": name, "so_mau": len(g), "accuracy": (g.that == g.doan).mean()}
        row.update({f"that_{lab}": (g.that == lab).mean() for lab in labels})
        row.update({f"doan_{lab}": (g.doan == lab).mean() for lab in labels})
        rows.append(row)
    return pd.DataFrame(rows)


def confusions_by_group(y_true, y_pred, groups) -> pd.DataFrame:
    """Số mẫu đoán sai theo (nhóm, lớp thật, lớp bị đoán)."""
    df = pd.DataFrame({"nhom": np.asarray(groups), "that": np.asarray(y_true), "doan": np.asarray(y_pred)})
    wrong = df.loc[df.that != df.doan]
    return wrong.groupby(["nhom", "that", "doan"]).size().reset_index(name="so_luong")


def predictions_table(times, y_true, preds: dict) -> pd.DataFrame:
    """Mỗi dòng tập kiểm tra: thời điểm, nhãn thật `that`, và một cột `doan_<mô hình>` cho mỗi mô hình."""
    out = pd.DataFrame({"thoi_gian": np.asarray(times), "that": np.asarray(y_true)})
    for name, p in preds.items():
        out[f"doan_{name}"] = np.asarray(p)
    return out


def feature_importance_table(model, feature_names: list[str]) -> pd.DataFrame:
    """Độ quan trọng đặc trưng của mô hình dạng cây (feature_importances_), sắp giảm dần."""
    est = getattr(model, "best_estimator_", model)
    imp = getattr(est, "feature_importances_", None)
    if imp is None:
        raise ValueError("Mô hình không có feature_importances_ (chỉ dùng cho cây)")
    return pd.DataFrame({"dac_trung": feature_names, "do_quan_trong": imp}).sort_values(
        "do_quan_trong", ascending=False, ignore_index=True)
