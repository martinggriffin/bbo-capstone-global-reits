# Verification and Evidence Register

Review date: 31 December 2026. Scope: current Imperial Machine Learning capstone, `bbo-capstone-global-reits`.

Reviewed branch snapshot: `0bcaf37613ce3507f6e5f42c72656468c8404383`. The publication includes the existing corrections plus the documentation and evidence updates recorded here.

## Completed checks

| Check | Result | Scope |
|---|---|---|
| Existing automated tests | 9 passed | Labels, purge gaps, oversampling, future-data invariance, trading costs and model grid |
| Relative file links in the downloaded branch | 38 resolved; no missing targets | File and directory existence; external links excluded |
| Synthetic execution checks | Classification pipeline (including KNN) and hold-or-cash pipeline both exited successfully | Artificial data only; not historical empirical validation |
| Seven hosted notebooks | Valid JSON; no saved error outputs found | Saved-output inspection, not fresh execution |
| Compiled monthly bond files | CSV and Excel each have 443 rows and 12 yield columns; dates and numerical values agree; no duplicate dates | Internal consistency only; does not establish accuracy against original central-bank series |
| AI statement | One full statement in the main README; six module references | Authorship declaration retained |
| Module status consistency | Stage 1 index aligned with individual module evidence status | No missing notebook is labelled complete |

Python 3.12, pandas 2.2.3 and scikit-learn 1.8.0 were used for the test run. One pytest plugin deprecation warning was emitted; no test failed.

Synthetic smoke commands completed successfully:

```bash
python src/make_synthetic_data.py --out data/synthetic
python src/run_pipeline.py --data-dir data/synthetic --out outputs/synthetic --with-knn
python src/hold_or_cash.py --data-dir data/synthetic --column CO1 --start 2010-01-01 --test-start 2020-01
```

These executions check that the workflows run; their synthetic performance figures are not investment evidence.

## Module 8 recovered evidence

Source: `M8_400m_Capstone.ipynb`, located in the author's saved files and read on 31 December 2026. SHA-256: `5b02bcb5cb31028032f38e9d51548edb99262dd2cca80758380160dd59b344f5`. Cell numbers below are one-based JSON cell positions.

These are aggregate saved outputs, not a new empirical rerun. Embedded price and company data are not republished. The source was inspected for code/output correspondence.

### Section 11: classification

Source cell 31.

```text
KNN {'kneighborsclassifier__n_neighbors': 81, 'kneighborsclassifier__p': 2} 0.2172
Logit {'logisticregression__C': 0.01} 0.2223
Forest {'randomforestclassifier__max_depth': 3, 'randomforestclassifier__min_samples_leaf': 10} 0.219
Boost {'gradientboostingclassifier__learning_rate': 0.03, 'gradientboostingclassifier__n_estimators': 80} 0.2209
      model    sample   n  accuracy  balanced   AUC    MCC  Brier  precision  recall    F1  TN  FP  FN  TP
 Train base      Test 420     0.736     0.500 0.500  0.000  0.199      0.736   1.000 0.848   0 111   0 309
Persistence      Test 420     0.657     0.559 0.559  0.118  0.343      0.767   0.767 0.767  39  72  72 237
 Train base Extension  90     0.900     0.500 0.500  0.000  0.143      0.900   1.000 0.947   0   9   0  81
Persistence Extension  90     0.844     0.469 0.469 -0.081  0.156      0.894   0.938 0.916   0   9   5  76
        KNN      Test 420     0.771     0.570 0.622  0.315  0.182      0.764   0.997 0.865  16  95   1 308
        KNN Extension  90     0.900     0.500 0.646  0.000  0.092      0.900   1.000 0.947   0   9   0  81
      Logit      Test 420     0.781     0.588 0.599  0.358  0.177      0.772   0.997 0.870  20  91   1 308
      Logit Extension  90     0.900     0.500 0.428  0.000  0.107      0.900   1.000 0.947   0   9   0  81
     Forest      Test 420     0.726     0.502 0.523  0.013  0.198      0.737   0.977 0.840   3 108   7 302
     Forest Extension  90     0.900     0.500 0.215  0.000  0.142      0.900   1.000 0.947   0   9   0  81
      Boost      Test 420     0.736     0.500 0.567  0.000  0.194      0.736   1.000 0.848   0 111   0 309
      Boost Extension  90     0.900     0.500 0.500  0.000  0.094      0.900   1.000 0.947   0   9   0  81
Dates DatetimeIndex(['2021-09-15', '2024-08-07'], dtype='datetime64[ns]', name='Date', freq=None) DatetimeIndex(['2024-09-20', '2026-05-20'], dtype='datetime64[ns]', name='Date', freq=None) DatetimeIndex(['2026-06-19', '2026-10-23'], dtype='datetime64[ns]', name='Date', freq=None)
```

### Section 12: company ranking

Source cell 33.

```text
22 rank_ic      0.042424
top3         0.001070
bottom3      0.002560
momentum3    0.004451
dtype: float64 win rate 0.6363636363636364
```

### Section 28: sensitivity checks

Source cell 37.

```text
before 2021-08-23 9.665
after 2024-09-16 1.915
Incremental slope for increases and HAC t 3.178 1.641
 beta_bound    period  vote  balanced  correct_low  missed_low  false_low  correct_sensitive
         -5      Test   0.4     0.498            0         111          1                308
         -5      Test   0.5     0.570           16          95          1                308
         -5      Test   0.6     0.585           20          91          3                306
         -5      Test   0.7     0.576           23          88         17                292
         -5      Test   0.8     0.600           51          60         80                229
         -5 Extension   0.4     0.500            0           9          0                 81
         -5 Extension   0.5     0.500            0           9          0                 81
         -5 Extension   0.6     0.500            0           9          0                 81
         -5 Extension   0.7     0.500            0           9          0                 81
         -5 Extension   0.8     0.457            0           9          7                 74
Test accuracy gain pp and block 95% range [ 3.57  0.   10.  ] non-overlapping n 21
Extension accuracy gain pp and block 95% range [0. 0. 0.] non-overlapping n 5
 year  n  widest  narrowest  spread
 2022  9 -0.2910    -0.3000  0.0090
 2023  9  0.1480     0.1442  0.0038
 2024  9 -0.1194    -0.1668  0.0474
 2025  9  0.1276    -0.0348  0.1624
```

The classification output supports random-forest MCC 0.013 and gradient-boosting MCC 0.000. The ranking output supports 22 months, 14 wins (22 × 0.6363636), mean top-three relative return 0.107 percentage points per month and bottom-three relative return 0.256 points. A higher win count does not establish a reliable return advantage.

The sensitivity code iterates over −3%, −5% and −7% beta bounds, but the saved print filters to −5%. Accordingly, only the printed −5% results are evidenced here; the other numerical sensitivity results remain unverified.

## Remaining research dependencies

| Item | Evidence still needed | Current treatment |
|---|---|---|
| Global bond source reconciliation | Original series identifiers, downloaded observations and `build_global_bonds.py` or an equivalent reproducible build | Source labels remain recorded provenance; compiled yields are not marked source-verified |
| Module 3 | Analysis notebook and outstanding data checks | Findings documented; evidence incomplete |
| Module 4 | Referenced M4_04–M4_08 notebooks and known limitation checks | Findings documented; evidence incomplete |
| Module 5 | Wine split-seed outputs, forest/boosting comparison, publication-lag experiment | Existing UK/property notebooks retained; unsupported figures clearly identified |
| Module 6 | Original notebook, target definition and model-selection history | Verification outstanding |
| Module 7 second experiment | Original notebook and holdout-use record | Not treated as an independent confirmatory result |
| Historical empirical reproduction | Licensed inputs and complete build chain | Implementation tests are not described as empirical validation |
| Stage 2 | Course-defined functions, queries and observed responses | Not started; no results invented |

Exact-name searches in the available saved files and Google Drive did not locate the bond build script or the Module 7 phase-two notebook. This records the retrieval result, not proof that those files do not exist elsewhere.

The separate Data Analytics portfolio repository was not changed in this update. Its findings are background to this current capstone.
