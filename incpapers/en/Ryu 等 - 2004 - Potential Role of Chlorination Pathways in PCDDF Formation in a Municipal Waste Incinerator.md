## Page 1

Potential Role of Chlorination Pathways in PCDD/F Formation in a Municipal Waste Incinerator

JAE-YONG RYU,†
JAMES A. MULHOLLAND,*,†
JAMES E. DUNN,# FUKUYA IIINO,† AND BRIAN K. GULLETT§

Environmental Engineering, Georgia Institute of Technology, 311 Ferst Drive, Atlanta, Georgia 30332, Department of Mathematical Sciences, University of Arkansas, Fayetteville, Arkansas 72701, Civil and Environmental Engineering, University of Connecticut, 261 Glenbrook Road, Storrs, Connecticut 06269, and U.S. Environmental Protection Agency, E305-01, Office of Research and Development, National Risk Management Research Laboratory, Research Triangle Park, North Carolina 27711

The role of chlorination reactions in the formation of polychlorinated dibenzo-\(p\)-dioxins (PCDDs) and dibenzofurans (PCDFs) in a municipal waste incinerator was assessed by comparing predicted chlorination isomer patterns with incinerator flue gas measurements. Complete distributions of PCDD and PCDF congeners were obtained from a stokertype municipal waste incinerator operated under 13 test conditions. Samples were collected from the flue gas prior to the gas cleaning system. While total PCDD/F yields varied by a factor of 5 to 6, the distributions of congeners were similar. A conditional probability model, dependent only on the observed distribution of monochlorinated isomers, was developed to predict the distributions of polychlorinated isomers formed by chlorination of dibenzo-\(p\)-dioxin (DD) and dibenzofuran (DF). Agreement between predicted and measured PCDF isomer distributions was high for all homologues, supporting the hypothesis that DF chlorination can play an important role in the formation of PCDF byproducts. The PCDD isomer distributions, on the other hand, did not agree well with model predictions, suggesting that DD chlorination was not a dominant PCDD formation mechanism at this incinerator. This work demonstrates the use of PCDD/F isomer patterns for testing formation mechanism hypotheses, and the findings are consistent with those from other municipal waste combustion studies.

Introduction

Treatment of organic wastes in municipal waste incinerators produces complete combustion products such as \(CO_2\), \(H_2O\), and HCl. However, trace amounts of toxic combustion byproducts, such as polychlorinated biphenyls (PCBs), naphthalenes (PCNs), dibenzo-\(p\)-dioxins (PCDDs), and dibenzofurans (PCDFs), can be formed. Numerous studies of PCDD/F formation in combustion systems have been undertaken, and many formation mechanisms have been proposed to account for these incomplete combustion products under different conditions in the combustion system. Attempts to correlate thermodynamic PCDD/F isomer distributions with municipal waste incinerator measurements have generally failed (1–3); there is clear evidence of kinetic control in the measured PCDD/F distributions (4–7).

Various pathways have been proposed to explain PCDD/F emissions in municipal waste incinerators. Hutzinger et al. (8) proposed that PCDDs/Fs present in the incoming feed may be incompletely destroyed or transformed during combustion. (Estimates for municipal solid waste are 6–50 ng I-TEQ/kg waste, where I-TEQ denotes “international toxic equivalent”, a quantitative measure of the combined toxicity of a mixture of dioxins.) PCDDs/Fs are formed in combustion as well. PCDD/F formation from precursors, such as chlorinated benzenes, phenols, and biphenyls, can occur both in the gas phase and on particle surfaces, with the PCDD/F product distributions bearing a mark of the precursor distributions (9–11). For example, PCDD isomers with a chlorination pattern at alternating carbon sites, e.g. 1,3,6,8- and 1,3,7,9-tetrachlorodibenzo-\(p\)-dioxins, are favored due to the abundance of the 2,4,6 chlorinated phenol precursors (12). In the gas phase, the less chlorinated congeners and, in particular, dibenzofuran are favored (13, 14). Subsequent chlorination reactions can lead to a broad distribution of PCDD/F products in which 2,3,7,8 isomers are favored (15). PCDDs/Fs can also be derived from particulate carbon via de novo synthesis (16). Iino and co-workers (17) have found that octachlorinated dibenzo-\(p\)-dioxin and dibenzofuran produced by de novo synthesis can undergo surface-mediated dechlorination reactions to produce a broad distribution of PCDD/F products in which 1,4,6,9 isomers are favored. Thus, alternative PCDD/F formation routes result in different distributions of PCDD/F isomers, suggesting that measured PCDD/F isomer distributions can provide clues on how formation occurred.

To be used most effectively as a characteristic pattern, or fingerprint, the complete distributions of PCDD and PCDF congeners are needed, not just the distribution of most toxic 2,3,7,8 congeners. Available municipal waste incinerator emission data that include a complete characterization of PCDD/F byproducts, including measurement of congeners with less than four chlorine substituents, are limited. Regarding PCDF distributions, Zimmermann et al. (18) found dibenzofuran concentration was much greater than total PCDF by a factor of 1000 to 10 000 from the flue gas of incinerators. At temperatures in the range of 600 to 800 °C, condensation of unsubstituted phenol readily produces dibenzofuran. Wikstrom and Marklund (19) also reported the concentration of dibenzofuran in municipal solid waste combustion exhaust gas to be high. Prior to the convective section, the dibenzofuran concentration was greater than the total PCDF concentration by a factor of 100 to 1000; after the convective section, the PCDF concentration increased by a factor of 10 to 100. These results suggest that dibenzofuran chlorination may play a role in PCDF formation in some municipal waste incinerators.

Typical PCDD distributions found in municipal waste incinerator emissions, on the other hand, are not suggestive of a chlorination mechanism. Total PCDD yield is typically much lower than total PCDF concentration prior to combustion gas cooling and particle collection (20). Moreover, the distribution of PCDD products is typically skewed toward the more highly chlorinated congeners (21, 22). The low

## Page 2

concentration of PCDD congeners with few chlorine substituents suggests that these congeners are unlikely to be a major source of more highly chlorinated congeners.

Chlorination can occur by metal catalysis on the surface of fly ash. For example, copper(II) chloride (CuCl₂) is known to be a very potent chlorinating agent (23). Addink et al. (24) demonstrated that CuCl₂ catalyzed both ring closure and chlorination of dibenzofuran. Two possible chlorination mechanisms are Deacon chlorination and direct ligand transfer chlorination. Griffin et al. (25) proposed that HCl in the flue gas is converted into Cl₂ through the Deacon process, which then can lead to gas-phase dibenzofuran chlorination. For example, CuCl₂ can catalyze the Deacon mechanism.

\[
2\text{CuCl}_2 + \frac{1}{2}\text{O}_2 \rightarrow \text{Cu}_2\text{OCl}_2 + \text{Cl}_2 \tag{1}
\]

\[
\text{Cu}_2\text{OCl}_2 + 2\text{HCl} \rightarrow 2\text{CuCl}_2 + \text{H}_2\text{O} \tag{2}
\]

Stieglitz et al. (26) and Taylor et al. (27) suggested that the Deacon reaction plays a minor role in the formation of dioxin. They proposed the direct transfer of chlorine by a ligand transfer oxidation mechanism, like that proposed by Nonhebel (28) for aromatic compounds, as an alternative chlorination mechanism.

\[
\text{ArH} + \text{CuCl}_2 \rightarrow \text{ArHCl}^* + \text{CuCl} \tag{3}
\]

\[
\text{ArHCl}^* + \text{CuCl}_2 \rightarrow \text{ArCl} + \text{CuCl} + \text{HCl} \tag{4}
\]

Hoffman et al. (29) also proposed the direct transfer of chlorine from the surface of fly ash as a chlorination mechanism. Aromatic compounds are adsorbed to the fly ash surface and chlorinated by the electrophilic aromatic substitution reaction.

In this paper, we present a model in which PCDD/F isomer distributions are predicted from the monochlorinated isomer distributions based on the conditional probabilities associated with sequential chlorination. We use the predicted isomer patterns to assess the potential role of chlorination on PCDD/F formation in a municipal waste incinerator. In a previous laboratory study of dibenzo-\(p\)-dioxin and dibenzofuran chlorination, we found that the degree to which the 2,3,7,8 isomers are favored depends on reaction conditions (15). That is, the distribution of monochlorinated products varied slightly with temperature and gas velocity, although the 2- and 3-chloro isomers were always favored over the 1- and 4-chloro isomers. Here, we use monochlorinated isomer distributions from a municipal waste incinerator to determine the probabilities of chlorinating the 1 and 2 carbon sites of dibenzo-\(p\)-dioxin and the 1, 2, 3, and 4 carbon sites of dibenzofuran. With these as model inputs, we predict PCDD/F isomer distributions and compare these predictions to measurements to test the hypotheses that dibenzofuran chlorination plays an important role in PCDF formation and that dibenzo-\(p\)-dioxin chlorination does not play an important role in PCDD formation.

**Methods**

**Chlorination Model.** Dibenzo-\(p\)-dioxin (DD) and dibenzofuran (DF) each have eight carbon sites that can be chlorinated (the numbering convention is shown in Figure 1). Due to symmetry, only two of the eight sites of DD and four of the eight sites of DF are unique. Therefore, we define two unique probabilities for chlorinating any of the eight sites of DD and four unique probabilities for chlorinating any of the eight sites of DF.

For DD, the probabilities of chlorinating the 1, 4, 6, or 9 carbon atom, P(1), P(4), P(6), or P(9), are the same, as are the probabilities of chlorinating the 2, 3, 7, or 8 carbon atom, P(2), P(3), P(7), or P(8). We define these probabilities as A and B, respectively. For DF, the probabilities of chlorinating the 1 and 9 carbon atoms, P(1) and P(9), are the same, as are P(2) and P(8), P(3) and P(7), and P(4) and P(6). These are defined as A, B, C, and D, respectively. Since the total probability is one, the sum of A and B for DD is 0.25, and the sum of A, B, C, and D for DF is 0.5. Thus, there is one independent parameter in the DD chlorination model, P(1) = A, since B = 0.25 - A, and there are three independent parameters in the DF chlorination model, P(1) = A, P(2) = B, and P(3) = C, since D = 0.5 - (A+B+C).

In the modeling approach employed here, we assume that probabilities of chlorinating additional carbon sites are conditioned only on which sites are currently unoccupied. Such a process is further characterized by the fact that relative probabilities of chlorinating additional sites always remain unchanged. For example in DF formation, if the 1 carbon atom is chlorinated, the conditional probability of chlorinating the 2 carbon atom relative to the conditional probability of chlorinating the 3 carbon atom is as follows:

\[
\text{P}[2|1]\text{P}[3|1] = \{\text{B}/(1-\text{A})\}/(\text{C}/(1-\text{A})) = \text{B}/\text{C} = \text{P}(2)/\text{P}(3)
\]

This is the same ratio of probabilities for chlorinating the 8 carbon atom relative to chlorinating the 7 carbon atom. Thus, the model represents a first-order chlorination process, where the likelihood of chlorinating an available site is unaffected by the presence of chlorine at other sites.

Computation of congener distributions formed by DD and DF chlorination has been simplified by means of recursive relations represented by eqs 5 and 6.

\[
F(i) = S(i)P(i) \tag{5}
\]

\[
P(i) = \sum_{j=1}^{n} P(j)P(i|j) \tag{6}
\]

Here, \( F(i) \) is the isomer fraction of \( i \), or equivalently the expected fraction, of congener \( i \); \( S(i) \) is the statistical factor associated with congener \( i \); and \( P(i) \) is the probability of forming congener \( i \) by chlorinating one additional carbon site. For PCDDs, statistical factors can be 1, 2, or 4, which correspond inversely to symmetry numbers 4, 2, or 1, respectively. For a PCDF, the statistical factor is either 1 or 2, corresponding to symmetry of 2 or 1, respectively. The statistical number refers to the number of different combinations of carbon sites that can be chlorinated to produce the same compound. The probability of forming congener \( i \) with \( n \) chlorine atoms is calculated using eq 6 by summing \( n \) products, each being the product of the probability of forming a precursor with one less chlorine atom, \( P(j) \), and the conditional probability of chlorinating the \( i \)th site of the \( j \)th precursor, \( P(i|j) \), to form congener \( i \).

The conditional probability model for predicting PCDD and PCDF isomer distributions formed by chlorination of

## Page 3

Table 1. Total PCDD and PCDF Homologue Emissions in MWI Flue-Gas (ng/dscm)\(^a\)

| Test | 1 | test 2 | test 3 | test 4 | test 5 | test 6 | test 7 | test 8 | test 9 | test 10 | test 11 | test 12 | test 13 |
|------|----|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| MCDD | 4.0 | 3.3 | 5.8 | 2.3 | 2.2 | 0.9 | 1.4 | 0.7 | 0.0 | 1.6 | 4.6 | 0.0 | 0.0 |
| DCDD | 30.7 | 14.4 | 18.5 | 8.9 | 19.7 | 3.4 | 6.5 | 10.9 | 5.5 | 6.4 | 11.7 | 0.0 | 7.8 |
| \(T_3\)CDD | 70.7 | 33.7 | 33.5 | 17.6 | 33.5 | 7.6 | 10.5 | 28.7 | 24.5 | 13.9 | 31.6 | 16.1 | 24.6 |
| \(T_4\)CDD | 211 | 110 | 141 | 47.5 | 103 | 19.2 | 32.3 | 65.5 | 57.5 | 40.7 | 65.2 | 12.8 | 54.2 |
| \(P_5\)CDD | 307 | 159 | 217 | 71.1 | 159 | 26.8 | 54.0 | 115 | 113 | 75.6 | 117 | 25.9 | 116 |
| \(H_6\)CDD | 376 | 187 | 309 | 87.5 | 251 | 74.6 | 75.8 | 177 | 172 | 117 | 195 | 97.6 | 222 |
| \(H_7\)CDD | 289 | 147 | 290 | 67.0 | 209 | 67.0 | 66.5 | 165 | 173 | 112 | 206 | 104 | 252 |
| OCDD | 169 | 91.6 | 266 | 47.5 | 157 | 48.4 | 50.6 | 106 | 124 | 80.3 | 170 | 66.7 | 191 |
| total PCDD | 1458 | 745 | 1280 | 349 | 934 | 248 | 298 | 669 | 670 | 447 | 801 | 323 | 868 |
| MCDD | 152 | 157 | 221 | 149 | 124 | 52.0 | 86.7 | 29.6 | 22.1 | 73.2 | 124 | 8.3 | 118 |
| DCDD | 554 | 389 | 445 | 300 | 346 | 117 | 197 | 247 | 128 | 211 | 252 | 64.0 | 245 |
| \(T_3\)CDF | 1034 | 626 | 674 | 441 | 513 | 185 | 359 | 631 | 475 | 429 | 410 | 242 | 483 |
| \(T_4\)CDF | 931 | 522 | 576 | 322 | 439 | 148 | 319 | 541 | 416 | 363 | 298 | 71.0 | 441 |
| \(P_5\)CDF | 865 | 444 | 486 | 241 | 400 | 136 | 290 | 458 | 463 | 370 | 563 | 152 | 996 |
| \(H_6\)CDF | 510 | 241 | 304 | 112 | 277 | 116 | 174 | 305 | 317 | 251 | 206 | 81.8 | 438 |
| \(H_7\)CDF | 223 | 103 | 189 | 48.4 | 170 | 64.7 | 82.0 | 155 | 163 | 133 | 134 | 68.4 | 289 |
| OCDF | 31.6 | 9.8 | 32.5 | 5.6 | 38.9 | 8.2 | 10.5 | 27.6 | 34.4 | 20.5 | 28.2 | 13.5 | 56.8 |
| total PCDF | 4300 | 2492 | 2927 | 1618 | 2307 | 827 | 1517 | 2393 | 2019 | 1851 | 2015 | 701 | 3067 |
| PCDD+PCDF | 5758 | 3237 | 4206 | 1967 | 3240 | 1075 | 1815 | 3062 | 2689 | 2298 | 2816 | 1024 | 3935 |

\(^a\) These data were previously reported by Gullett et al. (30).

DD and DF, respectively, is made available as Supporting Information.

**Municipal Solid Waste Incinerator Data.** To assess the potential role of chlorination pathways in PCDD/F formation, 13 sets of measurements from the flue gas of a stoker-type municipal waste incinerator (MWI) in Norfolk, VA, obtained in July, 1997 (30), were compared with the isomer distributions predicted by the chlorination model. In the MWI tests, the effect of cofiring coal with municipal waste on PCDD/F formation was studied. High and low sulfur coals were used. As previously reported (30), total PCDD/F emissions and the PCDD-to-PCDF ratio were affected by operating parameters. The distributions of homologues and isomers were not examined, however. Here, we examine the distribution of homologues using data from all 13 tests, and we examine the distribution of isomers using data from 9 of the 13 tests. Samples from the other four tests were not available for isomer-specific analysis.

The flue gas samples were collected prior to the gas cleaning system. Sampling and analysis methods were used following EPA Method 23 protocol (31). Particle-phase and gas-phase products were combined, extracted with toluene, and analyzed using a HP 6890 gas chromatograph with SP-2331 column, coupled to a HP 5973 mass selective detector. Different temperature programs were used for monothrough trichlorinated congeners and tetra-through octachlorinated congeners. The unchlorinated congeners, DD and DF, were not measured.

The 13 test conditions are described in detail elsewhere (30). While total PCDD/F emissions and the PCDD-to-PCDF ratio varied widely, the distributions of congeners were similar, as shown here. Therefore, we postulate that (1) dominant PCDD/F formation mechanisms were the same under all test conditions, and (2) formation mechanisms were different for PCDDs and PCDFs.

**Results and Discussion**

**Total PCDD and PCDF Yields from the MWI.** Total PCDD and PCDF yields and total homologue yields from the flue gas samples are given in Table 1. While total PCDD and PCDF yields varied by a factor of 5.6 and the PCDD-to-PCDF ratio ranged from 0.2 to 0.5, the homologue profiles (Figure 2) were similar for the 13 tests. The most abundant PCDD products were the hexachlorinated isomers in nine of the 13 samples and heptachlorinated isomers in the other four samples. The most abundant PCDF products, on the other hand, were the trichlorinated isomers in 11 of the 13 samples.

In the other two tests (11 and 13), the pentachlorinated isomers were most abundant, and trichlorinated isomers second most abundant.

DF chlorination may be important in PCDF formation at this MWI. Although not measured, it is likely that DF yields were much greater than PCDF yields, based on observations at other incinerators with similar homologue profiles (18, 22). The PCDD homologue distribution, on the other hand, does not suggest that DD chlorination plays a significant role in PCDD formation. The low yield of PCDD congeners with few chlorine substituents suggests that these congeners are unlikely to be source of the more abundant, highly chlorinated congeners. To test these hypotheses, we estimate values for the chlorination model parameters (A, B, C, and D) using the monochlorinated isomer distributions and then compare measured and predicted distributions for dichlorinated through heptachlorinated isomers.

**Distribution of Monochlorinated Congeners.** Measured MWI monochlorinated isomer fractions are listed in Table 2 for the nine tests from which samples were available. The samples were from tests 2, 3, 5, 6, 7, 

## Page 4

distribution and, to a lesser extent, the trichlorinated isomer distribution appear to be predicted by the model. For PCDFs, on the other hand, there is much more agreement between the measured isomer distributions and those predicted by the model.

Correlation coefficients were computed to quantify the degree of agreement between mean observed isomer distributions and those predicted by the model. In Table 3, R-squared values from both linear correlations and Spearman's rank correlations are presented for the dichlorinated through hexachlorinated isomer distributions. Analysis of the heptachlorinated isomer distribution is not included because the number of these isomers is small. Also given in the table are Spearman's rank correlation coefficients for the 5% significance level, indicating the level at which the correlation is 95% reliable. In the case of PCDFs, only the di- and trichlorinated isomer patterns from the MWI measurements and model predictions are significantly correlated at the 5% significance level. In the case of PCDFs, all five of the isomer patterns (di- through hexa-) are significantly correlated at this level.

The PCDD isomer distributions suggest that DD chlorination may contribute to the formation of mono- through trichlorinated congeners. Distinct differences between measured and predicted tetrachlorinated distributions are observed. For example, much lower yields of the 1,3,6,8- and 1,3,7,9-T\(_4\)CDDs are predicted by the chlorination model than observed in the MWI flue gas samples. These two T\(_4\)CDDs are produced by condensation of two 2,4,6-trichlorophenols (32). The 2,4,6-trichlorophenol is one of the most abundant chlorinated phenols in incinerator exhaust gas (33, 34). Therefore, it is likely that phenol condensation pathways contribute to the formation of these congeners. Also abundant in incinerator exhaust gas is 2,3,4,6-tetrachlorophenol. Yields of the 1,2,4,6,8- and 1,2,4,7,9-P\(_3\)CDDs, which can be produced by condensation of 2,4,6-trichlorophenol and 2,3,4,6-tetrachlorophenol, were underpredicted by the chlorination

### Table 2. Mean Observed Monochlorinated Isomer Distributions and Model Parameters

|                | Isomer fraction\(^a\) | model parameter |
|----------------|-----------------------|----------------|
|                | PCDD                  |                |
| 1-MCDD         | 0.279 ± 0.05          | A = 0.0697      |
| 2-MCDD         | 0.721 ± 0.05          | B = 0.1803      |
| 1-MCDF         | 0.154 ± 0.067         | A = 0.0770      |
| 2-MCDF         | 0.273 ± 0.024         | B = 0.1365      |
| 3-MCDF         | 0.350 ± 0.043         | C = 0.1750      |
| 4-MCDF         | 0.223 ± 0.036         | D = 0.1115      |

\(^a\) Mean ± one standard deviation.

## Page 5

model, as were yields of 1,2,4,6,7,9-, 1,2,4,6,8,9-, 1,2,3,6,7,9-, and 1,2,3,6,8,9-H₆CDDs, all of which are formed by condensation of 2,3,4,6-tetrachlorophenols.

The PCDF congener distributions predicted by the DF chlorination model are highly correlated with those measured in the MWI flue gas samples. Spearman's rank correlation R-squared values range from 0.85 to 0.92 for the di-through hexachlorinated isomer sets. All were greater than the 5% significance level, indicative of a statistically meaningful degree of association. The correlation coefficient was lower for the H₂CDF isomers, but the major isomer predicted by the DF chlorination model, 1,2,3,4,6,7,8-H₂CDF, was the major H₂CDF isomer found in the flue gas samples (see Figure 4). The results support the hypothesis that DF chlorination is a major PCDF formation pathway in this stoker-type MWI.

Norttrodt et al. (35) reported that PCDF isomer distributions from several stoker-type incinerators were similar. These patterns were different than the PCDF isomer distributions from fluidized bed incinerators (36). The H₂CDF congener distribution of fluidized bed incinerators was found to be

## Page 6

similar to that produced by de novo synthesis. Hatanaka et al. (37) performed experiments to investigate the role of copper(II) chloride on the formation of PCDFs and found that 1,2,3,4,6,7,8-H₂CDF was the major isomer (50–70%), consistent with our results. Therefore, DF chlorination appears to be a likely PCDF formation mechanism in stoker-type incinerators.

The chlorination model used here is a first-order model which does not account for such effects as steric hindrance associated with chlorine substitution pattern. For example, steric hindrance associated with chlorinating both bay sites of DF may reduce the formation of congeners with 1,9 sites chlorinated. Since the probability of chlorinating the 1 carbon site was lower than the probabilities of chlorinating the other three unique carbon sites of DF, incorporating a bay steric factor into the DF chlorination model has little effect on model performance.

Results presented here demonstrate that PCDF/F isomer distributions are useful as characteristic patterns, or fingerprints, for formation mechanism hypothesis testing. A simple

**FIGURE 4.** Comparison of mean observed and predicted PCDF isomer distributions. (white: MWI data; gray: DF chlorination model). Error bars represent ± one standard deviation.

## Page 7

TABLE 3. Correlation Results between Mean Observed and Predicted Isomer Distributions

| Linear correlation R-squared value | Spearman's rank correlation | R-squared value | critical value for 5% significance level |
|-----------------------------------|--------------------------------|----------------|----------------------------------------|
| DCDD                             | 0.93                            | 0.88          | 0.85                                 |
| T<sub>3</sub>CDD                         | 0.68                            | 0.85          | 0.64                                 |
| T<sub>4</sub>CDD                         | 0.20                            | 0.53          | 0.60                                 |
| P<sub>5</sub>CDD                         | 0.01                            | 0.49          | 0.67                                 |
| H<sub>6</sub>CDD                         | 0.0008                         | 0.25          | 0.85                                 |
| DCFD                             | 0.71                            | 0.85          | 0.62                                 |
| T<sub>3</sub>CDF                         | 0.88                            | 0.90          | 0.48                                 |
| T<sub>4</sub>CDF                         | 0.80                            | 0.87          | 0.43                                 |
| P<sub>5</sub>CDF                         | 0.73                            | 0.89          | 0.47                                 |
| H<sub>6</sub>CDF                         | 0.58                            | 0.86          | 0.64                                 |

method was developed for predicting dichlorinated through heptachlorinated isomer distributions based on the distributions of monochlorinated isomers. We found that PCDF isomer distributions in flue gas samples from a stoker-type municipal waste incinerator were consistent with model predictions, supporting the hypothesis that DF chlorination may play an important role in PCDF formation. PCDD isomer distributions were not consistent with DD chlorination model predictions for isomers with four or more chlorine atoms.

Acknowledgments

We thank the U.S. Environmental Protection Agency and National Science Foundation for financial support.

Supporting Information Available

The conditional probability model for predicting PCDD and PCDF isomer distributions formed by chlorination of dibenzo-p-dioxin and dibenzofuran. This material is available free of charge via the Internet at http://pubs.acs.org.

Literature Cited

(1) Unsworth, J. F.; Dorans, H. Thermodynamic data for dioxins from molecular modeling computations: prediction of equilibrium isomer composition. *Chemosphere* 1993, 27, 351.
(2) Zimmermann, R.; Wehrmeier, A.; Lenoir, D.; Schramm, K.-W.; Kettrup, A. A thermodynamic study on the isomer composition of tetrachlorinated dibenzo-p-dioxins formed in combustion processes. *Organohalogen Compd.* 1996, 27, 237.
(3) Wehrmeier, A.; Lenoir, D.; Schramm, K.-W.; Zimmermann, R.; Hahn, K.; Henkelmann, B.; Kettrup, A. Patterns of isomers of chlorinated dibenzo-p-dioxins as tool for elucidation of thermal formation mechanisms. *Chemosphere* 1998, 36, 2775.
(4) Altwicker, E. R.; Konduri, R. K. N. V.; Milligan, M. S. The role of precursors in formation of polychloro-dibenzo-p-dioxins and polychloro-dibenzofurans during heterogeneous combustion. *Chemosphere* 1990, 20, 1935.
(5) Chang, N.-B.; Huang, S.-H. A chemometric approach for the verification of dioxin/furan formation mechanism in municipal waste incinerators. *Chemosphere* 1996, 32, 209.
(6) Shaub, W. M.; Tsang, W. Dioxin formation in incinerators. *Environ. Sci. Technol.* 1983, 17, 721.
(7) Wiesenhahn, D. F.; Li, C. P.; Penner, S. S. A simplified model for dioxin and furan formation in municipal-waste incinerators. *Energy* 1988, 13, 225.
(8) Hutzinger, O.; Blumich, M. J.; Van den berg, M.; Olie, K. Sources and fate of PCDDs and PCDFs: an overview. *Chemosphere* 1985, 14, 581.
(9) Born, J. G. P.; Louw, R.; Mulder, P. Formation of dibenzodioxins and dibenzofurans in homogeneous gas-phase reactions of phenols. *Chemosphere* 1989, 19, 401.
(10) Born, J. G. P.; Mulder, P.; Louw, R. Fly ash mediated reactions of phenol and monochlorophenols: oxychlorination, deep oxidation, and condensation. *Environ. Sci. Technol.* 1993, 27, 1849.
(11) Dickson, L. C.; Lenoir, D.; Hutzinger, O. Quantitative comparison of de novo and precursor formation of polychlorinated dibenzo-p-dioxins under simulated municipal solid waste incinerator postcombustion conditions. *Environ. Sci. Technol.* 1992, 26, 1822.
(12) Mulholland, J. A.; Ryu, J.-Y. Formation of polychlorinated dibenzo-p-dioxins by CuCl2-catalyzed condensation of 2,6 chlorinated phenols. *Combust. Sci. Technol.* 2001, 169, 107.
(13) Nakahata, D.-T.; Mulholland, J. A. Effect of dichlorophenol substitution pattern on furan and dioxin formation. *Proc. Combust. Inst.* 2000, 28, 2701.
(14) Ryu, J.-Y.; Mulholland, J. A.; Oh, J.-E.; Nakahata, D.-T.; Kim, D.-H. Prediction of polychlorinated dibenzofuran congener distribution from gas-phase phenol condensation pathways. *Chemosphere* 2004, 55, 1447.
(15) Ryu, J.-Y.; Mulholland, J. A.; Chu, B. Chlorination of dibenzofuran and dibenzo-p-dioxin vapor by copper (II) chloride. *Chemosphere* 2003, 51, 1031.
(16) Stieglitz, L.; Zwick, G.; Beck, J.; Bautz, H.; Roth, W. Carbonaceous particles in fly ash -a source for the de-novo-synthesis of organochlorocompounds. *Chemosphere* 1989, 19, 283.
(17) Iino, F.; Imagawa, T.; Gullett, B. K. Dechlorination-controlled polychlorinated dibenzofuran isomer patterns from municipal waste incinerators. *Environ. Sci. Technol.* 2000, 34, 3143.
(18) Zimmermann, R.; Blumenstock, M.; Heger, H. J.; Schramm, K.-W.; Kettrup, A. Emission of nonchlorinated and chlorinated aromatics in the flue gas of incineration plants during and after transient disturbances of combustion conditions: delayed emission effects. *Environ. Sci. Technol.* 2001, 35, 1019.
(19) Wikstrom, E.; Marklund, S. Secondary formation of chlorinated dibenzo-p-dioxins, dibenzofurans, biphenyls, benzenes, and phenols during MSW combustion. *Environ. Sci. Technol.* 2000, 34, 604.
(20) Yamamoto, T.; Inoue, S.; Sawachi, M. Post furnace formation and progressive chlorination of PCDD and PCDF in municipal waste incinerator. *Chemosphere* 1989, 19, 271.
(21) Gullett, B. K.; Dunn, J. E.; Bae, S.-K.; Raghunathan, K. Effects of combustion parameters on polychlorinated dibenzodioxin and dibenzofuran homologue profiles from municipal waste and coal co-combustion. *Waste Manage.* 1998, 18, 473.
(22) Wikstrom, E.; Marklund, S. The influence of level and chlorine source on the formation of mono- to octa-chlorinated dibenzo-p-dioxins, dibenzofurans and coplanar polychlorinated biphenyls during combustion of an artificial municipal waste. *Chemosphere* 2001, 43, 227.
(23) Gullett, B. K.; Bruce, K. R.; Beach, L. O. The effect of metal catalysts on the formation of polychlorinated dibenzo-p-dioxin and polychlorinated dibenzofuran precursors. *Chemosphere* 1990, 20, 1945.
(24) Addink, R.; Bavel, B. V.; Visser, R.; Wever, H.; Slot, P.; Olie, K. Surface catalyzed formation of polychlorinated dibenzo-p-diox

## Page 8

proceses: II. chlorobenzenes and chlorophenols as precursors in the formation of polychloro-dibenzodioxins and -dibenzofurans in flame chemistry. Chemosphere 1988, 17, 995.  
(34) Weber, R.; Hagenmaier, H. PCDD/PCDF formation in fluidized bed incineration. Chemosphere 1999, 38, 2643.  
(35) Nottrodt, A.; Sladek, K. D.; Zoller, W.; Buchert, H.; Class, Th.; Kraemer, W.; Kohnle, R.; Magg, H.; Mayer, P.; Swerev, M.; Ballschmitter, K. Emissions of polychlorinated dibenzodioxins and polychlorinated dibenzofurans from waste incineration plants. Muell Abfall 1984, 16, 313.  
(36) Weber, R.; Iino, F.; Imagawa, T.; Takeuchi, M.; Sakurai, T.; Sadakata, M. Formation of PCDF, PCDD, PCB, and PCN in de novo synthesis from PAH: mechanistic aspects and correlation to fluidized bed incinerators. Chemosphere 2001, 44, 1429.  
(37) Hatanaka, T.; Imagawa, T.; Takeuchi, M. Effects of copper chloride on formation of polychlorinated dibenzofurans in model waste incineration in a laboratory-scale fluidized-bed reactor. Chemosphere 2002, 46, 393.  

Received for review February 20, 2004. Revised manuscript received July 28, 2004. Accepted July 29, 2004.  

ES0497227

