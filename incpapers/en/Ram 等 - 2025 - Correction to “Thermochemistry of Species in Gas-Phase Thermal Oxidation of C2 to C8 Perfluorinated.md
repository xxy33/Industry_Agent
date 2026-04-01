## Page 1

Correction to "Thermochemistry of Species in Gas-Phase Thermal Oxidation of \(C_2\) to \(C_8\) Perfluorinated Carboxylic Acids"

Hrishikesh Ram, Thomas P. Sadej, C. Claire Murphy, Tim J. Mallo, and Phillip R. Westmoreland*

J. Phys. Chem. A 2024, 128 (7), 1313–1326. DOI: 10.1021/acs.jpca.3c06937

Cite This: J. Phys. Chem. A 2025, 129, 3176–3182

ACCESS | Metrics & More | Article Recommendations | Supporting Information

It was recently brought to our attention that a discrepancy exists between some of this paper's computed enthalpies of formation with respect to previous literature for small PFAS molecules. The conclusions and most details of the paper remain unchanged, but selected enthalpies of formation must be corrected. Parallel corrections are provided for our related later paper, "Thermochemistry of Species in Gas-Phase Thermal Oxidation of \(C_2\) to \(C_8\) Perfluorinated Sulfonic Acids with Extrapolation to \(C_{16}\)". J. Phys. Chem. A 2024, 128 (17), 3387–3395, doi 10.1021/acs.jpca.4c01208. We thank Nora Khalil and Professor Richard West for their role in alerting the authors to this error.

Figure 6. Fit and extrapolation of \(\Delta H_{298K}\) of the PF#acid family of PFCAs (kcal mol\(^{-1}\)).

## Page 2

Our re-examination revealed that the values of \(\Delta_f H_{298K}^\circ\) obtained from quantum chemistry had been reported relative to the enthalpy of formation at 0 K (\(\Delta_f H_{0K}^\circ\)) as \(\Delta_f H_{0K}^\circ + H(298K) - H(0K) = \Delta_f H_{0K}^\circ + \int_{0K}^{298K} C_p^\circ(T) dT\) instead of the enthalpy of formation relative to the reference elements in their standard states at 298 K (\(\Delta_f H_{298K}^\circ\)). Items affected by this error are Figures 6 and 8, Figures 10–14, column 4 of Table 4, column 3 of Table 5, column 2 of Table 6, and the fitted thermochemistry in CHEMKIN-format and Cantera-format NASA polynomials. The authors regret this error and provide the complete, corrected figures and tables below. Comparison tables of old vs new, corrected values are given in the Supporting Information.

Note that the values of \(\Delta_f H_{298K}^\circ\) of species for which we have used literature thermochemistry (e.g., Extended Third Millennium Database) have not changed. For usage, the refitted NASA polynomials are provided in the Supporting Information to this correction using the same formats as previously reported. In Figures 6 and 8, the applicability of group additivity is reaffirmed, and the recommended group increment of the \(-CF_2-\) group has changed to approximately \(-98.4\) kcal mol\(^{-1}\).

## Page 3

Figure 12. \(D_{298K}^c\) values of interest (kcal mol\(^{-1}\)) in the \(C_7\) perfluorinated \(\alpha\)-olefin ("PF7ene").

Figure 13. \(D_{298K}^c\) values of interest (kcal mol\(^{-1}\)) in the \(C_7\) perfluorinated acyl fluoride ("PF7acylF").

Figure 14. Comparison of reaction equilibria for dissociations in the \(C_7\) acyl fluoride and \(C_7 \alpha\)-olefin over a small range of combustion temperatures.

Accordingly, Table 6 has been corrected for extrapolated enthalpies of formation up to \(C_{16}\). Corrected values of bond dissociation enthalpies have changed slightly, but the conclusions regarding relative trends and expected relative equilibria have not changed. Furthermore, in Table 5, comparisons to the work of Bozzelli and co-workers\(^5\) (which used weighted averages of various quantum chemistry and DFT methods and error-canceling reactions schemes) now exhibit mean absolute deviations of 1.7 kcal mol\(^{-1}\), whereas the comparisons to Altarawneh and co-workers\(^2\) (which used the M06-2X/6-311G(d,p) level, shown to possess large error in \(\Delta_f H_{0K}^\circ\) by our benchmarking) now exhibit mean absolute deviations of 10.6 kcal mol\(^{-1}\), further illustrating the benefits of using more comprehensive and robust quantum chemistry in obtaining enthalpies.

Maintaining our intent to report the best thermochemistry we were able to compute, we found that the usage of our thermochemistry database in training predictive models would benefit from a second internally consistent data set with respect to the methods used to obtain the enthalpies of formation. For this reason, we also report the set of enthalpies of formation at 298 K computed entirely at M06-2X-D3(0)/def2-QZVPP, shown in the tables of comparison in the Supporting Information. Refitted NASA polynomials with high- and low-temperature \(a_5\) coefficients are provided in the Supporting Information as well.

## Page 4

Table 4. Reported Best Values of \(\Delta_{H_{0K}}^{\mathrm{Fe}}\) \(\Delta_{H_{298K}}^{\mathrm{Fe}}\) \(S_{298K}^{\mathrm{Fe}}\) \(C_p^{\mathrm{Fe}}(T)\) (cal/mol*K)

| Species | Data Source | \(\Delta_{H_{0K}}^{\mathrm{Fe}}\) (kcal/mol) | \(\Delta_{H_{298K}}^{\mathrm{Fe}}\) (kcal/mol) | \(S_{298K}^{\mathrm{Fe}}\) (cal/mol*K) | 300 K | 400 K | 500 K | 600 K | 800 K | 1000 K | 1500 K | 2000 K |
|---------|-------------|-------------------------------|-------------------------------|-------------------------------|-------|-------|-------|-------|-------|-------|-------|
| Hr      | GBR3M/ATcT | 51.63<sup>c</sup> | 52.10 | 27.42 | 4.97 | 4.97 | 4.97 | 4.97 | 4.97 | 4.97 | 4.97 | 4.97 |
| H2      | GBR3M/ATcT | 0.00<sup>c</sup> | 0.00 | 31.23 | 6.90 | 7.00 | 7.00 | 6.99 | 7.08 | 7.21 | 7.73 | 8.17 |
| O       | GBR3M/ATcT | 59.00<sup>c</sup> | 59.55 | 38.49 | 5.23 | 5.13 | 5.08 | 5.05 | 5.02 | 5.00 | 4.98 | 4.98 |
| O2      | GBR3M/ATcT | 0.00<sup>c</sup> | 0.00 | 49.03 | 7.02 | 7.20 | 7.43 | 7.67 | 8.07 | 8.34 | 8.73 | 9.05 |
| OHr     | GBR3M/ATcT | 8.91<sup>c</sup> | 8.91 | 43.91 | 7.14 | 7.07 | 7.05 | 7.06 | 7.15 | 7.34 | 7.88 | 8.30 |
| H2O     | GBR3M/ATcT | -57.10<sup>c</sup> | -57.80 | 45.13 | 8.03 | 8.19 | 8.42 | 8.68 | 9.26 | 9.87 | 11.31 | 12.35 |
| HO2r    | GBR3M/ATcT | 3.62<sup>c</sup> | 2.94 | 54.76 | 8.35 | 8.89 | 9.47 | 10.00 | 10.77 | 11.38 | 12.48 | 13.33 |
| H2O2    | GBR3M/ATcT | -30.93<sup>c</sup> | -32.48 | 56.06 | 10.15 | 11.09 | 11.99 | 12.79 | 13.99 | 14.95 | 16.59 | 17.68 |
| Fr      | GBR3M/ATcT | 18.46<sup>c</sup> | 18.97 | 37.94 | 5.44 | 5.38 | 5.29 | 5.21 | 5.13 | 5.08 | 5.02 | 5.00 |
| F2      | GBR3M/ATcT | 0.00<sup>c</sup> | 0.00 | 48.47 | 7.49 | 7.87 | 8.18 | 8.42 | 8.69 | 8.87 | 9.18 | 9.30 |
| HF      | GBR3M/ATcT | -65.17<sup>c</sup> | -65.22 | 41.53 | 6.96 | 6.97 | 6.97 | 6.99 | 7.06 | 7.21 | 7.72 | 8.12 |
| CO      | GBR3M/ATcT | -27.20<sup>c</sup> | -26.42 | 47.24 | 6.97 | 7.02 | 7.12 | 7.27 | 7.62 | 7.93 | 8.40 | 8.67 |
| CO2     | GBR3M/ATcT | -93.96<sup>c</sup> | -94.05 | 51.10 | 8.90 | 9.87 | 10.66 | 11.32 | 12.29 | 12.98 | 13.92 | 14.45 |
| HOCOr  | GBR3M/ATcT | -43.30<sup>c</sup> | -43.34 | 60.17 | 10.45 | 11.81 | 13.00 | 13.98 | 15.39 | 16.39 | 17.81 | 18.63 |
| HCOO<sub>r</sub> | GBR3M/ATcT | -30.08<sup>c</sup> | -29.89 | 61.00 | 10.05 | 11.04 | 12.09 | 13.09 | 14.71 | 15.97 | 17.90 | 19.02 |
| CH4     | GBR3M/ATcT | -15.91<sup>c</sup> | -17.83 | 44.54 | 8.55 | 9.69 | 11.11 | 12.61 | 15.31 | 17.62 | 21.62 | 24.30 |
| CF2s    | GBR3M/ATcT | -46.34<sup>c</sup> | -46.21 | 57.56 | 9.32 | 10.25 | 11.08 | 11.73 | 12.50 | 12.96 | 13.44 | 13.67 |
| CF2t    | GBR3M/ATcT | 10.35<sup>c</sup> | 10.53 | 60.03 | 9.58 | 10.41 | 11.14 | 11.73 | 12.48 | 12.93 | 13.41 | 13.66 |
| CF3r    | GBR3M/ATcT | -111.12<sup>c</sup> | -112.10 | 63.22 | 11.90 | 13.68 | 15.10 | 16.18 | 17.50 | 18.26 | 19.06 | 19.47 |
| CF4     | GBR3M/ATcT | -221.74<sup>c</sup> | -223.02 | 62.49 | 14.65 | 17.27 | 19.28 | 20.76 | 22.58 | 23.62 | 24.72 | 25.28 |
| CHF2r   | GBR3M/ATcT | -57.34<sup>d</sup> | -57.10 | 61.66 | 10.32 | 11.70 | 13.02 | 14.14 | 15.66 | 16.71 | 18.08 | 18.84 |
| CH2F2   | GBR3M/ATcT | -105.97<sup>c</sup> | -108.20 | 58.88 | 10.28 | 12.16 | 14.06 | 15.76 | 18.23 | 20.00 | 22.45 | 23.85 |
| CHF3    | GBR3M/ATcT | -164.76<sup>c</sup> | -166.69 | 61.99 | 12.27 | 14.56 | 16.56 | 18.19 | 20.36 | 21.78 | 23.56 | 24.55 |
| CFO<sub>r</sub> | GBR3M/ATcT | -42.22<sup>c</sup> | -42.14 | 59.51 | 9.31 | 10.08 | 10.75 | 11.30 | 12.09 | 12.60 | 13.22 | 13.54 |
| CF2O    | GBR3M/ATcT | -144.21<sup>c</sup> |

## Page 5

Table 4. continued

| Species | Data Source | \(\Delta H_{f,0}^\circ\) (kcal/mol) | \(\Delta H_{f,298}^\circ\) (kcal/mol) | \(S_{298}^\circ\) (cal/mol*K) | 300 K | 400 K | 500 K | 600 K | 800 K | 1000 K | 1500 K | 2000 K |
|--------|-------------|--------------------------|-----------------------------|------------------------|-------|-------|-------|-------|-------|-------|-------|-------|
| PF2ol   | This Work  | -314.74                  | -317.32                     | 81.38                   | 26.70 | 31.24 | 34.59 | 37.04 | 40.21 | 42.13 | 44.67 | 45.73 |
| PF2s    | This Work  | -121.99<sup>d</sup>           | -121.51                     | 74.20                   | 18.48 | 21.34 | 23.50 | 25.10 | 27.15 | 28.29 | 29.64 | 30.10 |
| CF3COr  | This Work  | -143.74<sup>d</sup>           | -145.19                     | 74.92                   | 18.35 | 21.08 | 23.15 | 24.69 | 26.71 | 27.91 | 29.41 | 29.96 |
| CHF2CO2 | This Work  | -128.25                  | -129.68                     | 76.44                   | 21.84 | 24.49 | 26.64 | 29.68 | 31.54 | 34.03 | 35.07 |
| HOCF2CO | This Work  | -140.46                  | -141.72                     | 74.70                   | 19.66 | 22.71 | 25.05 | 26.83 | 29.26 | 30.81 | 32.97 | 33.96 |
| rCF2CFO | This Work  | -145.08<sup>d</sup>           | -145.73                     | 75.73                   | 19.10 | 21.78 | 23.83 | 25.41 | 27.57 | 28.94 | 30.66 | 31.20 |
| rCF2COOH | This Work  | -144.24                  | -145.44                     | 77.13                   | 19.90 | 23.15 | 25.79 | 27.91 | 30.92 | 32.79 | 35.11 | 35.85 |
| PF3-1ne | This Work  | -271.15                  | -272.56                     | 88.05                   | 28.68 | 33.10 | 36.45 | 38.96 | 42.26 | 44.19 | 46.57 | 47.40 |
| PF3-1H  | This Work  | -361.07                  | -363.93                     | 91.52                   | 32.12 | 38.01 | 42.63 | 46.18 | 50.90 | 53.58 | 56.82 | 57.93 |
| PF3acid | This Work  | -342.29                  | -344.93                     | 91.15                   | 32.64 | 38.29 | 42.61 | 45.90 | 50.27 | 52.88 | 56.17 | 57.37 |
| PF3acylF | This Work  | -341.16                  | -342.95                     | 91.06                   | 32.22 | 37.34 | 41.09 | 43.83 | 47.27 | 49.26 | 51.63 | 52.40 |
| PF3alkane | This Work  | -416.22                  | -418.72                     | 93.30                   | 34.95 | 41.00 | 45.58 | 48.97 | 53.24 | 55.53 | 58.06 | 58.72 |
| PF3alkylr | This Work  | -313.33                  | -315.09                     | 93.41                   | 32.70 | 37.90 | 41.72 | 44.49 | 47.93 | 49.84 | 52.00 | 52.62 |
| PF3carboxylr | This Work  | -283.99                  | -285.59                     | 93.74                   | 31.77 | 36.97 | 40.81 | 43.62 | 47.16 | 49.19 | 51.61 | 52.40 |
| PF3COr  | This Work  | -244.63                  | -245.68                     | 89.11                   | 28.78 | 32.99 | 36.16 | 38.52 | 41.60 | 43.43 | 45.67 | 46.46 |
| PF3diol | This Work  | -406.77                  | -410.72                     | 93.16                   | 38.00 | 45.13 | 50.31 | 54.06 | 58.81 | 61.64 | 65.28 | 66.73 |
| PF3lactone | This Work  | -241.43                  | -242.90                     | 86.93                   | 28.13 | 32.90 | 36.41 | 38.98 | 42.26 | 44.18 | 46.54 | 47.38 |
| PF3ol   | This Work  | -412.03                  | -415.14                     | 94.36                   | 35.89 | 42.40 | 47.31 | 50.97 | 55.68 | 58.37 | 61.60 | 62.69 |
| PF 3s   | This Work  | -219.25                  | -220.37                     | 87.00                   | 28.87 | 33.62 | 37.20 | 39.83 | 43.11 | 44.83 | 46.67 | 47.12 |
| PFallylr | This Work  | -172.23                  | -172.50                     | 88.50                   | 27.17 | 30.76 | 33.55 | 35.70 | 38.59 | 40.28 | 42.24 | 42.77 |
| rPF3acid | This Work  | -237.97                  | -239.81                     | 91.22                   | 28.66 | 33.40 | 37.20 | 40.21 | 44.39 | 46.92 | 50.18 | 51.42 |
| rPF3acylF | This Work  | -236.99                  | -238.02                     | 90.24                   | 28.65 | 33.10 | 36.39 | 38.80 | 41.87 | 43.65 | 45.81 | 46.53 |
| PF4-1ne | This Work  | -370.37                  | -372.29                     | 101.25                  | 39.15 | 45.40 | 50.03 | 53.41 | 57.72 | 60.19 | 63.12 | 64.06 |
| PF4-1H  | This Work  | -458.49                  | -461.91                     | 102.97                  | 43.47 | 51.29 | 57.17 | 61.53 | 67.07 | 70.15 | 73.71 | 74.79 |
| PF4acid | This Work  | -440.28                  | -443.46                     | 104.02                   | 43.16 | 50.44 | 56.00 | 60.18 | 65.68 | 68.89 | 72.81 | 74.12 |
| PF4acylF | This Work  | -439.10                  | -441.42                     | 103.27                  | 42.92 | 49.92 | 55.00 | 58.65 | 63.14 | 65.65 | 68.50 | 69.30 |
| PF4alkane | This Work  | -513.70                  | -516.74                     | 105.01                   | 43.60 | 53.96 | 59.80 | 64.04 | 69.24 | 72.01 | 74.96 | 75.64 |
| PF4alkylr | This Work  | -411.86                  | -414.15                     | 106.17                   | 43.01 | 49.87 | 54.98 | 58.72 | 63.40 | 65.95 | 68.78

## Page 6

Table 4. continued

| Species | Data Source | \(\Delta H_{f,0}^\circ\) (kcal/mol) | \(\Delta H_{f,298K}^\circ\) (kcal/mol) | \(S_{298K}^\circ\) (cal/mol\(^\circ\)K) | 300 K | 400 K | 500 K | 600 K | 800 K | 1000 K | 1500 K | 2000 K |
|---------|-------------|------------------------------|--------------------------------|---------------------------------|-------|-------|-------|-------|-------|-------|-------|-------|
| PF6COr  | This Work  | -537.23                      | -540.04                          | 124.36                           | 59.79 | 69.27 | 76.29 | 81.43 | 87.88 | 91.49 | 95.55 | 96.67 |
| PF6diol  | This Work  | -704.97                      | -710.65                          | 126.55                           | 67.55 | 80.18 | 89.94 | 97.35 | 106.87 | 112.00 | 117.61 | 119.02 |
| PF6lactone | This Work  | -538.68                      | -541.85                          | 122.01                           | 58.18 | 68.82 | 76.85 | 82.77 | 90.09 | 93.86 | 97.72 | 98.48 |
| PF6ol    | This Work  | -707.55                      | -712.47                          | 125.91                           | 66.55 | 78.84 | 88.28 | 95.38 | 104.37 | 109.05 | 113.88 | 114.83 |
| PF6s     | This Work  | -513.93                      | -516.85                          | 122.45                           | 60.43 | 70.55 | 77.83 | 82.98 | 89.19 | 92.54 | 96.14 | 96.99 |
| rPF6-1ene | This Work  | -464.96                      | -467.28                          | 122.64                           | 57.06 | 66.42 | 73.13 | 77.90 | 83.72 | 86.98 | 90.65 | 91.67 |
| rPF6acid | This Work  | -534.74                      | -538.34                          | 125.41                           | 60.41 | 70.74 | 78.47 | 84.17 | 91.43 | 95.53 | 100.26 | 101.66 |
| rPF6acylF | This Work  | -531.95                      | -534.69                          | 125.47                           | 60.24 | 70.38 | 77.70 | 82.89 | 89.15 | 92.51 | 96.12 | 96.96 |
| PF7-1ene | This Work  | -666.21                      | -669.82                          | 134.88                           | 69.60 | 81.67 | 90.66 | 97.24 | 105.38 | 109.66 | 114.13 | 115.09 |
| PF7-1ene1r | This Work  | -560.30                      | -563.31                          | 130.88                           | 65.93 | 77.70 | 86.49 | 92.91 | 100.73 | 104.66 | 108.48 | 109.05 |
| PF7-1ene2r | This Work  | -568.13                      | -571.16                          | 132.49                           | 65.31 | 77.02 | 85.63 | 91.85 | 99.41 | 103.35 | 107.41 | 108.23 |
| PF7-1ene3r | This Work  | -581.90                      | -584.79                          | 132.24                           | 66.40 | 77.82 | 86.49 | 92.97 | 101.18 | 105.60 | 110.34 | 111.42 |
| PF7-1ene4r | This Work  | -572.31                      | -575.07                          | 138.65                           | 66.70 | 77.62 | 85.84 | 91.92 | 99.62 | 103.86 | 108.54 | 109.77 |
| PF7-1ene5r | This Work  | -573.36                      | -576.10                          | 138.05                           | 66.85 | 77.98 | 86.27 | 92.36 | 99.96 | 104.07 | 108.55 | 109.66 |
| PF7-1ene6r | This Work  | -570.64                      | -573.48                          | 136.00                           | 67.07 | 77.97 | 85.93 | 91.66 | 98.79 | 102.80 | 107.32 | 108.56 |
| PF7-1H    | This Work  | -752.96                      | -758.15                          | 133.96                           | 72.68 | 86.31 | 96.92 | 105.00 | 115.40 | 120.92 | 126.52 | 127.46 |
| PF7acid   | This Work  | -736.22                      | -741.15                          | 136.47                           | 72.95 | 86.04 | 96.06 | 103.60 | 113.28 | 118.55 | 124.24 | 125.56 |
| PF7acylF | This Work  | -733.65                      | -737.70                          | 136.67                           | 72.66 | 85.42 | 95.02 | 102.09 | 110.87 | 115.43 | 120.05 | 120.88 |
| PF7acylF2r | This Work  | -646.64                      | -650.06                          | 134.93                           | 69.28 | 81.43 | 90.59 | 97.40 | 106.02 | 110.70 | 115.40 | 116.10 |
| PF7acylF3r | This Work  | -639.58                      | -642.89                          | 136.41                           | 70.39 | 82.71 | 91.62 | 97.94 | 105.48 | 109.38 | 113.33 | 114.05 |
| PF7acylF4r | This Work  | -640.54                      | -643.67                          | 141.91                           | 69.13 | 80.20 | 88.51 | 94.66 | 102.49 | 106.85 | 111.79 | 113.17 |
| PF7acylF5r | This Work  | -640.27                      | -643.42                          | 139.74                           | 70.23 | 81.89 | 90.35 | 96.41 | 103.82 | 107.87 | 112.29 | 113.40 |
| PF7acylF6r | This Work  | -638.10                      | -641.38                          | 137.64                           | 70.32 | 82.07 | 90.59 | 96.68 | 104.12 | 108.20 | 112.66 | 113.77 |
| PF7alkane | This Work  | -807.88                      | -812.71                          | 135.89                           | 75.42 | 89.25 | 99.84 | 107.77 | 117.72 | 122.80 | 127.62 | 128.12 |
| PF7alkylr | This Work  | -704.76                      | -708.35                          | 138.14                           | 73.00 | 85.93 | 95.74 | 103.00 | 111.99 | 116.52 | 120.88 | 121.46 |
| PF7carboxyl | This Work  | -672.42                      | -676.28                          | 138.68                           | 73.11 | 85.69 | 95.17 | 102.18 | 110.93 | 115.51 | 120.15 | 120.97 |
| PF7COr   | This Work  | -635.00                      | -638.39                          | 134.74                           | 70.09 | 81.97 | 90.63 | 96.84 | 104.42 | 108.50 | 112.86 | 113.88 |
| PF7diol   | This Work  | -802.75                      | -809.00                          | 136.31                           | 77.55 | 92.05 | 103.25 | 111

## Page 7

Table 5. Comparisons of Thermochemistry with Available Literature

| Species                  | \(\Delta H_{298}^\circ\) | \(S_{298}^\circ\) | \(C_{p,300}^\circ\) | \(\Delta H_{298}^\circ\) | \(S_{298}^\circ\) | \(C_{p,300}^\circ\) | ref |
|-------------------------|---------------------|----------------|------------------|------------------|----------------|----------------|-----|
| CF\(_3\)COOH              | -245.4             | 78.3           | 21.6             | -246.0           | 81.2            | 22.5          | 5   |
| CF\(_3\)COO                | -184.7             | 80.1           | 21.1             | -182.7           | 82.3            | 21.7          | 5   |
| \(^\bullet\)CF\(_2\)COOH       | -145.4             | 77.1           | 19.9             | -147.8           | 76.9            | 20.9          | 5   |
| CF\(_3\)CFO               | -243.7             | 78.2           | 21.5             | -245.8           | 86.8            | 21.3          | 6   |
| CF\(_3\)(CO)\(^\bullet\)     | -144.6             | 74.9           | 18.4             | -143.9           | 75.6            | 19.4          | 6   |
| \(^\bullet\)CF\(_2\)CFO         | -145.7             | 75.7           | 19.1             | -148.5           | 76.4            | 19.5          | 6   |
| CF\(_3\)CF\(_2\)COOH        | -344.9             | 91.2           | 32.6             | -346.2           | 98.0            | 33.1          | 5   |
| CF\(_3\)CF\(_2\)COO\(^\bullet\)  | -285.6             | 93.7           | 31.8             | -283.6           | 98.2            | 33.1          | 5   |
| CF\(_3\)CF\(_2\)CFO         | -343.0             | 91.1           | 32.2             | -344.7           | 107.8           | 32.2          | 6   |
| CF\(_3\)(CF\(_2\))\(_2\)CF\(_3\) | -516.7             | 105.0          | 46.1             | -510.9           | 114.8           | 45.4          | 2   |
| CF\(_3\)(CF\(_2\))\(_2\)CF\(_2\)* | -414.1             | 106.2          | 43.0             | -403.0           | 110.6           | 42.3          | 2   |
| CF\(_3\)(CF\(_2\))\(_2\)CFO     | -441.4             | 103.3          | 42.9             | -425.5           | 111.0           | 41.8          | 2   |
| CF\(_3\)(CF\(_2\))\(_2\)CF\(_2\)OH | -513.2             | 105.7          | 47.5             | -521.0           | 115.7           | 48.1          | 2   |
| CF\(_3\)(CF\(_2\))\(_3\)COOH   | -544.4             | 114.4          | 52.8             | -533.2           | 124.7           | 53.1          | 2   |
| CF\(_3\)(CF\(_2\))\(_3\)COO\(^\bullet\) | -479.5             | 115.6          | 52.9             | -473.4           | 125.1           | 52.4          | 2   |
| CF\(_3\)(CF\(_2\))\(_2\)CFOCO   | -443.4             | 110.6          | 48.2             | -427.0           | 117.6           | 47.6          | 2   |
| CF\(_3\)(CF\(_2\))\(_3\)CF(OH)\(_2\) | -612.3             | 115.4          | 57.6             | -623.0           | 128.8           | 58.8          | 2   |

Table 6. Extrapolated Enthalpies and Entropies at 298 K

| Species ID | \(\Delta H_{298}^\circ\) (kcal mol\(^{-1}\)) | \(S_{298}^\circ\) (cal mol\(^{-1}\) K\(^{-1}\)) |
|-----------|--------------------------------------|-------------------------------------|
| PF(9)acid | -937.9                               | 158.6                               |
| PF(10)acid | -1036.3                              | 169.6                               |
| PF(11)acid | -1134.6                              | 180.7                               |
| PF(12)acid | -1233.0                              | 191.7                               |
| PF(13)acid | -1331.4                              | 202.8                               |
| PF(14)acid | -1429.7                              | 213.8                               |
| PF(15)acid | -1528.1                              | 224.9                               |
| PF(16)acid | -1626.5                              | 235.9                               |
| PF(9)alkane | -1009.4                              | 160.1                               |
| PF(10)alkane | -1107.8                             | 171.5                               |
| PF(11)alkane | -1206.2                             | 182.9                               |
| PF(12)alkane | -1304.5                             | 194.3                               |
| PF(13)alkane | -1402.9                             | 205.7                               |
| PF(14)alkane | -1501.2                             | 217.1                               |
| PF(15)alkane | -1599.6                             | 228.5                               |
| PF(16)alkane | -1697.9                             | 239.9                               |

http://garfield.chem.elte.hu/Burcat/burcat.html (accessed 9/23/2023).

(5) Snitsiriwat, S.; Hudzik, J. M.; Chaisaward, K.; Stoler, L. R.; Bozzelli, J. W. Thermodynamic Properties: Enthalpy, Entropy, Heat Capacity, and Bond Energies of Fluorinated Carboxylic Acids. J. Phys. Chem. A 2022, 126 (1), 3–15.

(6) Purnell, D. L., Jr.; Bozzelli, J. W. Thermochemical Properties: Enthalpy, Entropy, and Heat Capacity of C2–C3 Fluorinated Aldehydes. Radicals and Fluorocarbon Group Additivity. J. Phys. Chem. A 2019, 123 (3), 650–665.

ASSOCIATED CONTENT

Supporting Information

The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acs.jpca.5c01422.

Corrected .dat and .yaml files and excerpts of corrected Tables 4–6 given in the Correction (ZIP)

REFERENCES

(1) Sharma, S.; Abeywardene, K.; Goldsmith, C. F. Theory-Based Mechanism for Fluoromethane Combustion I: Thermochemistry and Abstraction Reactions. J. Phys. Chem. A 2023, 127 (6), 1499–1511.

(2) Altarawneh, M.; Almatarneh, M. H.; Dlugogorski, B. Z. Thermal decomposition of perfluorinated carboxylic acids: Kinetic model and theoretical requirements for PFAS incineration. Chemosphere 2022, 286, No. 131685.

(3) Ruscic, B.; Bross, D. H. Active Thermochemical Tables (ATcT); Argonne National Laboratory, https://atct.anl.gov.

(4) Goos, E.; Burcat, A.; Ruscic, B. Extended Third Millenium Ideal Gas Thermochemical Database with updates from Active Thermochemical Tables, 2016, http://burcat.technion.ac.il/dir, mirrored at

