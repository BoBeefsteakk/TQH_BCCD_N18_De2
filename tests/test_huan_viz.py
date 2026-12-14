"""Kiểm thử khối C - trực quan hóa khám phá (chủ: Huấn). Task T004.

Dùng dữ liệu tổng hợp và thư mục tạm để chạy độc lập trên CI (không cần data/raw/steel.csv).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from src import config, viz

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
ROOT = Path(__file__).resolve().parents[1]


def _sample_df(n: int = 168) -> pd.DataFrame:
    rng = np.random.default_rng(config.SEED)
    hours = np.arange(n) % 24
    days = [viz.WEEKDAY_ORDER[(i // 24) % 7] for i in range(n)]
    week_status = ["Weekend" if d in ("Saturday", "Sunday") else "Weekday" for d in days]
    usage = np.where((hours >= 9) & (hours <= 16), rng.uniform(40, 110, n), rng.uniform(2, 15, n))
    lag_q = usage * 0.45 + rng.normal(0, 2, n).clip(-1, 5)
    lag_q = np.clip(lag_q, 0, None)
    lead_q = np.where(usage < 10, rng.uniform(5, 20, n), 0.0)
    load_type = np.where(usage < 15, "Light_Load", np.where(usage < 65, "Medium_Load", "Maximum_Load"))
    return pd.DataFrame({
        "Usage_kWh": usage,
        "Lagging_Current_Reactive.Power_kVarh": lag_q,
        "Leading_Current_Reactive_Power_kVarh": lead_q,
        "CO2(tCO2)": np.round(usage * 0.00045, 2),
        "Lagging_Current_Power_Factor": rng.uniform(60, 100, n),
        "Leading_Current_Power_Factor": np.where(lead_q > 0, rng.uniform(40, 95, n), 100.0),
        "NSM": hours * 3600,
        "hour": hours,
        "month": np.ones(n, dtype=int),
        "is_outlier": np.zeros(n, dtype=bool),
        "WeekStatus": week_status,
        "Day_of_week": days,
        "Load_Type": load_type,
    })


def _assert_valid_png(path: Path) -> None:
    assert path.is_file(), f"Không tìm thấy tệp ảnh {path}"
    data = path.read_bytes()
    assert data.startswith(PNG_MAGIC), f"{path.name} không đúng định dạng PNG"
    assert 0 < len(data) < 1_048_576, f"{path.name} có kích thước bất thường: {len(data)} byte"


def test_plot_distribution_variants(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    df = _sample_df()

    p_all = viz.plot_distribution(df, config.TARGET_REG, by=None)
    p_cls = viz.plot_distribution(df, config.TARGET_REG, by=config.TARGET_CLS)
    p_day = viz.plot_distribution(df, config.TARGET_REG, by="Day_of_week")

    assert p_cls.name == "c_01_phan_bo_usage_kwh_theo_load_type.png"
    assert p_day.name == "c_02_phan_bo_usage_kwh_theo_thu.png"
    for p in (p_all, p_cls, p_day):
        _assert_valid_png(p)


def test_plot_heatmap_hour_weekday_with_and_without_hour_col(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    df = _sample_df()

    p1 = viz.plot_heatmap_hour_weekday(df)
    assert p1.name == "c_03_heatmap_gio_thu.png"
    _assert_valid_png(p1)

    p2 = viz.plot_heatmap_hour_weekday(df.drop(columns=["hour"]))
    assert p2.name == "c_03_heatmap_gio_thu.png"
    _assert_valid_png(p2)


def test_plot_scatter_with_and_without_hue(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    df = _sample_df()

    p_lag = viz.plot_scatter(df, "Lagging_Current_Reactive.Power_kVarh", config.TARGET_REG, hue=config.TARGET_CLS)
    p_lead = viz.plot_scatter(df, "Leading_Current_Reactive_Power_kVarh", config.TARGET_REG, hue=config.TARGET_CLS)
    p_plain = viz.plot_scatter(df, "Lagging_Current_Reactive.Power_kVarh", config.TARGET_REG, hue=None)

    assert p_lag.name == "c_04_tan_xa_phan_khang_tre_dien_nang.png"
    assert p_lead.name == "c_05_tan_xa_phan_khang_som_dien_nang.png"
    for p in (p_lag, p_lead, p_plain):
        _assert_valid_png(p)


def test_plot_corr_matrix(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    df = _sample_df()

    p = viz.plot_corr_matrix(df)
    assert p.name == "c_06_ma_tran_tuong_quan.png"
    _assert_valid_png(p)


def test_missing_columns_raise_value_error(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    df = _sample_df()

    with pytest.raises(ValueError):
        viz.plot_distribution(df, "khong_ton_tai", by=None)
    with pytest.raises(ValueError):
        viz.plot_scatter(df, "Usage_kWh", "khong_ton_tai", hue=None)
    with pytest.raises(ValueError):
        viz.plot_heatmap_hour_weekday(df.drop(columns=["Day_of_week"]))


def test_t004_deliverables_trace_and_clean_notebook():
    expected_figs = [
        "c_01_phan_bo_usage_kwh_theo_load_type.png",
        "c_02_phan_bo_usage_kwh_theo_thu.png",
        "c_03_heatmap_gio_thu.png",
        "c_04_tan_xa_phan_khang_tre_dien_nang.png",
        "c_05_tan_xa_phan_khang_som_dien_nang.png",
        "c_06_ma_tran_tuong_quan.png",
    ]
    trace_path = ROOT / "docs" / "trace_huan.md"
    assert trace_path.is_file(), "Thiếu docs/trace_huan.md"
    trace_text = trace_path.read_text(encoding="utf-8")

    for name in expected_figs:
        _assert_valid_png(config.FIG_DIR / name)
        assert name in trace_text, f"{name} chưa có dòng truy vết trong docs/trace_huan.md"

    nb_path = ROOT / "notebooks" / "huan_eda.ipynb"
    assert nb_path.is_file(), "Thiếu notebooks/huan_eda.ipynb"
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    for cell in nb["cells"]:
        if cell.get("cell_type") == "code":
            assert cell.get("outputs", []) == [], "Notebook phải xóa output trước khi commit"


def test_plot_confusion_matrix_and_feature_importance(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    y_true = ["Light_Load", "Light_Load", "Medium_Load", "Maximum_Load", "Maximum_Load", "Medium_Load"]
    y_pred = ["Light_Load", "Medium_Load", "Medium_Load", "Medium_Load", "Maximum_Load", "Maximum_Load"]

    p_dt = viz.plot_confusion_matrix(y_true, y_pred, config.LOAD_CLASSES, "decision_tree")
    p_knn = viz.plot_confusion_matrix(y_true, y_pred, config.LOAD_CLASSES, "knn")
    p_lr = viz.plot_confusion_matrix(y_true, y_pred, config.LOAD_CLASSES, "logistic_regression")
    p_other = viz.plot_confusion_matrix(y_true, y_pred, config.LOAD_CLASSES, "custom_model")

    assert p_dt.name == "c_07_ma_tran_nham_lan_decision_tree.png"
    assert p_knn.name == "c_08_ma_tran_nham_lan_knn.png"
    assert p_lr.name == "c_09_ma_tran_nham_lan_logistic_regression.png"
    assert p_other.name == "c_ma_tran_nham_lan_custom_model.png"
    for p in (p_dt, p_knn, p_lr, p_other):
        _assert_valid_png(p)

    imp = pd.DataFrame({
        "dac_trung": ["NSM", "Lagging_Current_Reactive.Power_kVarh", "WeekStatus_Weekday", "Day_of_week_Sunday"],
        "do_quan_trong": [0.72, 0.15, 0.08, 0.05],
    })
    p_cls = viz.plot_feature_importance(imp, "cls")
    p_reg = viz.plot_feature_importance(imp, "reg_no_physics", top_n=3)
    assert p_cls.name == "c_10_do_quan_trong_phan_lop.png"
    assert p_reg.name == "c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png"
    for p in (p_cls, p_reg):
        _assert_valid_png(p)

    with pytest.raises(ValueError):
        viz.plot_confusion_matrix(y_true, y_pred, [], "decision_tree")
    with pytest.raises(ValueError):
        viz.plot_feature_importance(pd.DataFrame({"sai_cot": [1]}), "cls")


def test_t009_deliverables_figures_trace_and_testcases():
    expected_figs = [
        "c_07_ma_tran_nham_lan_decision_tree.png",
        "c_08_ma_tran_nham_lan_knn.png",
        "c_09_ma_tran_nham_lan_logistic_regression.png",
        "c_10_do_quan_trong_phan_lop.png",
        "c_11_do_quan_trong_hoi_quy_bo_cot_vat_ly.png",
    ]
    trace_text = (ROOT / "docs" / "trace_huan.md").read_text(encoding="utf-8")
    for name in expected_figs:
        _assert_valid_png(config.FIG_DIR / name)
        assert name in trace_text, f"{name} chưa có dòng truy vết trong docs/trace_huan.md"

    tc_path = ROOT / "docs" / "TESTCASES.md"
    assert tc_path.is_file(), "Thiếu docs/TESTCASES.md"
    tc_text = tc_path.read_text(encoding="utf-8")
    for code in ("KT01", "KT05", "KT08", "KT12"):
        assert code in tc_text, f"Thiếu ca kiểm thử {code} trong docs/TESTCASES.md"
    assert "(điền từ" not in tc_text, "docs/TESTCASES.md vẫn còn chỗ giữ mẫu chưa điền"


def test_plot_cluster_selection(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    table = pd.DataFrame({"k": [2, 3, 4], "inertia": [30.0, 20.0, 15.0], "silhouette": [0.5, 0.6, 0.4]})
    path = viz.plot_cluster_selection(table)
    assert path.name == "c_12_chon_k_phan_cum.png"
    _assert_valid_png(path)
    with pytest.raises(ValueError):
        viz.plot_cluster_selection(pd.DataFrame({"k": [2]}))


def test_plot_rules_scatter(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "FIG_DIR", tmp_path)
    rules = pd.DataFrame({"ve_phai": ["Load_Type=Light_Load", "Load_Type=Maximum_Load"],
                          "support": [0.3, 0.1], "confidence": [0.9, 0.7], "lift": [1.8, 3.5]})
    path = viz.plot_rules_scatter(rules)
    assert path.name == "c_13_luat_ket_hop_support_confidence.png"
    _assert_valid_png(path)
    with pytest.raises(ValueError):
        viz.plot_rules_scatter(rules.iloc[:0])
