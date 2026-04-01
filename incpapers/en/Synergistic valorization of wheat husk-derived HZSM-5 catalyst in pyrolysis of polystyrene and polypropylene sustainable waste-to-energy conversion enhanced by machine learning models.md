## Page 1

# Synergistic valorization of wheat husk-derived HZSM-5 catalyst in pyrolysis of polystyrene and polypropylene: sustainable waste-to-energy conversion enhanced by machine learning models

Prathiba Rex\(^1\) • Kalil Rahiman\(^2\)

Received: 22 April 2024 / Accepted: 6 August 2024 / Published online: 13 August 2024  
© The Author(s), under exclusive licence to Springer Nature Japan KK, part of Springer Nature 2024

## Abstract

The current study aims to model and optimize the catalytic pyrolysis of plastics, incorporating an agricultural biomass waste-derived catalyst. Polystyrene (PSW) and polypropylene (PPW) are experimented with thermal and catalytic pyrolysis. Agricultural biomass waste (wheat husk) was selected and acid treated with sulfuric acid (HZSM-\(5_{\text{SA}}\)) and hydrochloric acid (HZSM-\(5_{\text{CA}}\)), and then used as catalyst. Thermal and catalytic pyrolysis were conducted in a semi batch reactor, with reaction temperature (500 °C) and different ratios (10:1, 10:2 & 10:3). At a ratio 10:2, PSW with HZSM-\(5_{\text{SA}}\) produced 91.19 wt.% of oil yield and PPW with HZSM-\(5_{\text{SA}}\) produced 85.73 wt.% of oil yield. The catalyst HZSM-\(5_{\text{SA}}\) was effective in the reduction of reaction temperature and time, it decreased from 450 °C to 437 °C and 22 min to 14 min for PSW. Catalyst activity was also observed for PPW, the reaction temperature decreased from 471 °C to 456 °C and 34 min to 19 min. Oil properties were determined and it was found that the kinematic viscosity of oil obtained from PSW with HZSM-\(5_{\text{SA}}\) was 2.53 cSt, which coincide with the diesel Bharat Stage (BS VI 2020). Total conversion of pyrolysis products was predicted using six Machine Learning (ML) models such as Random Forest, Support Vector, K-Nearest Neighbor, Decision Tree, AdaBoost, and Gradient Boost. Among all the models, the Gradient Boost regressor model had a good evaluation metrics of \(R^2\) value of 0.984 and RMSE of 0.019, respectively. This study illustrates the use of ML models to predict the total conversion and their correlation matrix with target and feature variables. This study also highlights that cost-effective catalyst can be prepared from biomass (wheat husk) and the use of ML models to train the datasets and evaluate the actual and predicted values.

## Highlights

- In situ catalytic pyrolysis of PSW and PPW was experimented.
- HZSM-5 prepared from agricultural biomass waste (wheat husk).

- Enhanced liquid yield of 91.19 wt.% obtained for PSW + HZSM-\(5_{\text{SA}}\).
- 70.19 wt.% of diesel-like fractions obtained in oil yield.
- Machine Learning model—Gradient Boost algorithm predicted the total conversion of products with \(R^2\) 0.984.

Keywords Wheat husk · Polystyrene · Polypropylene · Machine Learning · Biomass · Pyrolysis

## Introduction

Plastics play a crucial role in everyday life, owing to their light weight, affordability, water resistance, ease of shaping, and long-lasting properties [1]. Among these, polystyrene (PS) stands out as one of the most commonly utilized plastics, renowned for its strength and resilience. PS finds extensive use in various applications such as building insulation, food containers, plates, and packaging foam.

---

\(^1\) Department of Biotechnology, Vel Tech High Tech  
Dr.Rangarajan Dr.Sakunthala Engineering College, Chennai, India

\(^2\) Institute of Agricultural Engineering, Saveetha School of Engineering, Saveetha Institute of Medical and Technical Sciences, Saveetha University, Chennai, India

## Page 2

[2]. However, due to the disposable nature of most plastic products, the accumulation of plastic waste continues to rise annually, leading to significant environmental pollution. Consequently, there is widespread concern regarding the reduction and recycling of plastic waste [3]. Chemical recycling methods are pyrolysis, gasification, depolymerization, hydrogenation, and incineration. Pyrolysis is the most widely used method of recycling plastic waste, due to valuable products. It involves plastics subjected to temperatures from 300 to 900 °C in the absence of oxygen, which results in the production of oil, gas, and coke [4].

The primary products of PS pyrolysis involve the production of aromatics, and influenced by operational parameters such as temperature, pressure, residence time, reactor design, and the use of catalysts [5, 6] conducted pyrolysis experiments with polystyrene and γ-Al₂O₃ (basic catalyst) and silica sand. Catalytic fast and slow pyrolysis obtained an oil yield of 94.6 wt.% and 92.19 wt.%, respectively. The oil yield had major composition of styrene for catalytic fast pyrolysis, whereas catalytic slow pyrolysis had toluene, ethyl benzene, and α-methyl styrene. Secondary reactions are predominant during slow pyrolysis. Tert-butyl hydroperoxide (TBH) and diaxthonge compounds were detected in the liquid product obtained by PS pyrolysis-catalytic steam reforming reaction of γ-Al₂O₃ and CaO nanomaterials. TBH is a valuable compound used in pharmaceutical industry to synthesize specific drug molecules. Dioxathonge are widely used as floating agents in mineral industries. 2Ca3Al nano-catalyst had high surface area, with uniform surface hydroxyl groups and produced 92.5 wt.% hydrogen [7]. NiO/Nb₂O₅ catalyst had high acidic sites and high activity toward monomer formation, nearly 50 wt.% of styrene was produced in PS pyrolysis. Increase in temperature from 350 to 500 °C positively affected in the production of gases [8]. Nabgan et al. synthesized nano-sized Ti-Cu catalysts using hydrothermal and impregnation method for in situ pyrolysis of polystyrene. The authors reported that lowest coke formation was observed due to strong metal support interaction [9]. Desilicated HZSM-5 (DeHZSM-5) was used for catalytic pyrolysis of PS. It was observed that DeHZSM-5 has a surface area of 424 cm²/g, acidity of 0.868 mmol/g, and pore diameter of 3.53 nm. Besides the physical characteristics of DeHZSM-5 catalyst, it also reduced the degradation temperature and activation energy, from 400 to 310 °C and 180 kJ mol⁻¹ to 142 kJ mol⁻¹ [10].

Machine Learning (ML) has become popular in the field of pyrolysis research, due to its accurate prediction of product yields [11]. ML algorithms can be applied across various thermochemical process such as, pyrolysis, torrefaction, hydrothermal treatment, gasification, biochar prediction, and combustion. Using different ML algorithms, deep understanding of process parameters can be obtained. Potnouri et al. studied the effect of dry torrefaction pretreatment of biomass using MAP and ML. Random Forest (RF), Multilinear Regression (MLR), Artificial Neural Network (ANN), And Support Vector Machine (SVM) models predicted the determination of coefficient (R²) with accuracy R² > 0.93. The experimental values were in linear relationship with predicted values [12]. Four models—Decision Tree (DT), ANN, SVM, and Gaussian process (GP)—were employed for the prediction of valuable fuel and chemicals. Ultimate analysis was used as the input, in which DT and ANN predicted the liquid yield of training data with R² value of 0.984 and 0.926. This method of using ultimate analysis as data proved to have high accuracy when there is lack of experimental data of pyrolysis [13]. Shapley additive explanations were exclusively used to map the influential parameters on the product yield of pyrolysis process. 96 dataset were used from literature, in which XGBoost algorithm was identified as the best fit with less error RMSE value of 0.17 and R² value of 0.96 [14]. Overall, ML techniques offer significant potential in pyrolysis research by enabling accurate prediction of product yields and facilitating process parameter optimization across various thermochemical platforms.

Various catalysts have been explored for improving product yields in polystyrene and polypropylene pyrolysis. However, the in situ synthesis of catalysts contributes to increased process costs. Therefore, this study aims to address these challenges by producing an HZSM-5 catalyst from waste biomass, specifically wheat husk. The primary objective is to utilize the wheat husk-derived HZSM-5 catalyst to enhance the liquid yield of the polystyrene and polypropylene pyrolysis process. Furthermore, this research differentiates itself by employing ML models to predict and optimize the pyrolysis process, providing a cost-effective and efficient alternative. This study will also offer a comprehensive analysis of the potential of the produced oil yield as a substitute for gasoline and diesel, thereby contributing to the sustainable management of plastic waste and biomass resources.

Materials and methods

Polystyrene waste (PSW) and polypropylene waste (PPW) were collected from university campus, India. The feedstock was shredded and used as identical sample material. Sodium hydroxide, xylene, tetra propyl ammonium bromide, n-propyl amine, potassium iodate, potassium iodide, sodium thiosulphate, sodium carbonate and starch were obtained from Sisco research laboratories (SRL), ammonium chloride (Qualigens), H₂SO₄ (98%) and iodine from Ranbaxy fine chemical limited (RFCL), HCl (35%) (Merck), oxalic acid (99%) were procured from Sigma Aldrich. The precursor wheat husk was obtained from Tamil Nadu. All the chemicals were of analytical grade,

## Page 3

and the solutions were prepared using double distilled water.

Preparation of catalyst and characterization

Wheat husk (WH) was collected and washed with distilled water, to remove sand and dust particles. Two acid treatment routes were applied to WH, (i) involving 1N sulfuric acid for 1 h followed by drying, and (ii) hydrochloric acid (1N) for 1 h. Then WH was calcined around 700 °C for 2 h. Thus, the silica was extracted from the wheat husk. 5 gm of silica from WH and 0.4 gm of sodium hydroxide were dissolved in 50 ml distilled water at 50 °C. 2.6 gm of tetra propyl ammonium bromide was prepared at 52 °C in 50 ml distilled water to which silica solution was added. Few drops of n-Propyl amine solution were added and the mixtures were stirred for 1 h and the pH was maintained at 11. Mixtures were subjected to hydrothermal crystallization in Teflon lined stainless autoclave at 200 °C for 4 days. Crystals were filtered and washed two times with distilled water and then dried. Finally, the sample was calcined at 550 °C for 5 h to decompose organic amine template. Thus, the ZSM-5 catalyst was prepared [15]. The Na\(^+\) in Na-ZSM-5 was replaced with NH\(_4^+\) by impregnating the solution of 1 mol/L NH\(_4\)Cl solution at 80 °C to give NH\(_4^+\) form of ZSM-5. Subsequent calcinations of NH\(_4^+\) form of ZSM-5 at 500 °C for 8 h produced its protonated form of HZSM-5 [16]. Finally, the HZSM-5 prepared with two routes were designated as HZSM-5\(_{\text{SA}}\) and HZSM-5\(_{\text{CA}}\). Silica content and total acidity of wheat husk were determined by the Eqs. (1) and (2) [4].

\[
\text{silicacontent} = \frac{w_2}{w_1} * 100 \quad (1)
\]

\[
\text{totalacidity} = \frac{\left(\frac{\text{volumeofNaOH(mL)} * \text{normalityofNaOH(N)}}{\text{normalityofHCl(N)}}\right) - \left(\frac{\text{VolumeofHCl(mL)} * \text{normalityofHCl(N)}}{\text{normalityofHCL(N)}}\right)}{\text{amountofcatalyst}} \quad (2)
\]

where \(w_1\) and \(w_2\) are the initial and final weight of wheat husk. High-precision scanning electron microscopy (HRSEM) was used for characterization of catalyst, FEI Quanta FEG 200 high-resolution microscopes in high vacuum (HV) mode at 20.00 kV, resolution of 1.2 nm and a magnification range from 12X to 100,000X. The determination of functional groups present in the catalyst was performed using the Perkin Elmer System One FTIR, featuring a resolution of 1.0 cm\(^{-1}\) and a scan range from 450 to 4000 cm\(^{-1}\). For solid sample preparation, the KBr pelletizing technique was employed [17].

Pyrolysis experiments and characterization

Pyrolysis experiments were conducted in a semi batch reactor. Fifty grams of feed PSW was loaded inside the reactor and sealed. The temperature was set to 500 °C, and the vapors were condensed. The liquid oil was collected and then the reactor was cooled to room temperature. The residue was weighed and the gas yield was calculated using mass balance [4]. The liquid yield was analyzed through gas chromatography–mass spectrometry (GC–MS) employing a photon multiplier tube as a detector. The JEOL GCMATE II, equipped with a double-focusing mass analyzer, facilitated the GC–MS analysis. Separation of the compound mixture utilized the HP 5 MS column, and the carrier gas was high-purity helium with a flow rate of 0.8 mL min\(^{-1}\). Operating temperatures for the ion source and front inlet were 250 °C and 220 °C, respectively. Scanning and identification of compounds occurred within the m/z range of 60–300 Da. NIST library search was used to identify the corresponding peaks in the total ion chromatogram (TIC). The physical properties of the oil were determined using the Indian Standards [IS 1448-25 (1976)].

Regeneration of catalyst

Regeneration of catalyst is a crucial step in various industrial processes, that ensures the continuous and efficient performance of catalysts over multiple cycles. Process of regeneration involves the removal of residues in the pores surface and rejuvenates the catalysts active sites [18]. After the experimental run, the reactor was allowed to cool and the used catalyst was collected for regeneration. The used catalyst was immersed in xylene for 2 h and dried. Further, the used catalyst was calcinated at 550 °C for 5 h and named as regenerated catalyst (first cycle: RCA -1, second cycle: RCA-2, third cycle: RCA-3). This high-temperature treatment facilitated the removal of unwanted substances, resulting in the regeneration of the HZSM-5 catalyst. This regenerated catalyst retained its catalytic activity and integrity, ensuring its suitability for subsequent cycles of use [4].

Machine learning models

Machine Learning is a technology that uses artificial intelligence, and solves complex network problems. Six regression models were used to predict the conversion of pyrolysis process. Ensemble technique was performed by Random Forest and AdaBoost models. K-Nearest Neighbor, Support Vector Regression, Decision Tree, and Gradient Boost were the regression models. Random Forest is an ensemble learning method based on Decision Trees. It builds multiple Decision Trees and merges their predictions to obtain a more accurate and stable prediction [19]. In this study, RF was used to predict

## Page 4

the total conversion (wt.%) of the product yield (target variable). Average of predictions of all individual trees is used to calculate the target variable prediction. RF algorithm facilitates swift model training, can deal with a large number of variables, and enhances the accuracy of Decision Trees by mitigating overfitting. Decision Tree algorithms (DTA) is a supervised learning model, which can be used for both classification and regression tasks in ML [20]. DTA mimics human decision-making technique and creates tree-like model of decisions based on input features. DTA minimizes the prediction error by the selection of proper splitting criteria, they are Gini impurity and information gain (entropy). Gini impurity measures the degree of probability of a particular element being wrongly classified when it is randomly chosen. Information gain (or decrease in entropy) measures the reduction in uncertainty about the target variable after splitting the data.

Support Vector Regression (SVR) is a supervised ML algorithm and can be used for both classification and regression analysis, particularly in scenarios of extensive datasets. SVR are tailored for linear and non-linear datasets, respectively [21]. In SVR, overfitting can be minimized by regularization techniques and exhibits resilience. Nevertheless, SVM demonstrates enhanced productivity within high-dimensional spaces, it is not advisable for noisy datasets. K-Nearest Neighbor model assigns new data points to classes based on the majority class of its nearest neighbors, with the number of neighbors dictated by the parameter K. Distance between neighbors are computed by Euclidean or Manhattan distance metrics [21]. It is recommended by most of the researchers for its simplicity, flexibility, and interpretability. KNN model selects the closest point to compute the distance between the observation and training points.

### Evaluation metrics of models

Visual studio code (python version 3.11.5) in virtual environment was used to run the code. Libraries such as numpy, pandas, and matplotlib were imported and executed. Dataset were loaded, identified for null values and data types. Feature and target variable were selected and the data were split into train and test data. For train set, 80% of the data was used and the remaining for test data. Model performance was studied using evaluation metrics such as correlation coefficient (R²), mean square error (MSE), and root mean square error (RMSE) [22]. Model performance can be measured using R², and should be less than 1, which is given by Eq. (3)

\[
R^2 = 1 - \frac{\sum \left( Y_i - \hat{Y}_i \right)^2}{\sum \left( Y_i - \overline{Y}_i \right)^2}
\]  

(3)

Mean squared error (MSE) is used to identify the error between the actual and predicted values and root mean squared error (RMSE) is the square of MSE, and they are given by Eqs. (4) and (5)

\[
MSE = \frac{1}{n} \sum_{i=1}^{n} \left( Y_i - \hat{Y}_i \right)^2
\]  

(4)

\[
RMSE = \sqrt{\frac{1}{n} \sum_{i=1}^{n} \left( Y_i - \hat{Y}_i \right)^2}
\]  

(5)

where n: number of data, \(Y_i\): observed values, \(\hat{Y}_i\): predicted values.

### Result and discussion

#### Proximate analysis

Proximate analysis is the determination of major components in the material, i.e., moisture content, volatile matter, fixed carbon, and ash content. Proximate analysis of PSW, PPW, and wheat husk was analyzed using standard methods IS 1350–1(1984), in which PSW has high volatile matter of 99.56 wt.%. PPW has 96.51 wt.% of volatile matter. This scenario indicates that PSW and PPW have strong potential for hydrocarbon recovery through pyrolysis technique [23]. Notably, moisture content (MC) was not detected in the polymer samples. Fixed carbon (FC) content in PSW and PPW are 0.44 wt.% and 3.19 wt.%, FC represents the carbon backbone of the polymer. The proximate analysis of wheat husk showed that it has 7.64 wt.% of ash content, 5.89 wt.% of moisture content, 62.84 wt.% of volatile matter, and 22.64 wt.% of fixed carbon content. The ash content present in the biomass (wheat husk) is responsible for the generation of silica content within the catalyst [24].

#### Characterization of catalyst

XRD patterns of prepared catalyst at 200 °C with 4 days crystallization time are shown in Fig. 1. The zeolites are thermodynamic in nature and has metastable phase. The formation of metastable phases of zeolites depends on temperature. The formation of specific metastable phase of zeolites depends on the crystallization time. Peak positions at 20 were observed at 22.2, 26.6, and 27.7 of the spectra, correlates with those of the MFI zeolite structure and also agrees well with JCPDS [17]. The morphological images of raw wheat husk and HZSM-5SA are shown in Fig. 2a–b, smooth surface was observed for raw wheat husk, pore formation and scattered flakes are visualized in wheat husk catalyst (HZSM-5SA) as shown in Fig. 2b. Catalyst from

## Page 5

contributes to the stability and robustness of the catalyst. Acid sites are responsible for catalytic cracking of polymers. Silica content and acid sites are correlated, presence of silica content in the catalyst enhances the liquid yield [25, 26]. Figure 3 shows the FTIR analysis of HZSM-5SA and HZSM-5CA in which peaks at 1045 cm\(^{-1}\) and 803 cm\(^{-1}\) attribute to O-Si-O stretching and bending vibrations. The sharp peak at 545 cm\(^{-1}\) could be assigned to the structurally sensitive double five-member ring tetrahedral vibrations, and it is typical for the crystalline ZSM-5 zeolite. The bands at 3745 cm\(^{-1}\) are related to terminal silanol group. The peak at 3482 cm\(^{-1}\) represents the presence of hydroxyl group.

**Catalyst-to-plastic ratio**

The pyrolysis experiments were performed with PSW and PPW: (1) no catalyst, (2) HZSM-5SA, and (3) HZSM-5CA. Table 1 shows the product yield of catalytic pyrolysis, in which when PSW was pyrolyzed, it produced 84.63 wt.% of liquid yield, 4.04 wt.% residue, and 11.32 wt.% of gas yield. The performance of the catalyst HZSM-5SA and HZSM-5CA with PSW (10:1, 10:2 and 10:3): at 10:2 ratio, HZSM-5SA gives a liquid yield of 91.19 wt.%, 5.12 wt.% gas yield and the total conversion was 96.48 wt.%, and HZSM-5CA gives a liquid yield of 90.16 wt.% and gas yield of 6.32 wt.%. The use of different acids did not change the yield of products.

**Fig. 1** XRD image of HZSM-5SA catalyst

**Fig. 2** Comparison of SEM image of wheat husk and catalyst: (a) raw wheat husk and (b) HZSM-5SA catalyst

## Page 6

selected for the study as they posses low acidity values. Table 1 illustrates the yield and conversion for polymer-to-catalyst ratio, for HZSM-5SA the ratio selected was 10:1, 10:2, and 10:3 in which the PSW was 50 g for each run and catalyst was loaded with 5, 10, and 15 g, respectively. It can be clearly noted that the liquid yield gradually increases from 10:1 ratio to 10:3 ratio, later the liquid yield is less with increase in catalyst ratios say, 10:2 and 10:3. Addition of more catalyst does not lead to over cracking into reduced polymer molecules, but instead it increased the gaseous fraction. In HZSM-5SA and HZSM-5CA, the ratio was 10:1, 10:2, and 10:3 with a catalyst loading of 5 g, 10 g, and 15 g, respectively. Similar pattern of increasing liquid yield was observed in this catalyst. Hence, the increased availability of active centers provided by the catalyst ensures a higher yield of products. In HZSM-5SA, the temperature and time were 437 °C and 80 min. But in HZSM-5CA, the temperature was 441 °C and the reaction time was 91 min. In general, catalyst speeds up the reaction by reducing its temperature and time.

Characteristics of oil

Characteristics and properties of oil were determined using the Indian standard methods. Table 2 shows the properties of oil from thermal and catalytic pyrolysis. Kinematic viscosity (cSt) is the property that measures the oil’s resistance to flow under gravity. BS VI diesel typically has a kinematic viscosity of around 2.0 to 4.5 cSt at 40 °C, which lies on par of kinematic viscosity of PSW ranging from 2.4 to 2.7. Specific gravity of PPW which is 0.77 is on par with gasoline BS VI 2020 specification range 0.72–0.78. Cetane number is a measure of the combustion quality of diesel fuel during compression ignition. Higher cetane numbers indicate better

### Table 1 Product yield of catalytic pyrolysis

| Feedstock | Catalyst | Ratio | Temperature (°C) | Time (min) | Liquid yield (%) | Residue (%) | Gas yield (%) | Total conversion (%) |
|-----------|----------|-------|-----------------|------------|-----------------|-------------|--------------|------------------------|
| PSW       | No catalyst | -     | 450             | 22          | 84.63           | 4.04        | 11.32        | 95.96                  |
|           | HZSM-5SA | 10:1  | 446            | 16          | 89.13           | 2.50        | 8.36         | 97.5                   |
|           |           | 10:2  | 437            | 14          | 91.19           | 3.68        | 5.12         | 96.32                  |
|           |           | 10:3  | 448            | 15          | 88.88           | 4.46        | 6.65         | 95.54                  |
|           | HZSM-5CA | 10:1  | 450            | 19          | 90.34           | 5.04        | 4.62         | 94.96                  |
|           |           | 10:2  | 441            | 17          | 90.16           | 3.52        | 6.32         | 96.48                  |
|           |           | 10:3  | 437            | 16          | 89.18           | 2.60        | 8.22         | 97.4                   |
| PPW       | No catalyst | -     | 471            | 34          | 79.08           | -           | 20.92        | 100                    |
|           | HZSM-5SA | 10:1  | 463            | 25          | 81.08           | 0.17        | 18.75        | 99.83                  |
|           |           | 10:2  | 456            | 19          | 85.73           | 0.68        | 13.59        | 99.32                  |
|           |           | 10:3  | 460            | 21          | 80.07           | 0.10        | 19.83        | 99.90                  |
|           | HZSM-5CA | 10:1  | 469            | 31          | 78.17           | 1.67        | 20.16        | 98.33                  |
|           |           | 10:2  | 463            | 26          | 80.45           | 0.53        | 19.02        | 99.47                  |
|           |           | 10:3  | 470            | 29          | 79.74           | -           | 20.26        | 100                    |

## Page 7

Table 2 Properties of oil form thermal and catalytic pyrolysis

| Properties | PSW | PSW + HZSM-5SA | PPW | PPW + HZSM-5SA | Diesel Bharat Stage (BS VI 2020) nation wide | Gasoline (BS VI 2020) nation wide |
|------------|-----|-----------------|-----|-----------------|--------------------------------------------|--------------------------------------|
|            | 10:1 | 10:2           | 10:3| 10:1           | 10:2 | 10:3 | 10:1 | 10:2 | 10:3 |
| Kinematic viscosity (cSt) at 40 °C | 2.44 | 1.63 | 2.53 | 2.79 | 2.10 | 1.9 | 1.70 | 1.80 | 2.0–4.5 | 1.30–2.40 |
| Dynamic viscosity (cP) at 40 °C | 2.40 | 1.61 | 1.52 | 1.76 | 1.62 | 1.5 | 1.67 | 1.76 | – | – |
| Specific gravity | 0.94 | 0.93 | 0.92 | 0.92 | 0.77 | 0.79 | 0.80 | 0.76 | 0.82–0.84 | 0.72–0.78 |
| API gravity | 19 | 21 | 22 | 22 | 52.27 | 47.61 | 45.37 | 54.62 | – | – |
| Aniline point °F | 86 | 84 | 86 | 85 | 106 | 103 | 102 | 105 | – | – |
| Cloud point °C | –8 | –6 | –7 | –3 | 3 | 4 | 2 | 3 | –15 | – |
| Diesel Index | 16 | 18 | 19 | 19 | 55.41 | 49 | 46.3 | 57.3 | 40 | – |
| Cetane number | 21 | 23 | 23 | 23 | 48.79 | 44 | 42.4 | 50.1 | 51 | – |

a) Dynamic viscosity (cP) = kinematic viscosity @ 40 °C × density
b) API gravity = (141.5/specific gravity) – 131.5
c) Diesel Index = (Aniline point (°F) × API gravity)/100
d) Cetane number = (0.7 × Diesel Index) + 10

ignition quality. Hence, the pyrolysis oil will have good ignition quality and reduced emissions of pollutants like nitrogen oxides (NOx). Diesel Index is a calculated value used to characterize the ignition quality of diesel fuel. It is calculated from the density and distillation properties of the fuel. Higher values indicate better ignition quality. BS VI diesel typically has a Diesel Index of around 40 or higher [27]. Aniline point indicates the presence of aromatic content, PPW has 106 value of aniline point, it signifies that it helps reduce emissions of volatile organic compounds (VOCs) and particulate matter [28].

Gas chromatography–mass spectrometry (GC–MS) is an analytical method to identify different range of hydrocarbons present within a test sample. From GC–MS analysis, it was observed that pyrolysis product obtained with catalysts contains series of aliphatic hydrocarbons from carbon numbers \(C_8\) to \(C_{24}\) that it contains low-molecular-weight alkanes, alkenes, and some high-molecular-weight fractions. Ref [29], carried out catalytic fast pyrolysis of PS using eight different zeolites belonging to ZSM-5, zeolite-β, and zeolite-Y families. Zeolite-β hydrogen and zeolite-Y ammonia catalysts resulted in the formation of up to 50 wt.% of benzene. High temperatures led to a reduction in benzene yield and promoted the formation of styrene, α-methyl styrene, and ethyl benzene. The % area of hydrocarbons range present in pyrolytic oil is summarized in Table 3 and Table 4. Figure 4 shows the % area of petrol, kerosene, diesel fractions present in pyrolytic oil obtained using HZSM-5 catalyst. The diesel fraction is high in pyrolytic oil obtained from HZSM-5(\(H_2SO_4\)) compared with HZSM-5(HCl). Petrol and kerosene fractions are present in small amounts in both the pyrolytic oil. Figure 4 shows the wt.% of hydrocarbons present in the oil; it was calculated that 70.19 wt.% and 66.48 wt.% of diesel-like fractions were present in the oil yield obtained from HZSM-5\(_SA\) and HZSM-5\(_{CA}\), and the remaining hydrocarbons were similar to petrol and kerosene fractions.

Pyrolysis of polystyrene with regenerated catalyst

Regeneration of catalyst was performed according to the procedure given in the materials and methods section. Figure 5 shows the bar plot of regenerative ability of catalyst. The optimum ratio 10:1 was selected from the experimental runs with the catalyst provided in Table 1. The catalytic pores were active for three regenerated consecutive runs (RCA-1, RCA-2, and RCA-3); it is seen that liquid yield of 90.94 wt.% was maintained at the second regeneration run (RCA-2). The third run (RCA-3) with the regenerated catalyst showed a decrease in the liquid yield amounting to 80.15 wt.%, with an increase in gas yield. Catalyst performance decreased in RCA-3 owing to clogging of pores and decrease in acid sites [23].

Machine learning models

The correlation between the feature and target variables can be visualized using correlation matrix. Table 5 indicates the simulated dataset used to predict the total conversion of feedstock. Figure 6 shows the correlation matrix between feature and target variables, in which the values range from -1 to 1; the value 1 indicates the strong relation with the variables, -1 indicates negative linear relation, and 0 indicates no relation. It was observed that a strong relation exists between liquid yield and silica content, as well as between temperature and total conversion, with

## Page 8

coefficients close to 1. The comparison of actual and predicted yield for all the models is shown in Table 6 and Fig. 7. Nearly, 6 ML models were employed to predict the total conversion of pyrolysis products, in which KNN algorithm predicted poor \( R^2 \) value of 0.65, since KNN is very sensitive to outliers. Belden et al. [30] used KNN to fill the data gaps such as particle size, heating rate, and feed size, 90% of data were trained by KNN model. Random Forest shows prediction of \( R^2 \) 0.97 and RMSE of 0.028; hence, this model is robust and a reliable algorithm for the simulated dataset. High accurate prediction was observed in Gradient Boosting, with \( R^2 \) 0.984 and RMSE of 0.826. XGBoost model predicted the oil yield with high accuracy and mean absolute error (9.1%). This optimized model was used to predict the real waste composition from municipal solid waste (recycling facilities) [30]. Decision Tree is prone to overfitting, AdaBoost also demonstrated good performance with \( R^2 \) 0.95 and RMSE of 0.064. Support Vector Machine shows a moderate performance with \( R^2 \) 0.76. SVM could not handle complex relation in the simulated dataset. These models help to optimize the pyrolysis process and leads to high yields. They can be used to predict the outcome of the process and reduce the experimental trials. Moreover, optimized algorithms can be used in real-time applications, which considerably saves time and resources. Catalytic pyrolysis of face masks with waste-derived catalyst was optimized using ML models. Authors determined an integrated approach of response surface methodology (\( R^2 \) 0.95) and Decision Tree algorithm (\( R^2 \) 0.83). Both the approaches predicted a high accuracy and low error values. Machine learning models identified temperature as the predominant parameter to predict the oil yield of the process [31].

### Conclusion

This study employs the catalytic pyrolysis of polystyrene and polypropylene using wheat husk-derived HZSM-5 catalyst. This study also employed data-driven ML to investigate the catalytic pyrolysis process of PSW and PPW, targeting the total conversion of pyrolysis products. Models used were Random Forest, K-Nearest Neighbor, Support Vector Regression, Decision Tree, AdaBoost, and Gradient Boost. The precise summary of the findings is.

**Catalyst performance.**

| Component name | Area wt.% | Retention time (min) | Molecular formula |
|----------------|-----------|----------------------|-------------------|
| 1,3,7-Octraine-5-yne | 0.70 | 3.43 | \( C_8H_8 \) |
| Benzene, 1-propenyl- | 4.85 | 5.32 | \( C_9H_9 \) |
| Naphthalene, 1,2,3,4-tetrahydro- | 0.92 | 9.28 | \( C_{10}H_{12} \) |
| Benzene butanenitrile | 6.28 | 11.82 | \( C_{10}H_{11}N \) |
| Benzene, (2-methylene cyclopentyl) | 8.16 | 13.33 | \( C_{12}H_{14} \) |
| Semicarbazide, 4-phenethyl-3-thio- | 3.36 | 15.07 | \( C_9H_{13}N_3S \) |
| Benzene 1,1',-(1-butenylidene) bis- | 3.45 | 15.97 | \( C_{16}H_{16} \) |
| Benzeze 1,1'-[3-methyl-1-propene-1,3-diyl]bis- | 9.21 | 17.05 | \( C_{16}H_{16} \) |
| 1,2 Diphenylcyclopropane | 5.53 | 18.2 | \( C_{15}H_{14} \) |
| Tetracyclo[5.2.1.0(2,6).0(3,5) non-8-ene,4 methyl-4- phenyl- exo | 8.81 | 18.93 | \( C_{17}H_{17} \) |
| Bicyclo[2,1,1]hexane, 1,4-diphenyl- | 2.52 | 19.98 | \( C_{18}H_{18} \) |
| Propanedinitrile, 2[5-(methyl) (phenyl)amino,2,4pentadienylideno] | 6.91 | 20.52 | \( C_{15}H_{13}N_3 \) |
| Benzene, 1,1'-(methyl-2-butyynylidene)bis- | 9.26 | 21.27 | \( C_{17}H_{16} \) |
| 2,2'-Divinylbenzophenone | 4.88 | 22.75 | \( C_{17}H_{14}O \) |
| Cis,syn-4,5,6,6a,6b,7,8,12b-Octahydrobenzo(i)fluoranthene | 5.86 | 23.25 | \( C_{20}H_{20} \) |
| Ethanol,-2[5H-indeno[1,2-b]pyridinylene]-1-phenyl- | 1.53 | 24.7 | \( C_{20}H_{15}NO \) |
| 1,3,5,7,9,11,13,15,19,21,23-Cyclotetracosadodecane | 4.76 | 25.6 | \( C_{24}H_{24} \) |
| Benzene[3-(diphenyl methylene) cyclopentyl]- | 0.36 | 26.72 | \( C_{24}H_{22} \) |
| Thiocarbamic acid,N-N-dimethyl,S-1,3-diphenyl-2-butenyl ester | 7.26 | 27.82 | \( C_{19}H_{21} \) NOS |
| 1,3-Pentadiene,1,1-diphenyl,[Z] | 1.37 | 28.85 | \( C_{16}H_{13} \) |
| 1,2,3,4-Tetrahydroisoquinolin-4-one,N-benzoyl-6,7 dimethoxy- | 1.59 | 30.1 | \( C_{23}H_{21}N \) |
| Benzene[3-(diphenyl methylene) cyclopentyl]- | 1.20 | 30.8 | \( C_{24}H_{22} \) |
| Ethene,1-(anthracen-9-yl)-2[4-cyanophenyl](E) | 0.83 | 35.4 | \( C_{23}H_{15}N \) |

## Page 9

Table 4 Pyrolytic oil GC-MS composition of PSW + HZSM-5<sub>CA</sub>

| Component name                  | Area wt.% | Retention time (min) | Molecular formula |
|---------------------------------|------------|----------------------|-------------------|
| 3,5-Octadynne                  | 1.07      | 3.53                 | C<sub>8</sub>H<sub>10</sub>     |
| Benzene, 1-propenyl            | 2.69      | 5.62                 | C<sub>9</sub>H<sub>9</sub>     |
| Bicyclo(4.2.0)octa-1,3,5-triene,3-methyl | 1.11      | 6.43                 | C<sub>9</sub>H<sub>10</sub>     |
| Naphthalene, 1,2,3,4-tetrahydro- | 2.93      | 8.98                 | C<sub>10</sub>H<sub>12</sub>     |
| 1H-indene, 3-methyl            | 1.70      | 9.63                 | C<sub>10</sub>H<sub>10</sub>     |
| (1-methylene pent-2enyl) benzene | 1.05      | 11.88                | C<sub>12</sub>H<sub>14</sub>     |
| 1-penten-4-yn-3-ol, 1-phenyl      | 4.31      | 12.93                | C<sub>11</sub>H<sub>10</sub>O     |
| Aziridine, 1-(1,2,3,4-tetrahydro-2-naphthyl) | 6.07      | 14.62                | C<sub>12</sub>H<sub>15</sub>N     |
| Bi-1,3,5-cycloheptatrien-1-yl      | 5.08      | 16.02                | C<sub>14</sub>H<sub>14</sub>     |
| Benzene, 2,6-dimethyl-1-(phenyl methyl) | 2.54      | 16.62                | C<sub>15</sub>H<sub>16</sub>     |
| Tetra cyclo(4.2.1.0(3,7).0(2,9)) non-4-ene,4-phenyl | 3.10      | 17.5                 | C<sub>17</sub>H<sub>18</sub>     |
| 1H-Indene-1-ol,2,3-dihydro-3-phenyl | 4.95      | 18.85                | C<sub>15</sub>H<sub>14</sub>O     |
| Tetracyclo(5.2.1.0(2,6),0(3,5) non-8-ene,4-methyl-4-phenyl-exo | 4.67      | 19.53                | C<sub>17</sub>H<sub>18</sub>     |
| Methanone,(2-(1-methylethyl) phenyl)phenyl | 6.17      | 20.82                | C<sub>16</sub>H<sub>16</sub>O     |
| 1-Phenyl-4-(3,5-dimethylphenyl)buta-1,3-diene | 2.10      | 22.20                | C<sub>18</sub>H<sub>18</sub>     |
| Tricyclo(9.2.2.2(4,7)heptadeca-1(14),2.4(17),5.7(16),11(15),12-heptene | 6.42      | 23.55                | C<sub>17</sub>H<sub>16</sub>     |
| Cis,syn-4,5,6,6a,6b,7,8,12b-octahydrobenzo(i)flurorhene | 4.68      | 25.20                | C<sub>20</sub>H<sub>20</sub>     |
| Cis,syn-4,5,6,6a,6b,7,8,12b-octahydrobenzo(i)flurorhene | 6.94      | 25.83                | C<sub>20</sub>H<sub>20</sub>     |
| Cis,anti-4,5,6,6a,6b,7,8,12b-octahydrobenzo (i) fluroranthene | 5.44      | 26.22                | C<sub>20</sub>H<sub>20</sub>     |
| Spiro(2,3)hexane-5-carboxylic acid,1,1,-diphenyl-,methyl ester- | 3.06      | 28.75                | C<sub>20</sub>H<sub>20</sub>O<sub>2</sub> |
| Benzenamine,N-((2-(1-methyl ethyl)phenyl))phenyl methylene | 4.75      | 29.33                | C<sub>22</sub>H<sub>21</sub>N     |
| 1,3,5,7,9,11,13,15,17,19,21,23-Cyclotetracosadodecane | 1.81      | 31.00                | C<sub>24</sub>H<sub>24</sub>     |
| 4-Oxatricyclo(6.3.0.0.(2,6)) undecan-5-one-1-carboxylic acids,10-methylene-9-phenyl-,methyl ester- | 5.16      | 37.00                | C<sub>19</sub>H<sub>20</sub>O<sub>4</sub> |
| 6-Chloro-3(2-nitro-1-phenylethyl)-3,4-dihydro-1H-naphthalen-2-one | 1.45      | 27.70                | C<sub>16</sub>H<sub>12</sub>NO<sub>4</sub> |
| [18]-Annulene                    | 1.85      | 32.02                | C<sub>18</sub>H<sub>18</sub>     |
| 8-Oxabicyclo(4.3.0)nonane-4,9-dione,3,3-diphenyl- | 1.65      | 32.97                | C<sub>20</sub>H<sub>18</sub>O<sub>3</sub> |
| 3-Benzyl-2-phenyl-2,3,4,5-tetrahydro-1H-benzo(d)-azepine | 4.64      | 33.37                | C<sub>23</sub>H<sub>23</sub>N     |
| Benzenemethamine,a-(2-imino-1-methyl-2-phenylethylidene)-N-phenyl- | 1.97      | 34.05                | C<sub>22</sub>H<sub>19</sub>N<sub>2</sub> |
| 3-Oxabicyclo(3.3.0)octan-2-one,7-diphenylmethylene-E- | 0.55      | 34.35                | C<sub>21</sub>H<sub>20</sub>O<sub>3</sub> |

Fig. 4 Fuels % in pyrolytic oil

Fig. 5 Regeneration yield

© Springer

## Page 10

Table 5 Simulated dataset to predict the total conversion of feedstock

| Parameters                  | Data          |
|----------------------------|---------------|
| Feedstock                  | PSW, PPW     |
| Particle size (mm)         | 2.5–4        |
| Condensation temperature (°C) | 20–30        |
| Catalyst                   | No catalyst, HZSM-5SA, HZSM-5CA |
| Calcination temperature (°C) | 650–800      |
| Silica content (wt.%)      | 0.5–5.5      |
| Total acidity mmol g\(^{-1}\) | 0.05–1.5     |
| Ratio                      | 1–5          |
| Reaction temperature (°C) | 400–500      |
| Reaction time (min)       | 80–90        |
| Liquid yield (wt.%)        | 75–93        |
| Residue (wt.%)             | 1–5          |
| Gas yield (wt.%)            | 2–12         |
| Total conversion (wt.%)    | 95–99        |

- HZSM-5 catalyst derived from wheat husk showed high liquid yield (91.19 wt.% for PSW and 85.73 wt.% for PPW) when treated with HZSM-5\(_SA\).

Table 6 Model performance on the dataset

| Parameter | Model name | R² | RMSE |
|-----------|------------|----|------|
| Total conversion (wt.%) | Random forest regressor | 0.998 | 0.028 |
|           | Support vector regression | 0.920 | 0.423 |
|           | K-Nearest neighbors | 0.698 | 0.826 |
|           | Decision tree regressor | 0.987 | 0.045 |
|           | AdaBoost regressor | 0.996 | 0.064 |
|           | Gradient boost regressor - | 0.984 | 0.019 |

- Catalyst maintained its efficacy over three regeneration cycles, achieving a liquid yield of 90.94 wt.% up to three regeneration runs.
- 66.48% of the hydrocarbons produced were similar to Bharat Stage VI 2020 diesel and gasoline fuels.

Machine Learning application.

- Data-driven ML models were employed to predict the total conversion of pyrolysis products.
- The Gradient Boost regressor model exhibited superior predictive capability with an R² value of 0.984 and RMSE of 0.019.

Fig. 6 Correlation matrix

| Particle Size | Condensation Temperature | Calcination Temperature | Silica content | Total acidity | Ratio | Temperature (°C) | Gas yield (%) | Total conversion (%) |
|---------------|----------------------------|--------------------------|----------------|---------------|---------|-----------------|----------------|------------------------|
| 1.00          | 0.16                        | 0.04                    | 0.07          | 0.02          | 0.04   | 0.16            | 0.04           | 0.06                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 0.07          | 0.08          | 0.09   | 0.01            | 0.02           | 0.02                   |
| 1.00          | 0.03                        | 0.02                    | 

## Page 11

Fig. 7 a–f Actual vs predicted fit for different algorithms: a KNN, b Random Forest, c Gradient Boost, d Decision Tree, e AdaBoost, f Support Vector

## Page 12

Results highlight the superior predictive capability of Gradient Boost in determining total conversion of pyrolysis products, indicative of its adeptness with structured data. The study underscores the feasibility of producing a cost-effective catalyst from agricultural biomass, specifically wheat husk, which exhibits superior performance compared to other commercial catalysts when applied on a large scale.

References

1. Al-Awsh WA, Baghabra Al-Amoudi OS, Al-Osta MA et al (2021) Experimental assessment of the thermal and mechanical performance of insulated concrete blocks. J Clean Prod 283:124624. https://doi.org/10.1016/j.jclepro.2020.124624
2. Rex P, Miranda LR (2023) Co- pyrolysis of real - world plastics polystyrene, polypropylene and low - density polyethylene, its thermal behaviour and kinetic studies. Int J Environ Sci Technol. https://doi.org/10.1007/s13762-023-05227-7
3. Park C, Lee J (2021) Pyrolysis of polypropylene for production of fuel-range products: effect of molecular weight of polypropylene. Int J Energy Res 45:13088–13097. https://doi.org/10.1002/er.6635
4. Rex P, Miranda LR (2020) Catalytic activity of acid-treated biomass for the degradation of expanded polystyrene waste. Environ Sci Pollut Res 27:438–455. https://doi.org/10.1007/s11356-019-07034-5
5. Kartik S, Balsora HK, Sharma M et al (2022) Valorization of plastic wastes for production of fuels and value-added chemicals through pyrolysis – a review. Therm Sci Eng Prog 32:101316. https://doi.org/10.1016/j.tsep.2022.101316
6. Wang J, Ma Y, Li S, Yue C (2024) Catalytic pyrolysis of polystyrene in different reactors: effects of operating conditions on distribution and composition of products. J Anal Appl Pyrolysis 177:106366. https://doi.org/10.1016/j.jaap.2024.106366
7. Nabgan W, Ansari MZ, Ikram M et al (2024) Sustainable colex-resistant Ca-Al nano-sized catalyst for cogenerating hydrogen and high-value liquid fuels via pyrolysis catalytic steam reforming reaction of the polystyrene-phenol mixture. Appl Catal B Environ. https://doi.org/10.1016/j.apcatb.2023.123405
8. Amjad U-S, Tajjamaal A, Ul-Hamid A et al (2022) Catalytic cracking of polystyrene pyrolysis oil: effect of Nb2O5 and NiO/Nb2O5 catalyst on the liquid product composition. Waste Manag 141:240–250. https://doi.org/10.1016/j.wasman.2022.02.002
9. Nabgan W, Alqaraghuli H, Nabgan B et al (2023) Facile synthesis of precious metal-free Ti-Cu nano-catalyst for enhanced hydrogen and liquid fuels production from in-situ pyrolysis-catalytic steam reforming reaction of polystyrene waste dissolved in phenol. Appl Catal B Environ 325:122279. https://doi.org/10.1016/j.apcatb.2022.122279
10. Sul Jung J, Pyo S, Park Y et al (2021) Effect of desilication of HZSM-5 on the catalytic pyrolysis of polystyrene. Mater Lett 300:130107. https://doi.org/10.1016/j.matlet.2021.130107
11. Kamireddi D, Terapalli A, Sridevi V et al (2023) Microwave-assisted In-situ catalytic co-pyrolysis of polypropylene and polystyrene mixtures: response surface methodology analysis using machine learning. J Anal Appl Pyrolysis. https://doi.org/10.1016/j.jaap.2023.105984
12. Potnuri R, Surya DV, Rao CS et al (2023) A review on analysis of biochar produced from microwave-assisted pyrolysis of agricultural waste biomass. J Anal Appl Pyrolysis. https://doi.org/10.1016/j.jaap.2023.106094
13. Cheng Y, Ekici E, Yildiz G et al (2023) Applied machine learning for prediction of waste plastic pyrolysis towards valuable fuel and chemicals production. J Anal Appl Pyrolysis 169:105857. https://doi.org/10.1016/j.jaap.2023.105857
14. Alabdrabalnabi A, Gautam R, Mani Sarathy S (2022) Machine learning to predict biochar and bio-oil yields from co-pyrolysis of biomass and plastics. Fuel. https://doi.org/10.1016/j.fuel.2022.125303
15. Ren XY, Cao JP, Zhao SX et al (2021) Insights into coke location of catalyst deactivation during in-situ catalytic reforming of lignite pyrolysis volatiles over cobalt-modified zeolites. Appl Catal A Gen 613:118018. https://doi.org/10.1016/j.apcat.2021.118018
16. Sharuddin SDA, Abnisa FD (2018) Pyrolysis of plastic waste for liquid fuel production as prospective energy resource Pyrolysis of plastic waste for liquid fuel production as prospective energy resource. Mater Sci Eng. https://doi.org/10.1088/1757-899X/334/1/012001
17. Durgude SA, Ram S, Kumar R et al (2022) Synthesis of mesoporous silica and graphene-based FeO and ZnO nanocomposites for nutritional biofortification and sustained the productivity of rice (Oryza sativa L.). J Nanomater. https://doi.org/10.1155/2022/5120307
18. Li Y, Nishi YD et al (2022) Deactivation mechanism and regeneration effect of bi-metallic Fe-Ni/ZSM-5 catalyst during biomass catalytic pyrolysis. Fuel 312:122924. https://doi.org/10.1016/j.fuel.2021.122924
19. Qi J, Xu P, Hu M et al (2024) Machine learning-driven prediction and optimization of pyrolysis oil and limonene production from waste tires. J Anal Appl Pyrolysis 177:106296. https://doi.org/10.1016/j.jaap.2023.106296
20. Hai A, Bharath G, Patah MFA et al (2023) Machine learning models for the prediction of total yield and specific surface area of biochar derived from agricultural biomass by pyrolysis. Environ Technol Innov 30:103071. https://doi.org/10.1016/j.eti.2023.103071
21. Li Y, Gupta R, Zhang Q, You S (2023) Review of biochar production via crop residue pyrolysis: development and perspectives. Bioresour Technol 369:128423. https://doi.org/10.1016/j.biortech.2022.128423
22. Rahiman MK, S S, Rex P, et al (2024) Internal combustion engine fuel synthesis, suitability, physical property evaluation using mixing models and backpropagation ANN algorithm. Eng Appl Artif Intell 132:107970. https://doi.org/10.1016/j.engappai.2024.107970
23. Premalatha NRP, Angelo M et al (2021) Pyrolysis of polypropylene waste using sulfonated carbon catalyst synthesized from sugarcane bagasse. J Mater Cycles Waste Manag. https://doi.org/10.1007/s10163-021-01188-6
24. Krishna BB, Singh R, Bhaskar T (2015) Effect of catalyst contact on the pyrolysis of wheat straw and wheat husk. Fuel 160:64–70. https://doi.org/10.1016/j.fuel.2015.07.065
25. Shaheen SM, Antoniadis V, Shahid M et al (2022) Sustainable applications of rice feedstock in agro-environmental and construction sectors: a global perspective. Renew Sustain Energy Rev. https://doi.org/10.1016/j.rser.2021.111791
26. Valizadeh B, Valizadeh S, Kim H et al (2024) Production of light olefins and monocyclic aromatic hydrocarbons from the pyrolysis of waste plastic straws over high-silica zeolite-based catalysts. Environ Res. https://doi.org/10.1016/j.envres.2023.118076
27. Anuar Sharuddin SD, Abnisa F, Wan Daud WMA, Aroua MK (2017) Energy recovery from pyrolysis of plastic waste: study on non-recycled plastics (NRP) data as the real measure of plastic waste. Energy Convers Manag 148:925–934. https://doi.org/10.1016/j.enconman.2017.06.046

## Page 13

28. Bhoi PR, Rahman MH (2022) Hydrocarbons recovery through catalytic pyrolysis of compostable and recyclable waste plastics using a novel desk-top staged reactor. Environ Technol Innov 27:102453. https://doi.org/10.1016/j.eti.2022.102453
29. Dhar P, Vinu R (2018) Microwave-assisted catalytic solvolysis of lignin to phenols: kinetics and product characterization. ACS Omega 3:15076–15085. https://doi.org/10.1021/acsomega.8b01509
30. Belden ER, Rando M, Ferrara OG et al (2023) Machine learning predictions of oil yields obtained by plastic pyrolysis and application to thermodynamic analysis. ACS Eng Au 3:91–101. https://doi.org/10.1021/acsengineeringau.2c00038
31. Hooda S, Patel P, Mondal P (2024) Predictive modeling and multiparametric optimization of catalytic pyrolysis of disposable face mask using a combinational approach of response surface methodology and machine learning: insights into the influence of waste-derived catalyst. J Clean Prod. https://doi.org/10.1016/j.jclepro.2024.142761

Publisher's Note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law.

