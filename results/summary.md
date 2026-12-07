# Results summary

Profile `full`. Values are mean ± standard deviation over folds × seeds unless stated.

## Table 1 – Main results (recording-disjoint, original clips)

|                                   | clip_acc      | rec_acc       | macro_f1      | pair_acc_statistical   | pair_acc_candidate   | acc_hard_ragas   | acc_other_ragas   | silhouette_hard   |   runs |
|:----------------------------------|:--------------|:--------------|:--------------|:-----------------------|:---------------------|:-----------------|:------------------|:------------------|-------:|
| ('carnatic', 'cnnlstm·ce')        | 0.789 ± 0.027 | 0.960 ± 0.016 | 0.780 ± 0.026 | 0.912 ± 0.023          | 0.958 ± 0.023        | 0.742 ± 0.047    | 0.814 ± 0.023     | 0.186 ± 0.032     |     15 |
| ('carnatic', 'cnnlstm·oac')       | 0.735 ± 0.028 | 0.946 ± 0.029 | 0.720 ± 0.025 | 0.905 ± 0.024          | 0.944 ± 0.024        | 0.687 ± 0.051    | 0.760 ± 0.030     | 0.137 ± 0.029     |     15 |
| ('carnatic', 'pcd_svm')           | 0.524 ± 0.013 | 0.690 ± 0.039 | 0.500 ± 0.008 | 0.729 ± 0.024          | 0.850 ± 0.008        | 0.353 ± 0.020    | 0.611 ± 0.022     | –                 |      5 |
| ('carnatic', 'pcdd_svm')          | 0.613 ± 0.026 | 0.756 ± 0.023 | 0.585 ± 0.017 | 0.802 ± 0.026          | 0.891 ± 0.017        | 0.473 ± 0.033    | 0.685 ± 0.027     | –                 |      5 |
| ('carnatic', 'tdms_knn')          | 0.541 ± 0.012 | 0.827 ± 0.029 | 0.506 ± 0.010 | 0.606 ± 0.032          | 0.654 ± 0.018        | 0.387 ± 0.032    | 0.620 ± 0.020     | –                 |      5 |
| ('carnatic', 'transformer·ce')    | 0.739 ± 0.035 | 0.959 ± 0.027 | 0.724 ± 0.030 | 0.886 ± 0.026          | 0.944 ± 0.022        | 0.664 ± 0.051    | 0.778 ± 0.033     | 0.163 ± 0.040     |     15 |
| ('carnatic', 'transformer·oac')   | 0.705 ± 0.047 | 0.946 ± 0.027 | 0.689 ± 0.048 | 0.878 ± 0.031          | 0.941 ± 0.016        | 0.648 ± 0.061    | 0.734 ± 0.045     | 0.107 ± 0.042     |     15 |
| ('hindustani', 'cnnlstm·ce')      | 0.845 ± 0.024 | 0.977 ± 0.023 | 0.831 ± 0.026 | 0.918 ± 0.035          | 0.958 ± 0.016        | 0.801 ± 0.066    | 0.863 ± 0.034     | 0.316 ± 0.065     |     15 |
| ('hindustani', 'cnnlstm·oac')     | 0.808 ± 0.025 | 0.964 ± 0.027 | 0.794 ± 0.022 | 0.901 ± 0.039          | 0.958 ± 0.027        | 0.767 ± 0.075    | 0.825 ± 0.034     | 0.241 ± 0.066     |     15 |
| ('hindustani', 'pcd_svm')         | 0.688 ± 0.030 | 0.946 ± 0.037 | 0.669 ± 0.032 | 0.819 ± 0.026          | 0.851 ± 0.032        | 0.596 ± 0.048    | 0.731 ± 0.040     | –                 |      4 |
| ('hindustani', 'pcdd_svm')        | 0.756 ± 0.013 | 0.958 ± 0.042 | 0.742 ± 0.009 | 0.862 ± 0.033          | 0.940 ± 0.025        | 0.686 ± 0.069    | 0.788 ± 0.014     | –                 |      4 |
| ('hindustani', 'tdms_knn')        | 0.709 ± 0.025 | 0.971 ± 0.028 | 0.692 ± 0.021 | 0.752 ± 0.058          | 0.839 ± 0.042        | 0.617 ± 0.055    | 0.752 ± 0.013     | –                 |      4 |
| ('hindustani', 'transformer·ce')  | 0.813 ± 0.031 | 0.979 ± 0.019 | 0.799 ± 0.034 | 0.895 ± 0.052          | 0.923 ± 0.027        | 0.767 ± 0.086    | 0.833 ± 0.028     | 0.315 ± 0.095     |     12 |
| ('hindustani', 'transformer·oac') | 0.793 ± 0.022 | 0.981 ± 0.019 | 0.779 ± 0.026 | 0.895 ± 0.033          | 0.909 ± 0.041        | 0.762 ± 0.057    | 0.806 ± 0.042     | 0.248 ± 0.045     |     12 |

## Table 2 – Order Sensitivity Index by perturbation (mean)

|                                   |   shuffle_0.5s |   cut_0.5s |   shuffle_2s |   cut_2s |   shuffle_5s |   cut_5s |   shuffle_10s |   cut_10s |   reverse |   within_seg |   splice_other |   splice_same |
|:----------------------------------|---------------:|-----------:|-------------:|---------:|-------------:|---------:|--------------:|----------:|----------:|-------------:|---------------:|--------------:|
| ('carnatic', 'cnnlstm·ce')        |          0.617 |      0.084 |        0.107 |    0.014 |        0.03  |    0.007 |         0.009 |     0.003 |     0.367 |        0.494 |          0.471 |        -0.018 |
| ('carnatic', 'cnnlstm·oac')       |          0.633 |      0.074 |        0.13  |    0.013 |        0.036 |    0.005 |         0.014 |     0.002 |     0.377 |        0.48  |          0.48  |        -0.007 |
| ('carnatic', 'pcd_svm')           |          0.029 |      0.029 |        0.008 |    0.008 |        0.001 |    0.001 |         0.001 |     0.001 |     0     |        0     |          0.352 |        -0.113 |
| ('carnatic', 'pcdd_svm')          |          0.317 |      0.081 |        0.063 |    0.021 |        0.015 |    0.005 |         0.004 |     0.002 |     0.233 |        0.224 |          0.422 |        -0.057 |
| ('carnatic', 'tdms_knn')          |          0.318 |      0.049 |        0.058 |    0.011 |        0.031 |    0.003 |         0.009 |     0.006 |     0.164 |        0.222 |          0.447 |        -0.014 |
| ('carnatic', 'transformer·ce')    |          0.61  |      0.094 |        0.068 |    0.013 |        0.023 |    0.005 |         0.01  |     0.004 |     0.291 |        0.475 |          0.481 |        -0.038 |
| ('carnatic', 'transformer·oac')   |          0.826 |      0.107 |        0.181 |    0.016 |        0.045 |    0.009 |         0.014 |     0.002 |     0.294 |        0.63  |          0.524 |         0.039 |
| ('hindustani', 'cnnlstm·ce')      |          0.444 |      0.049 |        0.076 |    0.01  |        0.019 |    0.004 |         0.007 |     0.003 |     0.217 |        0.336 |          0.468 |        -0.037 |
| ('hindustani', 'cnnlstm·oac')     |          0.466 |      0.045 |        0.095 |    0.008 |        0.026 |    0.004 |         0.012 |     0.002 |     0.258 |        0.323 |          0.463 |        -0.027 |
| ('hindustani', 'pcd_svm')         |          0.012 |      0.012 |        0.004 |    0.004 |        0.001 |    0.001 |        -0     |    -0     |     0     |        0     |          0.383 |        -0.125 |
| ('hindustani', 'pcdd_svm')        |          0.192 |      0.036 |        0.02  |    0.011 |        0.001 |    0.003 |        -0     |     0.001 |     0.138 |        0.088 |          0.416 |        -0.087 |
| ('hindustani', 'tdms_knn')        |          0.207 |      0.026 |        0.039 |    0.008 |        0.014 |    0.001 |         0.003 |     0     |     0.093 |        0.133 |          0.424 |        -0.071 |
| ('hindustani', 'transformer·ce')  |          0.39  |      0.049 |        0.038 |    0.009 |        0.015 |    0.005 |         0.004 |     0.001 |     0.103 |        0.275 |          0.468 |        -0.064 |
| ('hindustani', 'transformer·oac') |          0.653 |      0.059 |        0.105 |    0.01  |        0.022 |    0.003 |         0.006 |    -0.001 |     0.103 |        0.391 |          0.489 |        -0.022 |

## Table 2b – Confidence drop by perturbation (mean)

|                                   |   shuffle_0.5s |   cut_0.5s |   shuffle_2s |   cut_2s |   shuffle_5s |   cut_5s |   shuffle_10s |   cut_10s |   reverse |   within_seg |   splice_other |   splice_same |
|:----------------------------------|---------------:|-----------:|-------------:|---------:|-------------:|---------:|--------------:|----------:|----------:|-------------:|---------------:|--------------:|
| ('carnatic', 'cnnlstm·ce')        |          0.413 |      0.081 |        0.099 |    0.015 |        0.03  |    0.006 |         0.012 |     0.003 |     0.258 |        0.351 |          0.321 |         0.009 |
| ('carnatic', 'cnnlstm·oac')       |          0.33  |      0.034 |        0.095 |    0.003 |        0.028 |    0.002 |         0.01  |    -0     |     0.215 |        0.255 |          0.265 |         0.02  |
| ('carnatic', 'pcd_svm')           |          0.009 |      0.009 |        0.002 |    0.002 |        0.001 |    0.001 |        -0     |    -0     |     0     |        0     |          0.109 |        -0.038 |
| ('carnatic', 'pcdd_svm')          |          0.121 |      0.029 |        0.022 |    0.006 |        0.005 |    0.002 |         0.001 |     0.001 |     0.091 |        0.086 |          0.147 |        -0.023 |
| ('carnatic', 'tdms_knn')          |          0.133 |      0.015 |        0.023 |    0.003 |        0.007 |    0.001 |         0.003 |     0.001 |     0.066 |        0.097 |          0.19  |        -0.008 |
| ('carnatic', 'transformer·ce')    |          0.398 |      0.077 |        0.055 |    0.011 |        0.016 |    0.004 |         0.007 |     0.003 |     0.195 |        0.324 |          0.301 |        -0.021 |
| ('carnatic', 'transformer·oac')   |          0.471 |      0.085 |        0.164 |    0.013 |        0.039 |    0.004 |         0.012 |     0.002 |     0.182 |        0.393 |          0.309 |         0.068 |
| ('hindustani', 'cnnlstm·ce')      |          0.344 |      0.049 |        0.077 |    0.009 |        0.022 |    0.004 |         0.008 |     0.002 |     0.191 |        0.27  |          0.343 |        -0.017 |
| ('hindustani', 'cnnlstm·oac')     |          0.264 |      0.015 |        0.073 |   -0     |        0.021 |   -0     |         0.007 |    -0.001 |     0.184 |        0.178 |          0.281 |        -0     |
| ('hindustani', 'pcd_svm')         |          0.006 |      0.006 |        0.002 |    0.002 |        0     |    0     |        -0     |    -0     |     0     |        0     |          0.14  |        -0.051 |
| ('hindustani', 'pcdd_svm')        |          0.081 |      0.014 |        0.007 |    0.003 |        0     |    0.001 |        -0     |    -0     |     0.055 |        0.037 |          0.162 |        -0.039 |
| ('hindustani', 'tdms_knn')        |          0.127 |      0.012 |        0.023 |    0.003 |        0.006 |    0.001 |         0.003 |     0.001 |     0.062 |        0.088 |          0.252 |        -0.044 |
| ('hindustani', 'transformer·ce')  |          0.296 |      0.041 |        0.031 |    0.007 |        0.009 |    0.003 |         0.003 |     0     |     0.086 |        0.212 |          0.324 |        -0.053 |
| ('hindustani', 'transformer·oac') |          0.464 |      0.054 |        0.12  |    0.009 |        0.026 |    0.003 |         0.007 |     0     |     0.086 |        0.317 |          0.34  |         0.016 |

## Table 3 – Order effect beyond cut artefacts, and splice effect

|                                   | excess_0.5s   | excess_2s     | excess_5s      | excess_10s     | splice_effect   |
|:----------------------------------|:--------------|:--------------|:---------------|:---------------|:----------------|
| ('carnatic', 'cnnlstm·ce')        | 0.532 ± 0.038 | 0.093 ± 0.017 | 0.023 ± 0.009  | 0.007 ± 0.006  | 0.312 ± 0.016   |
| ('carnatic', 'cnnlstm·oac')       | 0.560 ± 0.023 | 0.117 ± 0.019 | 0.031 ± 0.012  | 0.012 ± 0.006  | 0.244 ± 0.022   |
| ('carnatic', 'pcd_svm')           | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000  | 0.000 ± 0.000  | 0.146 ± 0.015   |
| ('carnatic', 'pcdd_svm')          | 0.235 ± 0.028 | 0.042 ± 0.010 | 0.010 ± 0.010  | 0.002 ± 0.005  | 0.170 ± 0.006   |
| ('carnatic', 'tdms_knn')          | 0.269 ± 0.038 | 0.047 ± 0.013 | 0.027 ± 0.014  | 0.003 ± 0.006  | 0.197 ± 0.011   |
| ('carnatic', 'transformer·ce')    | 0.516 ± 0.024 | 0.055 ± 0.009 | 0.018 ± 0.008  | 0.007 ± 0.011  | 0.321 ± 0.023   |
| ('carnatic', 'transformer·oac')   | 0.719 ± 0.087 | 0.165 ± 0.064 | 0.036 ± 0.013  | 0.012 ± 0.008  | 0.241 ± 0.021   |
| ('hindustani', 'cnnlstm·ce')      | 0.395 ± 0.031 | 0.067 ± 0.012 | 0.015 ± 0.007  | 0.004 ± 0.006  | 0.359 ± 0.018   |
| ('hindustani', 'cnnlstm·oac')     | 0.421 ± 0.029 | 0.087 ± 0.013 | 0.022 ± 0.010  | 0.010 ± 0.007  | 0.282 ± 0.027   |
| ('hindustani', 'pcd_svm')         | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000  | 0.000 ± 0.000  | 0.191 ± 0.006   |
| ('hindustani', 'pcdd_svm')        | 0.156 ± 0.024 | 0.009 ± 0.004 | -0.002 ± 0.001 | -0.001 ± 0.004 | 0.201 ± 0.014   |
| ('hindustani', 'tdms_knn')        | 0.181 ± 0.029 | 0.031 ± 0.009 | 0.013 ± 0.008  | 0.003 ± 0.003  | 0.296 ± 0.014   |
| ('hindustani', 'transformer·ce')  | 0.341 ± 0.025 | 0.029 ± 0.008 | 0.010 ± 0.009  | 0.003 ± 0.009  | 0.377 ± 0.023   |
| ('hindustani', 'transformer·oac') | 0.594 ± 0.150 | 0.096 ± 0.064 | 0.019 ± 0.007  | 0.007 ± 0.007  | 0.325 ± 0.033   |

## Table 4 – Clip accuracy by split protocol (first seed)

|                               | artist        | random_clip   | recording     |
|:------------------------------|:--------------|:--------------|:--------------|
| ('carnatic', 'cnnlstm·ce')    | 0.745 ± 0.066 | 0.862 ± 0.024 | 0.783 ± 0.028 |
| ('carnatic', 'cnnlstm·oac')   | 0.749 ± 0.047 | 0.843 ± 0.022 | 0.739 ± 0.013 |
| ('carnatic', 'pcd_svm')       | 0.490 ± 0.023 | 0.634 ± 0.008 | 0.524 ± 0.013 |
| ('hindustani', 'cnnlstm·ce')  | nan           | 0.945 ± 0.006 | 0.842 ± 0.029 |
| ('hindustani', 'cnnlstm·oac') | nan           | 0.920 ± 0.010 | 0.792 ± 0.035 |
| ('hindustani', 'pcd_svm')     | nan           | 0.822 ± 0.004 | 0.688 ± 0.030 |

## Table 5 – Ablations (CNN-LSTM, first seed)

|                                 | clip_acc      | pair_acc_statistical   |   osi_reverse |   osi_shuffle_5s |   osi_splice_other |
|:--------------------------------|:--------------|:-----------------------|--------------:|-----------------:|-------------------:|
| ('carnatic', 'ce')              | 0.783 ± 0.028 | 0.908 ± 0.022          |         0.365 |            0.031 |              0.469 |
| ('carnatic', 'ce_cuts')         | 0.797 ± 0.021 | 0.917 ± 0.019          |         0.359 |            0.024 |              0.471 |
| ('carnatic', 'oac')             | 0.739 ± 0.013 | 0.905 ± 0.021          |         0.375 |            0.036 |              0.483 |
| ('carnatic', 'oac_lam0.25')     | 0.774 ± 0.035 | 0.913 ± 0.026          |         0.365 |            0.032 |              0.478 |
| ('carnatic', 'oac_lam2')        | 0.741 ± 0.054 | 0.903 ± 0.037          |         0.373 |            0.035 |              0.486 |
| ('carnatic', 'oac_no_cuts')     | 0.730 ± 0.015 | 0.894 ± 0.023          |         0.387 |            0.041 |              0.5   |
| ('carnatic', 'oac_no_order')    | 0.744 ± 0.065 | 0.891 ± 0.050          |         0.357 |            0.032 |              0.488 |
| ('carnatic', 'oac_no_scale')    | 0.766 ± 0.028 | 0.911 ± 0.031          |         0.36  |            0.029 |              0.492 |
| ('carnatic', 'oac_seg_long')    | 0.749 ± 0.016 | 0.902 ± 0.026          |         0.389 |            0.039 |              0.5   |
| ('carnatic', 'oac_seg_short')   | 0.748 ± 0.025 | 0.903 ± 0.035          |         0.369 |            0.027 |              0.498 |
| ('carnatic', 'supcon')          | 0.771 ± 0.050 | 0.913 ± 0.034          |         0.358 |            0.031 |              0.471 |
| ('hindustani', 'ce')            | 0.842 ± 0.029 | 0.919 ± 0.040          |         0.217 |            0.016 |              0.473 |
| ('hindustani', 'ce_cuts')       | 0.854 ± 0.017 | 0.921 ± 0.041          |         0.215 |            0.015 |              0.461 |
| ('hindustani', 'oac')           | 0.792 ± 0.035 | 0.897 ± 0.048          |         0.258 |            0.031 |              0.456 |
| ('hindustani', 'oac_lam0.25')   | 0.823 ± 0.024 | 0.921 ± 0.039          |         0.238 |            0.019 |              0.463 |
| ('hindustani', 'oac_lam2')      | 0.774 ± 0.086 | 0.903 ± 0.064          |         0.246 |            0.032 |              0.466 |
| ('hindustani', 'oac_no_cuts')   | 0.797 ± 0.033 | 0.910 ± 0.032          |         0.272 |            0.025 |              0.47  |
| ('hindustani', 'oac_no_order')  | 0.850 ± 0.028 | 0.931 ± 0.039          |         0.227 |            0.019 |              0.468 |
| ('hindustani', 'oac_no_scale')  | 0.816 ± 0.023 | 0.911 ± 0.030          |         0.26  |            0.028 |              0.446 |
| ('hindustani', 'oac_seg_long')  | 0.795 ± 0.016 | 0.899 ± 0.035          |         0.246 |            0.027 |              0.461 |
| ('hindustani', 'oac_seg_short') | 0.807 ± 0.015 | 0.914 ± 0.040          |         0.266 |            0.026 |              0.457 |
| ('hindustani', 'supcon')        | 0.808 ± 0.033 | 0.910 ± 0.054          |         0.222 |            0.023 |              0.45  |

## Table 6 – Statistical-pair accuracy by clip length (s)

|                       | 15.0          | 30.0          | 60.0          | 120.0         |
|:----------------------|:--------------|:--------------|:--------------|:--------------|
| ('carnatic', 'ce')    | 0.885 ± 0.032 | 0.908 ± 0.022 | 0.924 ± 0.024 | 0.942 ± 0.013 |
| ('carnatic', 'oac')   | 0.878 ± 0.030 | 0.905 ± 0.021 | 0.921 ± 0.012 | 0.934 ± 0.029 |
| ('hindustani', 'ce')  | 0.883 ± 0.039 | 0.919 ± 0.040 | nan           | nan           |
| ('hindustani', 'oac') | 0.873 ± 0.037 | 0.897 ± 0.048 | nan           | nan           |

## Table 9 – Pairwise accuracy for each statistical hard pair (recording-disjoint)

|                                                  |   cnnlstm·ce |   cnnlstm·oac |   pcd_svm |   pcdd_svm |   tdms_knn |   transformer·ce |   transformer·oac |
|:-------------------------------------------------|-------------:|--------------:|----------:|-----------:|-----------:|-----------------:|------------------:|
| ('carnatic', 'Bhairavi – Hussēnī')               |        0.952 |         0.94  |     0.871 |      0.886 |      0.761 |            0.928 |             0.938 |
| ('carnatic', 'Bhairavi – Mukhāri')               |        0.895 |         0.888 |     0.688 |      0.724 |      0.616 |            0.858 |             0.82  |
| ('carnatic', 'Bilahari – Mōhanaṁ')               |        0.939 |         0.931 |     0.759 |      0.828 |      0.632 |            0.924 |             0.922 |
| ('carnatic', 'Bēgaḍa – Bilahari')                |        0.978 |         0.948 |     0.743 |      0.879 |      0.636 |            0.947 |             0.958 |
| ('carnatic', 'Bēgaḍa – Yadukula kāṁbōji')        |        0.96  |         0.954 |     0.719 |      0.836 |      0.622 |            0.929 |             0.94  |
| ('carnatic', 'Harikāmbhōji – Kāṁbhōji')          |        0.869 |         0.845 |     0.668 |      0.729 |      0.586 |            0.822 |             0.804 |
| ('carnatic', 'Hussēnī – Mukhāri')                |        0.941 |         0.925 |     0.76  |      0.828 |      0.612 |            0.886 |             0.875 |
| ('carnatic', 'Madhyamāvati – Śrī')               |        0.75  |         0.773 |     0.67  |      0.628 |      0.368 |            0.755 |             0.742 |
| ('carnatic', 'Mōhanaṁ – Yadukula kāṁbōji')       |        0.936 |         0.926 |     0.707 |      0.844 |      0.643 |            0.937 |             0.944 |
| ('carnatic', 'Sahānā – Sāma')                    |        0.985 |         0.977 |     0.729 |      0.876 |      0.643 |            0.976 |             0.964 |
| ('hindustani', 'Alahaiyā bilāval – Gauḍ malhār') |        0.881 |         0.839 |     0.831 |      0.747 |      0.712 |            0.87  |             0.843 |
| ('hindustani', 'Alahaiyā bilāval – Khamāj')      |        0.914 |         0.888 |     0.822 |      0.845 |      0.609 |            0.908 |             0.894 |
| ('hindustani', 'Basant – Puriyā dhanaśrī')       |        0.8   |         0.81  |     0.801 |      0.805 |      0.681 |            0.786 |             0.816 |
| ('hindustani', 'Bhūp – Hamsadhvāni')             |        0.927 |         0.899 |     0.784 |      0.895 |      0.789 |            0.92  |             0.909 |
| ('hindustani', 'Bihāg – Mārūbihāg')              |        0.913 |         0.89  |     0.872 |      0.878 |      0.764 |            0.9   |             0.916 |
| ('hindustani', 'Dēś – Gauḍ malhār')              |        0.949 |         0.954 |     0.732 |      0.889 |      0.802 |            0.898 |             0.906 |
| ('hindustani', 'Dēś – Khamāj')                   |        0.925 |         0.92  |     0.867 |      0.911 |      0.744 |            0.901 |             0.925 |
| ('hindustani', 'Gauḍ malhār – Khamāj')           |        0.956 |         0.937 |     0.831 |      0.82  |      0.771 |            0.908 |             0.905 |
| ('hindustani', 'Hamsadhvāni – Yaman kalyāṇ')     |        0.968 |         0.945 |     0.865 |      0.92  |      0.82  |            0.941 |             0.926 |
| ('hindustani', 'Mārūbihāg – Yaman kalyāṇ')       |        0.948 |         0.933 |     0.778 |      0.916 |      0.793 |            0.937 |             0.929 |

## Table 7 – Proposed (oac) versus cross-entropy (ce): paired tests

|                                                                        | ce                   | oac                  |    diff |   n_pairs |   wilcoxon_p |   mcnemar_ce_only_correct |   mcnemar_oac_only_correct |   mcnemar_p |
|:-----------------------------------------------------------------------|:---------------------|:---------------------|--------:|----------:|-------------:|--------------------------:|---------------------------:|------------:|
| ('recording', 'carnatic', 'cnnlstm', 'clip_acc@original')              | 0.7894               | 0.7348               | -0.0545 |        15 |      6e-05   |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'pair_acc_stat@original')         | 0.912                | 0.9053               | -0.0067 |        15 |      0.0466  |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'rec_acc@original')               | 0.9597               | 0.9458               | -0.0139 |        15 |      0.03221 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'silhouette_hard@original')       | 0.1861               | 0.1371               | -0.049  |        15 |      6e-05   |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'osi@shuffle_5s')                 | 0.0305               | 0.0362               |  0.0057 |        15 |      0.06372 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'osi@reverse')                    | 0.367                | 0.377                |  0.0099 |        15 |      0.08325 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'conf_drop@splice_other')         | 0.3207               | 0.2646               | -0.0562 |        15 |      6e-05   |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'cnnlstm', 'rec_acc pooled (seed 0)')        | 0.960 [0.944, 0.977] | 0.952 [0.933, 0.971] | -0.0083 |       480 |    nan       |                         9 |                          5 |     0.42395 |
| ('recording', 'carnatic', 'cnnlstm', 'rec_acc pooled (seed 1)')        | 0.965 [0.948, 0.981] | 0.946 [0.925, 0.965] | -0.0188 |       480 |    nan       |                        13 |                          4 |     0.04904 |
| ('recording', 'carnatic', 'cnnlstm', 'rec_acc pooled (seed 2)')        | 0.954 [0.935, 0.973] | 0.940 [0.919, 0.960] | -0.0146 |       480 |    nan       |                        14 |                          7 |     0.18925 |
| ('recording', 'carnatic', 'transformer', 'clip_acc@original')          | 0.7394               | 0.7045               | -0.0349 |        15 |      0.04791 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'pair_acc_stat@original')     | 0.8856               | 0.8784               | -0.0073 |        15 |      0.48871 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'rec_acc@original')           | 0.959                | 0.9458               | -0.0132 |        15 |      0.14118 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'silhouette_hard@original')   | 0.1629               | 0.1069               | -0.056  |        15 |      0.00116 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'osi@shuffle_5s')             | 0.0231               | 0.0446               |  0.0215 |        15 |      0.00031 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'osi@reverse')                | 0.2913               | 0.2943               |  0.0031 |        15 |      0.76154 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'conf_drop@splice_other')     | 0.3007               | 0.3095               |  0.0088 |        15 |      0.45428 |                       nan |                        nan |   nan       |
| ('recording', 'carnatic', 'transformer', 'rec_acc pooled (seed 0)')    | 0.958 [0.940, 0.975] | 0.942 [0.921, 0.960] | -0.0167 |       480 |    nan       |                        12 |                          4 |     0.07681 |
| ('recording', 'carnatic', 'transformer', 'rec_acc pooled (seed 1)')    | 0.950 [0.929, 0.969] | 0.944 [0.923, 0.963] | -0.0062 |       480 |    nan       |                        14 |                         11 |     0.69004 |
| ('recording', 'carnatic', 'transformer', 'rec_acc pooled (seed 2)')    | 0.969 [0.952, 0.983] | 0.952 [0.933, 0.969] | -0.0167 |       480 |    nan       |                        10 |                          2 |     0.03857 |
| ('recording', 'hindustani', 'cnnlstm', 'clip_acc@original')            | 0.8445               | 0.8081               | -0.0364 |        15 |      0.00632 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'pair_acc_stat@original')       | 0.9178               | 0.9014               | -0.0165 |        15 |      0.00336 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'rec_acc@original')             | 0.9767               | 0.9644               | -0.0122 |        15 |      0.20981 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'silhouette_hard@original')     | 0.3163               | 0.2413               | -0.075  |        15 |      0.00043 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'osi@shuffle_5s')               | 0.0189               | 0.0265               |  0.0075 |        15 |      0.03534 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'osi@reverse')                  | 0.2172               | 0.2579               |  0.0407 |        15 |      6e-05   |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'conf_drop@splice_other')       | 0.3427               | 0.2813               | -0.0614 |        15 |      6e-05   |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'cnnlstm', 'rec_acc pooled (seed 0)')      | 0.977 [0.960, 0.993] | 0.943 [0.917, 0.970] | -0.0333 |       300 |    nan       |                        13 |                          3 |     0.02127 |
| ('recording', 'hindustani', 'cnnlstm', 'rec_acc pooled (seed 1)')      | 0.973 [0.953, 0.990] | 0.980 [0.963, 0.993] |  0.0067 |       300 |    nan       |                         1 |                          3 |     0.625   |
| ('recording', 'hindustani', 'cnnlstm', 'rec_acc pooled (seed 2)')      | 0.980 [0.963, 0.993] | 0.970 [0.947, 0.987] | -0.01   |       300 |    nan       |                         5 |                          2 |     0.45312 |
| ('recording', 'hindustani', 'transformer', 'clip_acc@original')        | 0.8125               | 0.7932               | -0.0193 |        12 |      0.24023 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'pair_acc_stat@original')   | 0.8951               | 0.895                | -0.0001 |        12 |      0.76465 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'rec_acc@original')         | 0.9792               | 0.9806               |  0.0014 |        12 |      0.97656 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'silhouette_hard@original') | 0.3146               | 0.2477               | -0.0669 |        12 |      0.01221 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'osi@shuffle_5s')           | 0.0154               | 0.0222               |  0.0067 |        12 |      0.17627 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'osi@reverse')              | 0.1033               | 0.1031               | -0.0002 |        12 |      0.62207 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'conf_drop@splice_other')   | 0.324                | 0.3401               |  0.0161 |        12 |      0.51855 |                       nan |                        nan |   nan       |
| ('recording', 'hindustani', 'transformer', 'rec_acc pooled (seed 0)')  | 0.971 [0.950, 0.992] | 0.983 [0.967, 0.996] |  0.0125 |       240 |    nan       |                         2 |                          5 |     0.45312 |
| ('recording', 'hindustani', 'transformer', 'rec_acc pooled (seed 1)')  | 0.983 [0.963, 0.996] | 0.983 [0.963, 0.996] |  0      |       240 |    nan       |                         3 |                          3 |     1       |
| ('recording', 'hindustani', 'transformer', 'rec_acc pooled (seed 2)')  | 0.983 [0.967, 0.996] | 0.975 [0.954, 0.992] | -0.0083 |       240 |    nan       |                         2 |                          0 |     0.5     |
