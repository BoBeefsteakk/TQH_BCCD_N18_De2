"""Chạy lại từ dữ liệu gốc đến kết quả (chủ: Phi). Các stage: B (dữ liệu), E+G (mô hình, đánh giá).

Khối D và giảm chiều đã nối (T005, T006). Khối C, F (biểu đồ, phân cụm) và T010 nối thêm khi xong.
"""
from __future__ import annotations

import sys

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import f1_score

from src import assoc, clustering, config, data_prep, evaluate, models, reduce, viz


def _save(df: pd.DataFrame, name: str) -> None:
    config.TABLE_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(config.TABLE_DIR / name, index=False)


def stage_b() -> pd.DataFrame:
    raw = data_prep.load_raw()
    _save(data_prep.describe_numeric(raw), config.TBL_DESCRIBE_NUMERIC)
    _save(data_prep.quality_report(raw), config.TBL_QUALITY_BEFORE)
    clean = data_prep.clean(raw)
    _save(data_prep.quality_report(clean), config.TBL_QUALITY_AFTER)
    data_prep.save_clean(clean)
    _save(_leakage_table(clean), config.TBL_LEAKAGE)
    _save(data_prep.class_share(clean, "hourbin"), config.TBL_CLASS_BY_HOURBIN)
    _save(data_prep.class_share(clean, "Day_of_week"), config.TBL_CLASS_BY_DAY)
    _save(data_prep.class_share_by_month_hourbin(clean), config.TBL_CLASS_BY_MONTH_HOURBIN)
    return clean


def _leakage_table(df: pd.DataFrame) -> pd.DataFrame:
    """Bằng chứng rò rỉ: tương quan CO2-Usage_kWh; độ chính xác suy Load_Type chỉ từ Usage_kWh (train -> test)."""
    train, test = data_prep.time_split(df)
    corr = df[config.TARGET_REG].corr(df["CO2(tCO2)"])
    tree = DecisionTreeClassifier(random_state=config.SEED).fit(train[[config.TARGET_REG]], train[config.TARGET_CLS])
    acc = (tree.predict(test[[config.TARGET_REG]]) == test[config.TARGET_CLS]).mean()
    return pd.DataFrame([
        {"kiem_tra": "tuong_quan_pearson(Usage_kWh, CO2)", "gia_tri": corr,
         "ket_luan": "CO2 gan nhu suy ra duoc tu Usage_kWh: loai khoi dac trung"},
        {"kiem_tra": "accuracy_cay_chi_dung_Usage_kWh_doan_Load_Type", "gia_tri": acc,
         "ket_luan": "Load_Type khong suy ra truc tiep tu Usage_kWh"},
    ])


def _period_errors(search, x_train: pd.DataFrame, train: pd.DataFrame, test: pd.DataFrame, test_pred) -> None:
    """Lỗi theo giai đoạn của mô hình tốt nhất: train dùng dự đoán ngoài fold, test dùng dự đoán đã có."""
    y_train = train[config.TARGET_CLS]
    parts = [("train_ngoai_fold", train, models.out_of_fold_predict(search, x_train, y_train)),
             ("kiem_tra", test, test_pred)]
    month, share, wrong = [], [], []
    for source, df, pred in parts:
        y = df[config.TARGET_CLS]
        hours = data_prep.hour_bin(df["hour"]).astype(str)
        month.append(evaluate.error_by_group(y, pred, df["month"]).assign(nguon=source))
        share.append(evaluate.class_share_true_pred(y, pred, hours, config.LOAD_CLASSES).assign(nguon=source))
        wrong.append(evaluate.confusions_by_group(y, pred, hours).assign(nguon=source))
    _save(pd.concat(month, ignore_index=True), config.TBL_CLS_ERR_MONTH)
    _save(pd.concat(share, ignore_index=True), config.TBL_CLS_SHARE_HOURBIN)
    _save(pd.concat(wrong, ignore_index=True), config.TBL_CLS_CONF_HOURBIN)
    _save(models.fold_scores(search, x_train, y_train, train[config.TIME_COL]), config.TBL_CLS_FOLDS)


def stage_models(clean: pd.DataFrame) -> None:
    train, test = data_prep.time_split(clean)
    labels = config.LOAD_CLASSES

    xc_tr, xc_te = data_prep.make_features(train, test, "cls")
    clfs = models.train_classifiers(xc_tr, train[config.TARGET_CLS])
    cv_rows, test_tables, confusions, test_preds = [], [], [], {}
    for name, m in clfs.items():
        cv_rows.append({"mo_hinh": name, "tham_so_tot_nhat": str(m.best_params_), "f1_macro_cv": m.best_score_})
        pred = m.predict(xc_te)
        test_preds[name] = pred
        t = evaluate.classification_report_table(test[config.TARGET_CLS], pred, labels)
        test_tables.append(t.assign(mo_hinh=name))
        confusions.append(evaluate.top_confusions(test[config.TARGET_CLS], pred, labels).assign(mo_hinh=name))
    _save(evaluate.predictions_table(test[config.TIME_COL], test[config.TARGET_CLS], test_preds), config.TBL_CLS_PREDICTIONS)
    best = max(clfs, key=lambda n: clfs[n].best_score_)  # chọn theo F1 macro CV trên train, không nhìn test
    best_pred = clfs[best].predict(xc_te)
    _save(evaluate.error_by_group(test[config.TARGET_CLS], best_pred, test["hour"]), config.TBL_CLS_ERR_HOUR)
    _save(evaluate.error_by_group(test[config.TARGET_CLS], best_pred, test["WeekStatus"]), config.TBL_CLS_ERR_DAYTYPE)
    _period_errors(clfs[best], xc_tr, train, test, best_pred)
    _save(evaluate.feature_importance_table(clfs["decision_tree"], list(xc_tr.columns)), config.TBL_IMP_CLS)
    _save(pd.DataFrame(cv_rows), config.TBL_CLS_CV)
    _save(pd.concat(test_tables, ignore_index=True), config.TBL_CLS_TEST)
    _save(pd.concat(confusions, ignore_index=True), config.TBL_CLS_CONFUSIONS)
    _save(pd.concat([pd.DataFrame(m.cv_results_).assign(mo_hinh=n) for n, m in clfs.items()],
                    ignore_index=True)[["mo_hinh", "params", "mean_test_score", "std_test_score", "rank_test_score"]],
          config.TBL_CLS_TUNE)

    xr_tr, xr_te = data_prep.make_features(train, test, "reg")
    regs = models.train_regressors(xr_tr, train[config.TARGET_REG])
    rows, test_rows = [], []
    for name, m in regs.items():
        rows.append({"mo_hinh": name, "tham_so_tot_nhat": str(m.best_params_), "rmse_cv": -m.best_score_})
        test_rows.append({"mo_hinh": name, **evaluate.regression_report(test[config.TARGET_REG], m.predict(xr_te))})
    _save(pd.DataFrame(rows), config.TBL_REG_CV)
    _save(pd.DataFrame(test_rows), config.TBL_REG_TEST)

    # Đối chứng: bỏ công suất phản kháng và hệ số công suất (Usage_kWh suy ra được từ chúng)
    xn_tr, xn_te = data_prep.make_features(train, test, "reg_no_physics")
    regs_np = models.train_regressors(xn_tr, train[config.TARGET_REG])
    _save(pd.DataFrame([{"mo_hinh": n, "tham_so_tot_nhat": str(m.best_params_), "rmse_cv": -m.best_score_,
                         **evaluate.regression_report(test[config.TARGET_REG], m.predict(xn_te))}
                        for n, m in regs_np.items()]), config.TBL_REG_NO_PHYSICS)
    _save(evaluate.feature_importance_table(regs_np["decision_tree"], list(xn_tr.columns)), config.TBL_IMP_REG)


def stage_reduce(clean: pd.DataFrame) -> None:
    """Giảm chiều và xếp hạng thuộc tính (T006, Việt): PCA khớp trên train; thông tin tương hỗ với hai đích."""
    train, test = data_prep.time_split(clean)
    x_train, x_test = data_prep.make_features(train, test, "cls")
    _, _, pca_model = reduce.pca_reduce(x_train, x_test)
    _save(reduce.pca_summary(pca_model), config.TBL_PCA_VARIANCE)
    x_reg, _ = data_prep.make_features(train, test, "reg")
    ranks = [reduce.rank_features(x_train, train[config.TARGET_CLS]).assign(dich=config.TARGET_CLS),
             reduce.rank_features(x_reg, train[config.TARGET_REG]).assign(dich=config.TARGET_REG)]
    _save(pd.concat(ranks, ignore_index=True), config.TBL_FEATURE_RANK)
    _save(reduce.compare_with_reduction(train, test), config.TBL_REDUCTION_COMPARE)


def stage_cluster(clean: pd.DataFrame) -> None:
    """Phân cụm k-means (T008, Việt) trên tập huấn luyện; mỗi bảng của clustering.analyze một tệp."""
    train, _ = data_prep.time_split(clean)
    tables = clustering.analyze(train)
    for key, table in tables.items():
        _save(table, config.TBL_CLUSTER[key])
    print("  hình", viz.plot_cluster_selection(tables["chon_k"]).name)


def _transactions_with_train_cuts(train: pd.DataFrame, test: pd.DataFrame) -> pd.DataFrame:
    """Bảng giao dịch của test, cùng dạng assoc.discretize nhưng mức tiêu thụ và mức hệ số công suất cắt theo
    tam phân vị của TRAIN (không tính lại trên test)."""
    levels = list(config.DISCRETIZE_LEVELS)
    items = pd.DataFrame(index=test.index)
    items["Khung_gio"] = pd.cut(test[assoc.HOUR_COL], bins=list(config.HOUR_BIN_EDGES), right=False,
                                labels=assoc.hour_bin_labels())
    for name, col in assoc.LEVEL_COLS.items():
        _, edges = pd.qcut(train[col], q=len(levels), retbins=True)
        edges[0], edges[-1] = -float("inf"), float("inf")
        items[name] = pd.cut(test[col], bins=edges, labels=levels)
    items["WeekStatus"] = test["WeekStatus"]
    items[config.TARGET_CLS] = test[config.TARGET_CLS]
    return pd.get_dummies(items.astype(str), prefix_sep=assoc.SEP).astype(bool)


def _rules_on(transactions: pd.DataFrame, rules: pd.DataFrame) -> pd.DataFrame:
    """Support, confidence, lift của từng luật (vế trái, vế phải giữ nguyên) tính lại trên một bảng giao dịch."""
    rows = []
    for r in rules.itertuples(index=False):
        lhs = r.ve_trai.split(assoc.JOIN)
        have = transactions.reindex(columns=lhs, fill_value=False).all(axis=1)
        rhs = transactions.get(r.ve_phai, pd.Series(False, index=transactions.index))
        conf = rhs[have].mean() if have.any() else float("nan")
        rows.append({"ve_trai": r.ve_trai, "ve_phai": r.ve_phai, "support_train": r.support,
                     "confidence_train": r.confidence, "lift_train": r.lift, "so_mau_ve_trai_test": int(have.sum()),
                     "support_test": (have & rhs).mean(), "confidence_test": conf, "lift_test": conf / rhs.mean()})
    return pd.DataFrame(rows)


def stage_assoc(clean: pd.DataFrame) -> None:
    """Khối D (T005, Việt): rời rạc hóa và Apriori trên train, bảng tương quan trên train, kiểm luật trên test."""
    train, test = data_prep.time_split(clean)
    rules = assoc.mine_rules(assoc.discretize(train))
    _save(rules, config.TBL_ASSOC_RULES)
    print("  hình", viz.plot_rules_scatter(rules).name)
    _save(assoc.correlation_table(train), config.TBL_CORRELATION)
    _save(_rules_on(_transactions_with_train_cuts(train, test), rules), config.TBL_ASSOC_RULES_TEST)


def stage_adjust(clean: pd.DataFrame) -> None:
    """Thử điều chỉnh phân lớp (cây quyết định): trọng số lớp, đặc trưng trễ, cả hai. Báo trước/sau trên cùng test."""
    lagged = data_prep.add_lag_features(clean)
    train, test = data_prep.time_split(lagged)
    base_tr, base_te = data_prep.make_features(train, test, "cls")
    lag = data_prep.lag_feature_names()
    variants = {
        "goc": (base_tr, base_te, None),
        "class_weight": (base_tr, base_te, config.ADJUST_CLASS_WEIGHT),
        "dac_trung_tre": (base_tr.join(train[lag]), base_te.join(test[lag]), None),
        "ca_hai": (base_tr.join(train[lag]), base_te.join(test[lag]), config.ADJUST_CLASS_WEIGHT),
    }
    rows = []
    for name, (xtr, xte, cw) in variants.items():
        m = models.tune_tree_variant(xtr, train[config.TARGET_CLS], cw)
        pred = m.predict(xte)
        rep = evaluate.classification_report_table(test[config.TARGET_CLS], pred, config.LOAD_CLASSES).set_index("lop")
        rows.append({"bien_the": name, "tham_so_tot_nhat": str(m.best_params_), "f1_macro_cv": m.best_score_,
                     "f1_macro_test": rep.loc["macro_avg", "f1"], "accuracy_test": rep.loc["accuracy", "f1"]})
    _save(pd.DataFrame(rows), config.TBL_CLS_ADJUST)


def stage_drop_corr(clean: pd.DataFrame) -> None:
    """Thử bỏ từng cột của cặp tương quan cao (config.CORR_HIGH_PAIR) cho cả ba mô hình phân lớp."""
    train, test = data_prep.time_split(clean)
    x_tr, x_te = data_prep.make_features(train, test, "cls")

    def macro(y, p):
        return f1_score(y, p, average="macro")

    _save(models.drop_column_trials(x_tr, train[config.TARGET_CLS], x_te, test[config.TARGET_CLS],
                                    config.CORR_HIGH_PAIR, macro), config.TBL_CLS_DROP_CORR)


def stage_figures(clean: pd.DataFrame) -> None:
    """Khối C (T004): hình khám phá c_01 đến c_06 trên dữ liệu sạch cả năm."""
    paths = [viz.plot_distribution(clean, config.TARGET_REG, by=config.TARGET_CLS),
             viz.plot_distribution(clean, config.TARGET_REG, by="Day_of_week"),
             viz.plot_heatmap_hour_weekday(clean),
             viz.plot_scatter(clean, "Lagging_Current_Reactive.Power_kVarh", config.TARGET_REG, hue=config.TARGET_CLS),
             viz.plot_scatter(clean, "Leading_Current_Reactive_Power_kVarh", config.TARGET_REG, hue=config.TARGET_CLS),
             viz.plot_corr_matrix(clean)]
    for p in paths:
        print("  hình", p.name)


def stage_model_figures() -> None:
    """Khối C (T009): ma trận nhầm lẫn của ba mô hình và độ quan trọng thuộc tính, đọc từ bảng stage_models vừa sinh."""
    pred = pd.read_csv(config.TABLE_DIR / config.TBL_CLS_PREDICTIONS)
    paths = [viz.plot_confusion_matrix(pred["that"], pred[f"doan_{name}"], config.LOAD_CLASSES, name)
             for name in config.CLASSIFIER_GRID]
    paths.append(viz.plot_feature_importance(pd.read_csv(config.TABLE_DIR / config.TBL_IMP_CLS), "cls"))
    paths.append(viz.plot_feature_importance(pd.read_csv(config.TABLE_DIR / config.TBL_IMP_REG), "reg_no_physics"))
    for p in paths:
        print("  hình", p.name)


def main() -> int:
    clean = stage_b()
    stage_figures(clean)
    stage_models(clean)
    stage_model_figures()
    stage_reduce(clean)
    stage_cluster(clean)
    stage_assoc(clean)
    stage_adjust(clean)
    stage_drop_corr(clean)
    print(f"Xong. Bảng ở {config.TABLE_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
