## Page 1

Article

**Incineration Kinetic Analysis of Upstream Oily Sludge and Sectionalized Modeling in Differential/Integral Method**

**Yanqing Zhang 1, Xiaohui Wang 2, Yuanfeng Qi 1, * and Fei Xi 1**

1 School of Environmental and Municipal Engineering, Qingdao University of Technology, Qingdao 266033, China; zyq_luck@163.com (Y.Z.); vadaxi@163.com (F.X.)

2 Technical Test Center of Shengli Oil Field, Dongying 257001, China; wxhui583@126.com

* Correspondence: qiyuanfeng@qut.edu.cn; Tel.: +86-5328507126

Received: 27 December 2018; Accepted: 25 January 2019; Published: 29 January 2019

**Abstract:** As the most significant solid residue generated in the oil production industry, upstream oily sludge was regarded as hazardous waste in China due to its toxicity and ignitability, and to date, the incineration process has been considered the most efficient method in practice. Due to the complicated components of oily sludge, a kinetic model of the incineration process was difficult to build, and is still absent in engineering use. In this study, multiple non-isothermal thermogravimetric analysis (TGA) and differential scanning calorimetry (DSC) analysis were applied for the kinetic analysis of upstream oily sludge in air conditions. A viewpoint regarding the rules to sectionalize the reaction stages was raised, and a differential integral method to obtain the incineration kinetic model was provided. The results showed that four stages that were divided based on the weight-loss regions in the TGA curves and the endothermic/exothermic sections in the DSC curves were suitable to obtain an incineration kinetic model of oily sludge. The integral method was beneficial for obtaining the average activation energy of each stage, and the differential method was suitable for gaining the nth-order reaction rate equation and the pre-exponential factor before the operating temperature became lower than 635.968 °C. The average activation energies of stages one, two, three, and four were 60.87 KJ/mol, 78.11 KJ/mol, 98.82 KJ/mol, and 15.96 KJ/mol, respectively. The nth-order reaction rate equations and pre-exponential factors of stages one, two, and three were 0.82, 3.50, and 2.50, and \(e^{13.32\min^{-1}}\), \(e^{19.69\min^{-1}}\), and \(e^{21.00\min^{-1}}\), respectively.

**Keywords:** oily sludge; incineration; kinetic; modeling; differential/integral method

1. Introduction

Upstream oily sludge is the most significant solid waste generated in the oil production industry, and is mainly discharged from the crude oil storage process [1,2]. Ordinarily, crude oil is housed in oil tanks prior to being refined to petroleum products, and the heavier species are separated and settled at the bottom of the storage tanks [3–5]. The solid sediments are the major components of upstream oily sludge, which contains a high concentration of complex petroleum hydrocarbons (PHCs, e.g., asphaltenes, resins, and tar), fine solids, and heavy metals [6,7]. On account of the toxicity and ignitability characteristics, which represented a significant adverse effect to ecosystem and human health, both upstream and downstream oily sludge have been regarded as hazardous waste in China since 2008 [8–10]. A variety of oil recovery and/or sludge disposal methods have been studied for the treatment of upstream oily sludge, such as thermal treatment (incineration or pyrolysis) [11–13], solidification [14], solvent extraction [15,16], photocatalysis [17], ultrasonic treatment [18], and biodegradation [18–21]. In China, the incineration process was identified as

## Page 2

the most efficient method for the disposal of upstream oily sludge, and has been successfully designed, established, and commercialized in the last few years. However, the other mentioned methods have been rarely applied in practice for failing to reach a compromised balance between satisfying the strict environmental regulations and maintaining a reasonable operating cost [22,23]. Various incinerators such as circulating fluidized bed combustion, rotary kiln, and chain boiler combustion were adopted in the industrial application and operated with a combustion temperature between 730–1200 °C [1,12,23]. Furthermore, excess air and auxiliary fuels were indispensable for the incineration process. The incineration product was directly affected by a variety of factors, including the pretreatment method, operating temperature, residence time, feedstock quality, and addition of auxiliary fuels [24].

Most of the current studies focused on the thermal co-treatment of upstream oily sludge with auxiliary solid waste and/or the by-products that exist in gaseous phases and solid residue [22,25,26]. Generally, thermal analysis occupied the pivotal position throughout the thermal treatment of solid waste, and was frequently studied in the dehydration, carbonization, and incineration of industrial waste such as red mud, sewage sludge, and antibiotic residues [27–29]. The thermogravimetric analysis (TGA) test was a representative non-isothermal method for thermal kinetics analysis that was sensitive enough to exhibit the weight loss of the reactant with the operating temperature/time. It was usually applied for the thermal decomposition of certain reactants in air or nitrogen conditions. Ordinarily, the reaction kinetics of thermal decomposition was represented by the nth-order reaction rate equation [30–33] (see Equations (1)–(3)). Furthermore, the Arrhenius equation (Equation (4)) was commonly utilized to describe the reaction rate constant.

\[
d\alpha/dt = K(T)f(\alpha) \tag{1}
\]

\[
\alpha = (W_i - W_l/W_i - W_e) \times 100\%, \alpha \in (0\% - 100\%) \tag{2}
\]

\[
f(\alpha) = (1 - \alpha)^n \tag{3}
\]

\[
K(T) = Aexp(-E_a/RT) \tag{4}
\]

where \( t \) and \( T \) are the operating time and temperature; \( \alpha \) is the conversion ratios of the reactant; and \( d\alpha/dt \) is the relationship between the instantaneous conversion ratio and the operating time. In Equation (2), \( W_i, W_n, \) and \( W_e \) are the initial weight, weight at a certain time, and the final weight of the reaction, respectively. In Equations (1) and (4), \( K(T) \) is the reaction rate constant. In Equation (3), \( f(\alpha) \) is the nth-order reaction rate equation, and \( n \) is the reaction order. Meanwhile, in Equation (4), \( A \) is the pre-exponential factor; \( E_a \) is the activation energy; and \( R \) is the gas constant.

The main objective for thermal kinetics analysis was to obtain the basic three elements [33], i.e., the activation energy (\( E_a \)), the pre-exponential factor (\( A \)), and the representation of the nth-order reaction rate equation (\( f(\alpha) \)). Obviously, it was imprecise to distinguish the mass signal versus time or temperature in a single isothermal or non-isothermal thermogravimetric test. Thus, multiple non-isothermal thermogravimetric analyses were often applied for the thermal kinetic studies. If the relationships between the operating temperature and reaction time were in the form of Equation (5), and meanwhile, the heating rate was constant in a certain TGA test, Equation (1) could be re-written as Equation (6):

\[
T = \beta t + T_0 \Rightarrow dT/dt = \beta \tag{5}
\]

\[
d\alpha/dt = A/\beta \times exp(-E_a/RT)f(\alpha) \tag{6}
\]

where \( T \) and \( T_0 \) are the operating temperature and initial temperature, respectively; \( \beta \) is the heating rate, \( d\alpha/dt \) is the relationships between the instantaneous conversion ratios and the operating temperature.

Equation (6) was the basic differential form for the study of thermal kinetic analysis, which represented the relationships between the instantaneous conversion ratios of the reactant with \( T \) under certain heating rates (\( \beta \)). The Friedman method [34] and Coats–Redfern method [35]

## Page 3

were obtained by rearranging Equation (6) and applied to the thermal kinetic analysis in the pyrolysis process of oily sludge, effectively [12]. However, limitations for differential methods still existed and were mainly attributed to \(d\alpha / dT\), which was dramatically affected by the background noise of the TGA test [36–40]. Therefore, the activation energy \((E_a)\) obtained in differential methods was imprecise.

Based on Equation (6), the integral method for the study of thermal kinetic analysis could be deduced as follows:

\[
d\alpha / dT = \frac{A}{\beta} \exp(-E_a / RT) f(\alpha) \Rightarrow \frac{1}{f(\alpha)} d\alpha = \frac{A}{\beta} e^{-E_a / RT} dT \tag{7}
\]

\[
G(\alpha) = \int_0^1 \frac{1}{f(\alpha)} d\alpha = \frac{A}{\beta} \int_{T_o}^T e^{-E_a / RT} dT \tag{8}
\]

where \(G(\alpha)\) is the integral Equation of \(f(\alpha)\); and \(T_o\) and \(T\) are the initial and final operating temperature, respectively.

The activation energy \((E_a)\) and pre-exponential factor (A) could be obtained by rearranging Equation (8), and the negative effect of background noise could be avoided. However, the solution of the nth-order reaction rate equation \(f(\alpha)\) and the reaction order (n) were hard to obtain. Therefore, both the differential method and integral method have their advantages and limitations during the acquisition of the activation energy, pre-exponential factor, and the nth-order reaction rate equation.

The pyrolysis kinetics analysis of oily sludge or plastic was reported in previous studies and the methods that were used are listed in Table 1, including the utilized thermal test method, the modeling method, and the basic three elements \((E_a, A, \text{ and } f(\alpha) \text{ or } n)\).

| Materials | Atmosphere | Thermal Test Method | Modeling Method | Basic Three Elements | Reference |
|-----------|------------|-------------------|-----------------|----------------------|------------|
| Oil sludge, Phenolic plastic | Nitrogen | TGA/DTG | Integral | \(E_a\) | [11,34] |
| Oil sludge | Nitrogen | TGA | Differential | \(E_a, A \text{ and } n\) | [12] |
| Polyurethane Foams | Nitrogen | TGA | Differential | \(E_a\) | [30,31] |
| Chalcogenide Ge\(_2\)Sb\(_2\)Te\(_5\) | Nitrogen | DSC | Integral | \(E_a\) | [36] |
| Polyurethane | Nitrogen | TGA | Differential | \(E_a, A \text{ and } n\) | [37] |
| Rice husk | Nitrogen | TGA | Integral | \(E_a\) | [39] |

TGA: thermogravimetric analysis; DTG: derivative thermogravimetric analysis; DSC: differential scanning calorimetry.

The reaction schemes of upstream oily sludge incineration were extremely complex due to the complicated composition; meanwhile, the reaction mechanism and the corresponding kinetic parameters for the incineration of various intermediate products and by-products may differ with the change of heating rate and operating temperature regions. It is difficult to identify or distinguish whether or not the kinetics model is suitable for the different reaction stages during the incineration process only on the basis of TGA curves. However, few studies have been available concerning the incineration reaction kinetics or in both differential and integral modeling methods for upstream oily sludge.

The aims of the present work were as follows. (1) Both the multiple non-isothermal thermogravimetric analysis (TGA) and differential scanning calorimetry (DSC) were performed to study the incineration thermal kinetic of oily sludge, simultaneously. (2) The work aimed to provide a new viewpoint to sectionalize the reaction stages in TGA/DSC curves. (3) The work aimed to present and utilize a comprehensive differential integral method to obtain the incineration kinetics model in different reaction stages.

## Page 4

## 2. Materials and Methods

### 2.1. Materials and Reagents

Purified air for DSC/TGA analysis was purchased from Qingdao Fengtai Co., Ltd. (Qingdao, China). Oxygen gas for the heating value test, with 99.99% purity, was purchased from Qingdao Chunfeng Co., Ltd. (Qingdao, China). The upstream oily sludge that was utilized in this study was obtained from a temporary storage bin in Shengli Oil Field, Dongying, Shandong province, China, and the samples appear to be viscous and black block.

### 2.2. Apparatus and Methods

The upstream oil sludge was dried in a recycle ventilation drier for 24 h at 105 °C; then, the heating value and ash content of the dried sample was analyzed by an automatic oxygen bomb calorimeter (SDAC6000, Sunday, Changsha, China) and automatic ash Fusion Tester (SDAF105b, Sunday, Changsha, China), respectively. The test of bulk density and moisture content for the undried upstream oily sludge was the same as that in previous studies [27,29].

First, seven to 15 mg of undried upstream oily sludge was employed for the TGA/DSC test and carried out in a SDT Q600 thermal analyzer (TA instrument, New Castle, PA, USA) under air atmosphere. In order to simulate the oxygen-rich conditions applied in practical incineration processes, ratios of the purified air to the initial weight of oily sludge were maintained over 10.00 mL/min to 1.00 mg. The operating temperatures for the TGA/DSC test were performed from 30 ± 2.5 °C to 900 °C. The heating rates (β<sub>n</sub>) were five K/min, 10 K/min, 15 K/min, 20 K/min, and 25 K/min, and were labeled as β<sub>a</sub>, β<sub>b</sub>, β<sub>c</sub>, β<sub>d</sub>, and β<sub>e</sub>, respectively. The sample of each experiment was weighted within a thousandth of an error and loaded into the quartz disk, which settled in the center of the equipment. A K-type thermocouple was inserted beside the quartz disk for measuring the operating temperature. Before the formal thermal test, the purified air controlled by a rotameter was injected into the equipment and lasted at least two hours for the purpose of purging. When the run was finished, the air was kept flowing until the temperature of the system returned to room temperature. The TGA and DSC data were simultaneously recorded, and the results of each experiment were repeated twice and averaged.

## 3. Results and Discussion

### 3.1. Sectionalized Rules and Peak-Thermal Kinetic Analysis

#### 3.1.1. Characteristics of the Upstream Oily Sludge

Features of the upstream oily sludge are represented in Table 2. Compared with the characteristics of the oily sludge, which was studied by Jing [8] and Xu [9], the upstream oily sludge had higher ash content and heating values, but lower moisture, which was attributed to the quality of the crude oil and the additives that were utilized in the recovery and dehydration processes.

| Parameters                  | Heating Values (MJ/Kg, dry basis) | Ash Content (wt.%, dry basis) | Moisture (wt.%) | Bulk Density (kg/m³) |
|-----------------------------|----------------------------------|-------------------------------|----------------|-------------------|
| Values                     | 35.45 ± 3.64                      | 57.56 ± 1.23                  | 3.24 ± 1.08    | 1366.25 ± 46.73 |

#### 3.1.2. Sectionalized Rules for the Incineration Process of Upstream Oily Sludge

The results of TGA/DSC tests under oxygen-rich conditions for upstream oily sludge are shown in Figure 1 for when the heating rates of β<sub>n</sub> were β<sub>a</sub> = 5 K/min (Figure 1A), β<sub>b</sub> = 10 K/min (Figure 1B), β<sub>c</sub> = 15 K/min (Figure 1C), β<sub>c</sub> = 20 K/min (Figure 1D), and β<sub>d</sub> = 25 K/min (Figure 1E).

## Page 5

As shown in the five TGA curves (Figure 1A–E), the weight loss of upstream oily sludge in the incineration process was 45–47%, and three declining regions were simultaneous obtained. The first weight loss region was obtained from 30 °C to 280–350 °C, and the weight loss was 15–20%. The second weight loss region of 25–30% was obtained with the operating temperature ranging from 280–350 °C to 461.45–553.637 °C. The third weight loss region started at 589.248–630.992 °C with a slight weight loss of 1.5–5%.

As it was shown in the five DSC curves (Figure 1A–E), two significant exothermic reactions were detected at 237.905–391.764 °C and 341.465–553.637 °C, sequentially. It was the same as reported in the TGA/DTG test for the pre-dried oily sludge in nitrogen atmosphere [11,12]. Je-Lueng [12] considered that the former exothermic reactions in the pyrolysis process were attributed to the volatilization of volatile contents such as combined water, small hydrocarbons, and small molecular acids, while the latter exothermic reactions were caused by the decomposition of macromolecular compounds,

## Page 6

such as for instance, tar, aromatic hydrocarbons, and cycloalkanes. Based on the above-mentioned studies, we inferred that the continuous exothermic reactions in the incineration process were possibly attributed to the volatilization and/or combustion of the volatile contents (in lower temperature region) and macromolecular compounds (in the higher temperature region), respectively. Although the components of volatile contents and macromolecular compounds were not the main objective of this work, the kinetics of each exothermic reaction seemed to be quite different. When the operating temperature exceeded 600 °C, with the increase of the heating rate, an endothermic phenomenon was gradually detected, which can probably be attributed to the decomposition of inorganic carbonate [27,28].

When the operating temperature was lower than 237.905 °C (Figure 1A–E), no exothermic or endothermic phenomenon occurred in the DSC curves, but a significant weight loss was observed in the TGA curves. When the exothermic or endothermic phenomenon appeared, the weight loss simultaneously accelerated. Both the endothermic and exothermic peak simultaneously shifted to the right with the increase of heating rate from \(\beta a\) to \(\beta e\), and it was more sensitive and conspicuous in the exothermic regions.

Different types of volatilization decomposition and/or combustion reactions probably occurred in different weight loss regions, which were attributed to the complex components that existed in the upstream oily sludge. Therefore, both the mechanism and kinetic model changed with the increase of operating temperature. Based on whether the endothermic and/or exothermic reactions occurred (or not) in DSC tests, the TGA curves could be sectionalized as four weight loss stages; these are shown in Figure 2A.

Figure 2. Cont.

## Page 7

As it was shown in Figure 1A, the ending temperature was 511.05–550.93 K in Stage 1, and no endothermic or exothermic reaction was detected, but a 10% weight loss ratio was obtained. The first and second exothermic reaction occurred in Stage 2 (weight loss = 10%) and Stage 3 (weight loss = 20%), and the ending temperatures were 614.62–664.91 K and 719.15–822.69 K, respectively. As shown in Figure 1B–E, the weight loss in the TGA curve caused by the endothermic phenomenon started at 614.422 °C, 620.927 °C, 627.884 °C, and 630.992 °C, respectively. Meanwhile, the DSC curve of each \(\beta_n\) (10 K/min, 15 K/min, 20 K/min, and 10 K/min) showed that the endothermic temperature regions were 635.968–684.208 °C, 655.017–726.35 °C, 659.994–776.673 °C, and 664.713–759.575 °C, respectively. Therefore, the temperature regions for the incineration kinetic modeling of Stage 4 should be set as 635.968–900.00 °C. The thermal parameters such as the weight loss ratios and peak temperature at \(\beta n\) (\(n = a, b, c, d, and e\)) were simultaneously obtained in Table 3.

### Table 3. Thermal characteristics of upstream oily sludge in stages one through four.

| Parameters                  | Stage 1 | Stage 2 | Stage 3 | Stage 4 |
|-----------------------------|---------|---------|---------|---------|
| DSC                         | Endo/Exo 1 | ND 2    | Exo     | Exo     |
| TGA                         | Weight Loss | 10%    | 10%     | 20%     |
| \(\beta_a = 5\) K/min         | ND      | 562.974 | 695.604 | ND     |
| Peak temperature at \(\beta_c\) | \(\beta_c = 15\) K/min | ND | 598.507 | 740.092 | 965.624 |
| \(\beta_d = 20\) K/min         | ND      | 618.030 | 742.590 | 993.691 |
| \(\beta_e = 25\) K/min         | ND      | 623.446 | 768.950 | 987.380 |
| \(ln(\beta_n / T_p^2) - 1 / T_p\) | ND      | 64.43 ± 5.34 | 90.71 ± 13.35 | 102.11 ± 28.93 |
| \(R^2\)                      | ND      | 0.9798 | 0.9389 | 0.8616 |

Note: 1. Endothermic (Endo)/Exothermic (Exo); 2. Not Detected.

It was not the weight loss, but rather the conversion ratios of the reactant that were employed in the equations of the incineration kinetics model. Therefore, the instantaneous weight of the samples detected in the TGA curves (Figure 1A–E) could be rearranged as instantaneous conversion ratios at certain operating temperature. The results of the conversion ratios versus operating temperature of stages one through four are shown in Figure 2B–E, respectively. In addition, the relationship between the instantaneous conversion ratio and the operating temperature (\(da / dT\)) was the slope or the first-order derivative of each curve, as shown in Figure 2B–E. For instance, when the conversion rate was 55% and the heating rate was five K/min (in Stage 1), \(da_{55\%} / dT\) equaled the slope (K), which is shown in the enlarged area of Figure 2B.

## Page 8

3.1.3. Peak-Thermal Kinetic Analysis of Endothermic/Exothermic Reactions

Based on Equations (1), (3), and (4), the basic differential form for the study of thermal kinetic analysis could also be represented as Equation (9).

\[
d\alpha/dt = Ae^{-E_a/RT} \times (1 - \alpha)^n
\]  

taking the quadratic differential on both sides of Equation (9), the following equations were obtained:

\[
\begin{align*}
\frac{d}{dt} \left[ \frac{d\alpha}{dt} \right] &= A(1 - \alpha)^n \frac{d\alpha^{-E_a/RT}}{dt} + Ae^{-E_a/RT} \frac{d(1 - \alpha)^n}{dt} \\
&= \frac{d\alpha}{dt} \times \frac{E_a}{RT^2} \times \frac{dT}{dt} - Ae^{-E_a/RT} \times n(1 - \alpha)^{n-1} \frac{d\alpha}{dt} \\
&= \frac{d\alpha}{dt} \left[ \beta E_a/RT^2 - Ae^{-E_a/RT} \times n(1 - \alpha)^{n-1} \right]
\end{align*}
\]  

when the quadratic differential \(\frac{d}{dt} \left[ \frac{d\alpha}{dt} \right]\) equals zero, which means the maximum or minimum value could be obtained. In DSC curves, the exothermal peak was the maximum value, and the endothermic peak was in response to the minimum value. At the limit value, Equation (10) equals zero, and the peak thermal kinetic equation was expressed as Equation (11):

\[
\beta E_p/RT_p^2 = Ae^{-E_p/RT_p} \times n(1 - \alpha_p)^{n-1}
\]  

where \(E_p\) and \(T_p\) are the exothermal/endothermic peak activation energy and exothermal/endothermic peak operating temperature; and \(\alpha_p\) is the exothermal/endothermic peak conversion ratio of the reactant;

Kissinger [36] considered that the formula \(n(1 - \alpha_p)^{n-1}\) equaled one, taking the natural logarithm of Equation (11) and rewriting it as Equation (12):

\[
\ln \frac{\beta}{T_p^2} \cong \ln \frac{AR}{E_p} - \frac{E_p}{RT_p}; \ln \frac{\beta_n}{T_{n-p}^2} \sim \frac{1}{T_{n-p}}
\]  

where \(T_{n-p}\) was the peak temperature obtained in the DSC curve, and changed with \(\beta_n\).

A straight line with slope \(-E_p/R\) could be obtained by plotting \(\ln \frac{\beta_n}{T_{n-p}^2}\) versus \(\frac{1}{T_{n-p}}\) at every endothermic or exothermic peak parameter. This method was called as “Kissinger approach” in this study. The results of the linear fittings for the endothermic peak and the two exothermic peaks were shown in Figure 1F and Table 2. The peak activation value (\(E_p\)) and the coefficient of determination (R²) of stages two, three, and four were 64.43 ± 5.34 KJ/mol (0.9798), 90.71 ± 13.35 KJ/mol (0.9389), and 102.11 ± 28.93 KJ/mol (0.8616), respectively.

3.2. The Reasoning Process of the Modeling Method Applied for Oily Sludge Incineration

3.2.1. The Reasoning Process of Differential Methods

By rearranging and taking the natural logarithm in Equation (6), the activation value obtained in the differential method was shown in Equation (13). Friedman [37] considered that the activation value could be solved in spite of both the nth-order reaction rate equation and the pre-exponential factor. At each heating rate, a straight line with slope \(-E_a/R\) could be obtained by plotting \(\ln \beta_n(d\alpha/dT)\) versus \(\frac{1}{T}\):

\[
\beta \times d\alpha/dT = Aexp(-E_a/RT)f(\alpha) \Rightarrow \ln \beta(d\alpha/dT) = \ln A + \ln f(\alpha) - E_a/RT
\]  

If the activation value had been solved and the nth-order reaction rate equation was fitted to Equation (3), simultaneously, the intercept \((\ln A + \ln f(\alpha))\) of the straight lines could be applied to solve the reaction order (\(n\)) and pre-exponential factor (\(A\)) from the equation in two unknowns established

## Page 9

under different heating rates. Based on Friedman methods (Equation 13), another pathway to gain the reaction order \((n)\) and the pre-exponential factor (A) was shown in Equation (14):

\[
\beta \times d\alpha / dT = A \exp(-E_a / RT) f(\alpha) \Rightarrow \ln \frac{\beta(d\alpha / dT)}{\exp(-E_a / RT)} = \ln A + n \ln(1 - \alpha)
\]  

Repeating the method of plotting the straight line by \(\ln \frac{\beta(d\alpha / dT)}{\exp(-E_a / RT)}\) versus \(\ln(1 - \alpha)\), the slope of the line was the reaction order, and the intercept was \(\ln A\). In addition, for this study, if all of the activation values obtained by the Friedman methods were shown with a high coefficient of determinations at a variety of heating rates, Equation (14) was fit for the solution of the reaction order and the pre-exponential factor. Otherwise, two intercepts \((\ln A + \ln f(\alpha))\) in Equation (13) obtained with a higher coefficient of determination at a certain conversation ratio would be applied, and two linear equations in two unknowns were simultaneously established for the solution of the reaction order and the pre-exponential factor.

### 3.2.2. The Reasoning Process of Integral Methods

Flynn [38] confirmed that the \(G(\alpha)\) in the integral method (Equation 8) could be rearranged by the temperature integral \((P(\mu))\). The solution of \(P(\mu)\) was shown in Figure S1 (Supplementary Materials).

\[
\begin{align*}
G(\alpha) &= \frac{A}{\beta} \int_T^T e^{-E_a / RT} dT \cong \frac{A E_a}{\beta R} \int_\infty^T e^{-\mu} \mu^{-2} d\mu \\
&= \frac{A E_a}{\beta R} P(\mu); \mu = \frac{E_a}{RT} \\
P(\mu) &= \int_\infty^\mu e^{-\mu} \mu^{-2} d\mu \Rightarrow \frac{e^{-\mu}}{\mu^2} \left(1 - \frac{2!}{\mu} + \frac{3!}{\mu^2} - \frac{4!}{\mu^3} \cdots \right) \\
&= \frac{e^{-\mu}}{\mu^2} \times \sum_{N=1}^\infty (-1)^{N-1} \frac{N!}{\mu^{N-1}}; N \ge 1
\end{align*}
\]  

where \(G(\alpha)\) is the integral equation of \(f(\alpha)\), \(P(\mu)\) is the temperature integral; and N is positive integer, which is greater or equal to one.

In the integral method, \(d\alpha / dt\) disappeared, and the noise effect was avoided. However, the activation energy at certain heating rate equations (Equation (15)) was extremely intractable to acquire, which was attributed to \(P(\mu)\). Thus, some methods were provided to simplify the solution of Equation (15). Akahira-Sunose [39] deduced that if the \(N\) in Equation (15) was equal to one, the \(G(\alpha)\) could be simplified and expressed as:

\[
\begin{align*}
P(\mu) &\approx \frac{e^{-\mu}}{\mu^2}; N = 1 \\
G(\alpha) &\approx \frac{A E_a}{\beta R} \times \frac{e^{-\mu}}{\mu^2} = \frac{T^2}{\beta} \frac{AR}{E} e^{-E_a / RT} \\
\ln \frac{\beta}{T^2} &= \ln \frac{AR}{G(\alpha) E} - E_a / RT
\end{align*}
\]  

Equation (16) was similar to Kissinger approach (Equation (12)), and the activation energy could be solved by plotting \(\ln \frac{\beta}{T^2}\) VS. \(\frac{1}{T}\). This type of integral method was utilized in the following sections and was labeled as the Kissinger-Akahira-Sunose method (abbreviated as the KAS (Kissinger-Akahira-Sunose) method) in the following studies. Similarly, if the \(N\) in Equation (15) was equal to two, combined with the Doyle approach [33], another type of integral method (Equation (17)) was acquired and labeled as the Flynn-Wall-Ozawa method (abbreviated as the FWO (Flynn-Wall-Ozawa) method) [40]. The slope \((-1.0516 E_a / R)\) of the straight line that was plotted by \(\ln \beta\) VS. \(\frac{1}{T}\) was more convenient to solve the acquired energy:

\[
\begin{align*}
P(\mu) &\approx \frac{e^{-\mu}}{\mu^2} \left(1 - \frac{2!}{\mu}\right) \approx 0.00484e^{-1.0516\mu}; N = 2 \\
\beta &\approx \frac{A E_a}{RG(\alpha)} \times 0.00484e^{-1.0516\mu} \Rightarrow \ln \beta \approx \ln \frac{A E_a}{RG(\alpha)} - 5.311 - 1.0516E / RT
\end{align*}
\]

## Page 10

3.3. The Incineration Kinetic Analysis and Model of Stage One

No endothermic or exothermic phenomenon was obtained in Stage 1. Therefore, the TGA curves were utilized for the incineration kinetic analysis. Both \(d\alpha / dT\) and \(T\) under various conversion rates \(\alpha_n\) (\(n = 10\%\), 30\%, 50\%, 70\%, and 90\%) and heating rates \(\beta_n\) (\(n = \text{five K/min}\), 10 K/min, 15 K/min, 20 K/min, and 25 K/min) were shown in Table 4. Based on equations (13), (16), and (17), the results of linear fitting under the KAS method (Figure 3A), the Friedman method (Figure 3B), and the FWO method (Figure 3C) are shown in Figure 3. The activation energies under various conversion rates are shown in Table 5.

Table 4. Parameters for incineration kinetic modeling in Stage 1.

| \(\alpha_n\) | \(\beta_a = 5 \text{K/min}\) | \(\beta_b = 10 \text{K/min}\) | \(\beta_c = 15 \text{K/min}\) | \(\beta_d = 20 \text{K/min}\) | \(\beta_e = 25 \text{K/min}\) |
|----------|------------------------|------------------------|------------------------|------------------------|------------------------|
|          | \(d\alpha/dT\) \(( \times 10^{-3} )\) | \(T\) \(( \text{K} )\) | \(d\alpha/dT\) \(( \times 10^{-3} )\) | \(T\) \(( \text{K} )\) | \(d\alpha/dT\) \(( \times 10^{-3} )\) | \(T\) \(( \text{K} )\) | \(d\alpha/dT\) \(( \times 10^{-3} )\) | \(T\) \(( \text{K} )\) |
| \(\alpha_{10\%}\) | 3.26 | 349.781 | 3.33 | 350.605 | 2.16 | 358.763 | 2.65 | 365.125 | 2.29 | 369.640 |
| \(\alpha_{30\%}\) | 4.51 | 394.986 | 4.35 | 409.822 | 5.24 | 406.490 | 3.64 | 416.323 | 4.22 | 421.908 |
| \(\alpha_{50\%}\) | 5.59 | 435.879 | 5.19 | 448.973 | 3.63 | 458.567 | 4.09 | 470.557 | 3.66 | 477.807 |
| \(\alpha_{70\%}\) | 6.90 | 467.820 | 6.75 | 481.817 | 5.78 | 501.161 | 5.77 | 511.133 | 5.51 | 521.753 |
| \(\alpha_{90\%}\) | 7.97 | 495.421 | 7.99 | 509.078 | 7.42 | 531.442 | 7.73 | 541.839 | 7.19 | 553.763 |

Table 5. The activation energies of Stage 1 obtained under the KAS, FWO, and Friedman methods.

| \(\alpha_n\) | \(E_{0-\alpha_n}(\text{KJ/mol})\) | \(R^2\) | \(E_{0-\alpha_n}(\text{KJ/mol})\) | \(R^2\) | \(E_{0-\alpha_n}(\text{KJ/mol})\) | \(R^2\) |
|----------|------------------------|--------|------------------------|--------|------------------------|--------|
| \(\alpha_{10\%}\) | 59.26 ± 15.62 | 0.8453 | 65.84 ± 14.79 | 0.8676 | 53.56 ± 17.26 | 0.7572 |
| \(\alpha_{30\%}\) | 56.83 ± 17.05 | 0.8622 | 63.51 ± 16.13 | 0.8818 | 45.41 ± 23.09 | 0.7633 |
| \(\alpha_{50\%}\) | 54.53 ± 5.44 | 0.9738 | 61.93 ± 5.11 | 0.9798 | 47.32 ± 5.83 | 0.9571 |
| \(\alpha_{70\%}\) | 54.04 ± 5.15 | 0.9691 | 60.45 ± 4.83 | 0.9774 | 49.06 ± 9.38 | 0.9558 |
| \(\alpha_{90\%}\) | 53.78 ± 6.24 | 0.9565 | 60.24 ± 5.87 | 0.9685 | 55.80 ± 7.08 | 0.9555 |

In Figure 3 and Table 4, when the conversion ratios are over 50% (Table 4), the corresponding coefficient of determinations under three methods were dramatically higher than 0.9555. Only 5% weight loss was detected in Stage 1 before \(\alpha_{50\%}\), which was attributed to the dehydration process of oily sludge. When the conversion ratios exceed 50%, the volatilization (not combustion) process of volatiles was performed and confirmed in the thermal kinetic analysis of Stage 2 (Section 3.3). Compared with the coefficient of determinations obtained in the three methods, the Friedman method (Figure 3B) was more fitting for the kinetic modeling of volatilization. Furthermore, the activation energy changed with the conversion ratios in Stage 1, which means that neither the dehydration process nor the volatilization of volatiles was an elementary reaction [39,40]. For the volatilization process, the average activation energy \(\bar{E}_{0\alpha-(50\%-100\%)}\) that was acquired under the Friedman method was 60.87 ± 5.27 KJ/mol. Then, the reaction orders and pre-exponential factors under various heating rates could be solved via Equation (14), as shown in Figure S2 and Table 6. In addition, the average reaction order (or the average pre-exponential factor) was not the arithmetic mean value obtained at a variety of heating rates, but rather the slope (or intercept) of the straight line plotting by the \(\frac{\ln \beta_n(d\alpha/dT)}{\exp(-E_a/RT)}\) versus \(\ln(1 - \alpha)\).

## Page 11

Figure 3. The linear fitting results for Stage 1 under the KAS, Friedman, and FWO methods ((A)—KAS method, (B)—Friedman method, and (C)—FWO method).

## Page 12

Table 6. The reaction order and pre-exponential factor of Stage 1 at a variety of heating rates.

| Parameters | Reaction Order (n) | Pre-Exponential Factor (ln A) | Coefficient of Determination (R²) |
|-------------|-------------------|-------------------------------|-------------------------------|
| β = 5 K/min | 0.97 ± 0.28       | 13.72 ± 0.44                   | 0.9236                         |
| β = 10 K/min | 0.87 ± 0.25       | 13.79 ± 0.40                   | 0.9202                         |
| β = 15 K/min | 0.85 ± 0.29       | 13.46 ± 0.45                   | 0.9012                         |
| β = 20 K/min | 0.81 ± 0.30       | 13.42 ± 0.47                   | 0.8766                         |
| β = 25 K/min | 0.82 ± 0.30       | 13.32 ± 0.45                   | 0.8868                         |
| Average     | 0.82 ± 0.30       | 13.32 ± 0.45                   | 0.9023                         |

The average reaction order was \( n = 0.82 \pm 0.30 \), and the average pre-exponential factor was \( \ln A = 13.32 \pm 0.45 \). The volatilization kinetic model expressed in differential form and integral form were shown in Equation (18), respectively. Due to the simplification of the temperature integral (\( P(\mu) \)), the differential form was better to state the volatilization kinetic model in Stage 1.

\[
d\alpha/dt = \exp(13.32 - 60870/RT)(1 - \alpha)^{0.82}; \quad \alpha \in [0.5, 1], T \in (435K, 511K)
\]  

(18)

3.4. The Incineration Kinetic Analysis and Model of Stages Two, Three, and Four

Based on Figure 2C–E, the \( d\alpha/dt \) and \( T \) values for stages two, three, and four under various conversion rates \( \alpha_n \) (\( n = 10\%, 30\%, 50\%, 70\%, \) and \( 90\% \)) and heating rates \( \beta_n \) (\( n = \) five K/min, 10 K/min, 15 K/min, 20 K/min, and 25 K/min) are shown in Table 7.

Table 7. Parameters for incineration kinetic modeling in stages two, three, and four.

| \( \alpha_n \) | Stage | \( \beta_n = 5 \) K/min | \( \beta_n = 10 \) K/min | \( \beta_n = 15 \) K/min | \( \beta_n = 20 \) K/min | \( \beta_n = 25 \) K/min |
|----------|--------|-------------------|-------------------|-------------------|-------------------|-------------------|
|          |        | \( d\alpha/dt \) (×10\(^{-3}\)) | \( T \) (K) | \( d\alpha/dt \) (×10\(^{-3}\)) | \( T \) (K) | \( d\alpha/dt \) (×10\(^{-3}\)) | \( T \) (K) | \( d\alpha/dt \) (×10\(^{-3}\)) | \( T \) (K) | \( d\alpha/dt \) (×10\(^{-3}\)) | \( T \) (K) |
| \( \alpha_{10\%} \) | Stage 2 | 10.57 | 516.785 | 10.08 | 531.892 | 10.49 | 554.185 | 8.89 | 565.030 | 9.81 | 572.626 |
|          | Stage 3 | 3.51 | 622.887 | 2.89 | 639.315 | 4.39 | 667.270 | 4.36 | 684.588 | 4.43 | 694.448 |
|          | Stage 4 | 50.82 | 902.590 | 21.16 | 904.648 | 8.05 | 914.979 | 5.77 | 923.805 | 4.72 | 927.736 |
|          | Stage 2 | 13.60 | 533.479 | 13.03 | 549.453 | 14.35 | 570.510 | 12.99 | 582.810 | 12.09 | 590.517 |
|          | Stage 3 | 9.25 | 657.685 | 7.96 | 682.952 | 9.50 | 697.241 | 8.41 | 715.626 | 7.60 | 727.265 |
|          | Stage 4 | 56.23 | 907.129 | 21.91 | 911.520 | 12.60 | 934.999 | 10.61 | 948.819 | 7.82 | 959.173 |
| \( \alpha_{50\%} \) | Stage 2 | 15.53 | 546.946 | 15.83 | 563.042 | 15.21 | 583.725 | 13.97 | 597.489 | 13.73 | 606.171 |
|          | Stage 3 | 13.73 | 674.935 | 13.56 | 701.422 | 10.61 | 716.113 | 10.48 | 737.392 | 9.32 | 750.831 |
|          | Stage 4 | 45.91 | 911.038 | 30.19 | 917.644 | 14.53 | 949.547 | 11.59 | 965.994 | 7.69 | 983.627 |
| \( \alpha_{70\%} \) | Stage 2 | 14.17 | 560.069 | 15.98 | 575.404 | 11.44 | 598.262 | 11.76 | 612.476 | 10.76 | 622.225 |
|          | Stage 3 | 16.51 | 687.783 | 19.34 | 714.310 | 15.14 | 731.354 | 11.44 | 755.153 | 14.27 | 769.902 |
|          | Stage 4 | 41.20 | 914.145 | 31.44 | 923.775 | 12.63 | 963.750 | 9.04 | 983.212 | 5.73 | 1015.759 |
| \( \alpha_{90\%} \) | Stage 2 | 8.51 | 577.680 | 10.3 | 590.512 | 6.53 | 621.731 | 6.09 | 635.915 | 5.94 | 646.828 |
|          | Stage 3 | 15.38 | 700.390 | 27.47 | 722.863 | 19.72 | 743.134 | 11.03 | 772.596 | 22.36 | 778.701 |
|          | Stage 4 | 25.62 | 919.106 | 32.64 | 929.565 | 6.11 | 982.866 | 0.97 | 1076.961 | 2.45 | 1058.503 |

The linear fitting results of stage two, three, and four under the KAS method (following Equation (13)), Friedman method (following Equation (16)), and FWO method (following Equation (17)) were shown in Figures 4–6, respectively. The activation energies of each stage obtained under the three methods were shown in Table 8.

Both Stage 2 and Stage 3 were exothermic stages, and the \( E_{0-\alpha n} \) (Table 8) values that were separately obtained by the KAS method, Friedman method, and FWO method at \( \alpha_n \) (\( n = 10\%, 30\%, 50\%, 70\%, \) and \( 90\% \)) were quite different. Meanwhile, \( E_{0-\alpha n} \) apparently changed with \( \alpha_n \) in each method. In Table 8, the average \( \bar{E}_0 \) of Stage 2 (Stage 3) obtained under the KAS method, Friedman method, and FWO method were 78.11 KJ/mol (98.82 KJ/mol), 58.07 KJ/mol (77.68 KJ/mol), and 65.63 KJ/mol (81.10 KJ/mol), respectively. In stages two and three (Table 8), the \( R^2 \) at a variety of heating rates in the KAS method were all higher than that in the Friedman method and FWO method. Therefore, \( \bar{E}_0 = 78.11 \) KJ/mol and 98.82 KJ/mol were appropriate for the incineration kinetic modeling of Stage 2 and Stage 3, respectively.

In Stage 2, \( R^2 \) was apparently changed with the heating rates, and relatively high \( R^2 \) values by Friedman method (Table 8 and Figure 4B) were obtained at \( \alpha_{

## Page 13

were \(19.33 \pm 1.24\) and \(18.45 \pm 1.39\), respectively. Thus, two linear equations in two unknowns were simultaneously established and expressed in Equation (19):

\[
\begin{align*}
& \ln A + n\ln(1 - \alpha_{10\%)} = 19.33 \pm 1.24 \\
& \ln A + n\ln(1 - \alpha_{30\%)} = 18.45 \pm 1.39
\end{align*}
\]

(19)

The reaction order and the pre-exponential factor for Stage 2 were \(\ln A = 19.69\) and \(n = 3.50\), respectively. The reaction rate equation of Stage 2 was \(f(\alpha) = (1 - \alpha)^{3.5}\). The kinetic model for the combustion of volatile components was expressed as:

\[
d\alpha/dt = \exp(19.69 - 78110/RT)(1 - \alpha)^{3.5}; \alpha \in [0, 1], T \in (511K, 658K)
\]

(20)

Similarly for Stage 3, relatively high \(R^2\) values (Table 8 and Figure 5B) were obtained at \(\alpha_{10\%}\) and \(\alpha_{50\%}\) by the Friedman method. The \(\ln(\beta_n \times d\alpha/dT)\) intercepts and \(R^2\) values of the \(\alpha_{10\%}\) and \(\alpha_{50\%}\) linear fitting curves (Figure 5B) were \(20.74 \pm 0.74\), \(0.9942\) and \(19.24 \pm 1.32\), \(0.9602\), respectively. The reaction order and the pre-exponential factor were solved from the followed equations:

\[
\begin{align*}
& \ln A + n\ln(1 - \alpha_{10\%)} = 20.74 \pm 0.74 \\
& \ln A + n\ln(1 - \alpha_{50\%)} = 19.24 \pm 1.32
\end{align*}
\]

(21)

The reaction order, the pre-exponential factor, and the reaction rate equation for Stage 3 were \(\ln A = 21.00\), \(n = 2.50\), and \(f(\alpha) = (1 - \alpha)^{2.5}\), respectively. The kinetic model was expressed as:

\[
d\alpha/dt = \exp(21.00 - 98820/RT)(1 - \alpha)^{2.5}; \alpha \in [0, 1], T \in (658K, 793K)
\]

(22)

Table 8. The activation energies of stages two, three, and four obtained from the KAS, FWO, and Friedman methods.

| Stage | \(a_n\) (\(\beta_n - \beta_c\)) | KAS Method | Friedman Method | FWO Method |
|-------|-----------------------|-------------|------------------|--------------|
|       |                       | \(\ln(\beta_n/T^2) - 1/T\) | \(\ln(\beta_c \times d\alpha/dT) - 1/T\) | \(\ln(\beta_n) - 1/T\) |
|       |                       | \(E_{0 - an}\) (KJ/mol) | \(R^2\) | \(E_{0 - an}\) (KJ/mol) | \(R^2\) | \(E_{0 - an}\) (KJ/mol) | \(R^2\) |
| Stage 2 | \(\alpha_{10\%}\) | \(75.40 \pm 5.81\) | \(0.9825\) | \(61.80 \pm 6.34\) | \(0.9693\) | \(62.84 \pm 5.53\) | \(0.9772\) |
|       | \(\alpha_{30\%}\) | \(79.10 \pm 5.56\) | \(0.9854\) | \(66.58 \pm 5.84\) | \(0.9774\) | \(69.77 \pm 5.31\) | \(0.9810\) |
|       | \(\alpha_{50\%}\) | \(80.59 \pm 5.88\) | \(0.9843\) | \(64.64 \pm 7.59\) | \(0.9602\) | \(67.25 \pm 5.62\) | \(0.9795\) |
|       | \(\alpha_{70\%}\) | \(80.29 \pm 6.81\) | \(0.9789\) | \(54.68 \pm 11.97\) | \(0.8743\) | \(66.74 \pm 6.50\) | \(0.9723\) |
|       | \(\alpha_{90\%}\) | \(75.16 \pm 8.69\) | \(0.9614\) | \(42.63 \pm 15.31\) | \(0.7210\) | \(61.57 \pm 8.26\) | \(0.9487\) |
|       | \(\alpha_{10\%}\) | \(94.42 \pm 8.09\) | \(0.9738\) | \(92.41 \pm 4.07\) | \(0.9942\) | \(70.83 \pm 7.71\) | \(0.9654\) |
|       | \(\alpha_{30\%}\) | \(103.31 \pm 5.03\) | \(0.9930\) | \(84.01 \pm 10.33\) | \(0.9565\) | \(87.32 \pm 4.85\) | \(0.9908\) |
|       | \(\alpha_{50\%}\) | \(100.83 \pm 6.18\) | \(0.9888\) | \(66.66 \pm 7.83\) | \(0.9602\) | \(84.63 \pm 5.94\) | \(0.9853\) |
|       | \(\alpha_{70\%}\) | \(97.26 \pm 6.77\) | \(0.9857\) | \(67.74 \pm 15.01\) | \(0.8703\) | \(80.98 \pm 6.52\) | \(0.9808\) |
|       | \(\alpha_{90\%}\) | \(98.28 \pm 9.40\) | \(0.9732\) | \(77.59 \pm 35.79\) | \(0.6103\) | \(81.76 \pm 8.99\) | \(0.9647\) |
|       | \(\alpha_{10\%}\) | \(15.68 \pm 0.074\) | \(0.9999\) | \(-34.35 \pm 6.88\) | \(0.8925\) | \(89.05 \pm 56.65\) | \(0.4516\) |
|       | \(\alpha_{30\%}\) | \(15.71 \pm 0.073\) | \(0.9999\) | \(179.03 \pm 45.85\) | \(0.8355\) | \(78.65 \pm 66.51\) | \(0.3179\) |
|       | \(\alpha_{50\%}\) | \(15.40 \pm 0.068\) | \(0.9999\) | \(92.93 \pm 60.19\) | \(0.4687\) | \(103.69 \pm 127.91\) | \(0.1797\) |
|       | \(\alpha_{70\%}\) | \(16.54 \pm 0.197\) | \(0.9996\) | \(95.77 \pm 170.19\) | \(0.0955\) | \(50.20 \pm 33.35\) | \(0.4303\) |
|       | \(\alpha_{90\%}\) | \(16.46 \pm 0.195\) | \(0.9996\) | \(-43.57 \pm 31.13\) | \(0.3949\) | \(94.35 \pm 14.70\) | \(0.9321\) |

The endothermic phenomenon that existed in Stage 4 and the \(R^2\) of the linear fitting curves in the KAS method were dramatically higher than those in the Friedman method and FWO method. Therefore, \(\bar{E_0} = 15.96\) KJ/mol was the optimum parameter for the incineration kinetic modeling of Stage 4. As it was shown in Figure 6B, significant errors appeared in the linear fitting curves of Stage 4 under the Friedman method, and a relatively low \(R^2\) value was obtained in each heating rate. Thus, the reaction order and the pre-exponential factor could not be obtained in Equation (13) or Equation (14). We inferred that the probe that was utilized to detect the weight of the reactant was significantly affected by the operating temperatures and caused the apparent errors of \(d\alpha/dt\) or \(d\alpha/dT\).

## Page 14

Figure 4. The linear fitting results for Stage 2 under the KAS, Friedman, and FWO methods ((A)—KAS method, (B)—Friedman method, and (C)—FWO method).

## Page 15

Figure 5. The linear fitting results for Stage 3 under the KAS, Friedman, and FWO methods ((A)—KAS method, (B)—Friedman method, and (C)—FWO method).

## Page 16

Figure 6. The linear fitting results for Stage 4 under the KAS, Friedman, and FWO methods ((A)—KAS method, (B)—Friedman method, and (C)—FWO method).

## Page 17

3.5. The Judgement of Sectionalized Modeling in Differential/Integral Method

For the incineration kinetics modeling of upstream oily sludge, the \(E_p\) values of Stage 2 (or Stage 3, Table 1) obtained under the Kissinger approach were lower than the \(\overline{E_0}\) values from the KAS method, which means that the peak operating temperature was more appropriate as the incineration temperature in engineering use. Attributed to the background noise or sensitivity of the probe, the activation energy (\(E_a\)) that was obtained in differential methods (the Friedman method) was imprecise, and the value of \(R^2\) also demonstrated that the integral method was more suitable than the differential method.

In comparison with the previous reports in Table 1, the differential method (Friedman method) was more convenient to obtain the pre-exponential factor (A) and the representation of the nth-order reaction rate equation \(f(\alpha)\) or the reaction order (\(n\)). It seems that the comprehensive differential integral method was more reasonable to solve the basic three elements for the incineration kinetics analysis of upstream oily sludge. However, both the approximate solution of temperature integral \(P(\mu)\) that existed in the integral method and the model that was utilized in engineering use should be evaluated and adjusted.

4. Conclusions

Based on whether the endothermic and/or exothermic reactions occurred (or not) in DSC tests, the TGA curves of upstream oily sludge could be sectionalized as four weight loss stages. No endothermic or exothermic reaction was detected, but a 10% weight loss ratio was obtained in Stage 1. The first and second exothermic reaction occurred in stages two (weight loss = 10%) and three (weight loss = 20%), and the ending temperatures were 614.62–664.91 K and 719.15–822.69 K, respectively. The temperature region of Stage 4 was between 635.968–900.00 °C, and the weight loss was 5%.

Five types of thermal reactions existed in the four incineration stages, i.e., dehydration and volatilization (Stage 1), the combustion of light components (Stage 2), the combustion of heavy components (Stage 3), and the decomposition of inorganic carbonate (Stage 4). The two combustion reactions caused the exothermic phenomenon, while the endothermic phenomenon was attributed to the decomposition reaction.

The integral methods (the FWO method and the KAS method) were efficient to obtain the activation energy, while the differential method (the Friedman method) was more suitable to solve the reaction order and pre-exponential factors. The average activation energies of stages one, two, three, and four were 60.87 KJ/mol, 78.11 KJ/mol, 98.82 KJ/mol, and 15.96 KJ/mol, respectively. The reaction order and pre-exponential factors of stages one, two, and three were 0.82, 3.50, and 2.50, and \(e^{13.32} \text{min}^{-1}\), \(e^{19.69} \text{min}^{-1}\), and \(e^{21.00} \text{min}^{-1}\), respectively. Due to the significant errors and relatively low \(R^2\) values that appeared in the linear fitting curves of Stage 4, the reaction order and the pre-exponential factor could not be obtained under the Friedman method.

The \(E_p\) values of Stage 2 (or Stage 3, as shown in Table 1) obtained under the Kissinger approach were lower than the \(\overline{E_0}\) values from the KAS method, which means that the peak operating temperature was more suitable as the incineration temperature in engineering use.

Supplementary Materials: The following are available online at http://www.mdpi.com/1660-4601/16/3/384/s1, Figure S1: The solution of \(P(\mu)\). Figure S2: The linear fitting results for reaction orders and pre-exponential factors of stage 1.

Author Contributions: Conceptualization, Y.Z. and Y.Q.; Data curation, X.W.; Formal analysis, Y.Z. and Y.Q.; Investigation, X.W.; Methodology, Y.Q.; Resources, X.W.; Visualization, F.X.; Writing—original draft, Y.Q.; Writing—review & editing, F.X.

Funding: This research received no external funding.

Acknowledgments: This study was supported by the Zhejiang Heze environmental Tech Shares Co., LTD. (support number:B220170264). Furthermore, all the authors would like to thank Ding Zhinong, the CEO of Zhejiang Heze environmental Tech Shares Co., LTD, and thankful to Gu Lifeng for the constructive suggestions to this study.

Conflicts of Interest: The authors declare no conflict of interest.

## Page 18

References

1. Hu, G.; Li, J.; Zeng, G. Recent development in the treatment of oily sludge from petroleum industry: A review. J. Hazard. Mater. 2013, 261, 470–490. [CrossRef] [PubMed]
2. Mrayyan, B.; Battikhi, M.N. Biodegradation of total organic carbon (TOC) in Jordanian petroleum sludge. J. Hazard. Mater. 2005, 120, 127–134. [CrossRef] [PubMed]
3. Al-Futaisi, A.; Jamrah, A.; Yaghi, B.; Taha, R. Assessment of alternative management techniques of tank bottom petroleum sludge in Oman. J. Hazard. Mater. 2007, 141, 557–564. [CrossRef]
4. Greg, M.H.; Robert, A.H.; Zdenek, D. Paraffinic sludge reduction in crude oil storage tanks through the use of shearing and resuspension. Acta Montanistica Slovaca 2004, 9, 184–188.
5. Lima, T.M.S.; Fonseca, A.F.; Leão, B.A.; Mounteer, A.H.; Tótola, M.R.; Borges, A.C. Oil recovery from fuel oil storage tank sludge using biosurfactants. J. Bioemediat. Biodegrad. 2011, 2, 125.
6. Tang, J.; Lu, X.; Sun, Q.; Zhu, W. Aging effect of petroleum hydrocarbons in soil under different attenuation conditions. Agric. Ecosyst. Environ. 2012, 149, 109–117. [CrossRef]
7. Cuypers, C.; Pancras, T.; Grotenhuis, T.; Rulkens, W. The estimation of PAH bioavailability in contaminated sediments using hydroxypropyl-beta-cyclodextrin and Triton X-100 extraction techniques. Chemosphere 2002, 46, 1235–1245. [CrossRef]
8. Wang, J.; Yin, J.; Ge, L.; Shao, J.; Zheng, J. Characterization of Oil Sludges from Two Oil Fields in China. Energy Fuels 2010, 24, 973–978. [CrossRef]
9. Long, X.; Zhang, G.; Shen, C.; Sun, G.; Wang, R.; Yin, L.; Meng, Q. Application of rhamnolipid as a novel biodemulsifier for destabilizing waste crude oil. Bioresour. Technol. 2013, 131, 1–5. [CrossRef]
10. Gong, B.; Deng, Y.; Yang, Y.; Tan, S.N.; Liu, Q.; Yang, W. Solidification and Biotoxicity Assessment of Thermally Treated Municipal Solid Waste Incineration (MSWI) Fly Ash. Int. J. Environ. Res. Public Health 2017, 14, 626. [CrossRef]
11. Liu, J.; Jiang, X.; Zhou, L.; Han, X.; Cui, Z. Pyrolysis treatment of oil sludge and model-free kinetics analysis. J. Hazard. Mater. 2009, 161, 1208–1215. [CrossRef] [PubMed]
12. Shie, J.; Chang, C.; Lin, J.; Wu, C.; Lee, D. Resources recovery of oil sludge by pyrolysis: Kinetics study. J. Chem. Technol. Biotechnol. 2000, 75, 443–450. [CrossRef]
13. Schmidt, H.; Kaminsky, W. Pyrolysis of oil sludge in a fluidised bed reactor. Chemosphere 2001, 45, 285–290. [CrossRef]
14. Zhang, Z.Y.; Li, L.H.; Zhang, J.S.; Ma, C.; Wu, X. Solidification of oily sludge. Pertol. Sci. Technol. 2018, 36, 273–279. [CrossRef]
15. Stasiuk, E.N.; Schramm, L.L. The influence of solvent and demulsifier additions on nascent froth formation during flotation recovery of Bitumen from Athabasca oil sands. Fuel Process. Technol. 2001, 73, 95–110. [CrossRef]
16. Zubaidy, E.; Abouelnasr, D. Fuel recovery from waste oily sludge using solvent extraction. Process Saf. Environ. Prot. 2010, 88, 318–326. [CrossRef]
17. Rocha, O.; Dantas, R.; Duarte, M.; Duarte, M.; Silva, V. Oil sludge treatment by photocatalysis applying black and white light. Chem. Eng. J. 2010, 157, 80–85. [CrossRef]
18. Nii, S.; Kikumoto, S.; Tokuyama, H. Quantitative approach to ultrasonic emulsion separation. Ultrason. Sonochem. 2009, 16, 145–149. [CrossRef] [PubMed]
19. Christofi, N.; Ivshina, I.B. A review: Microbial surfactants and their use in field studies of soil remediation. J. Appl. Microbiol. 2002, 93, 915–929. [CrossRef]
20. Lima, T.; Procópio, L.; Brandão, F.; Leão, B.; Tótola, M.; Borges, A. Evaluation of bacterial surfactant toxicity towards petroleum degrading microorganisms. Bioresour. Technol. 2011, 102, 2957–2964. [CrossRef]
21. Mater, L.; Sperb, R.M.; Madureira, L.; Rosin, A.; Correa, A.; Radetski, C.M. Proposal of a sequential treatment methodology for the safe reuse of oil sludge-contaminated soil. J. Hazard. Mater. B 2006, 136, 967–971. [CrossRef] [PubMed]
22. Liu, J.; Jiang, X.; Zhou, L.; Wang, H.; Han, X. Co-firing of oil sludge with coal–water slurry in an industrial internal circulating fluidized bed boiler. J. Hazard. Mater. 2009, 167, 817–823. [CrossRef] [PubMed]
23. Sankaran, S.; Pandey, S.; Sumathy, K. Experimental investigation on waste heat recovery by refinery oil sludge incineration using fluidised-bed technique. J. Environ. Sci. Health 1998, 33, 829–845. [CrossRef]

## Page 19

24. Scala, F.; Chirone, R. Fluidized bed combustion of alternative solid fuels. Exp. Therm. Fluid Sci. 2004, 28, 691–699. [CrossRef]
25. Zhou, L.; Jiang, X.; Liu, J. Characteristics of oily sludge combustion in circulating fluidized beds. J. Hazard. Mater. 2009, 170, 175–179. [CrossRef] [PubMed]
26. Wang, R.; Liu, J.; Gao, F.; Zhou, J.; Cen, K. The slurrying properties of slurry fuels made of petroleum coke and petrochemical sludge. Fuel Process. Technol. 2012, 104, 57–66. [CrossRef]
27. Yue, Q.; Zhao, Y.; Li, Q.; Li, W.; Gao, B.; Han, S.; Qi, Y.; Yu, H. Research on the characteristics of red mud granular adsorbents (RMGA) for phosphate removal. J. Hazard. Mater. 2010, 176, 741–748. [CrossRef] [PubMed]
28. Qi, Y.; Dai, B.; He, S.; Wu, S.; Huang, J.; Xi, F. Effect of chemical constituents of oxytetracycline mycelia residue and dredged sediments on characteristics of ultra-lightweight ceramsite. J. Taiwan Inst. Chem. Eng. 2016, 65, 225–232. [CrossRef]
29. Qi, Y.; Yue, Q.; Han, S.; Yue, M.; Gao, B. Preparation and mechanism of ultra-lightweight ceramics produced from sewage sludge. J. Hazard. Mater. 2010, 176, 76–84. [CrossRef] [PubMed]
30. Garcia, A.N.; Font, R.; Esperanza, M.M. Thermogravimetric Kinetic Model of the Combustion of a Varnish Waste Based on Polyurethane. Energy Fuels 2001, 15, 848–855. [CrossRef]
31. Hui, W.; Qing, W.; Jia, H.; Zhan, M.; Jin, S. Study on the Pyrolytic Behaviors and Kinetics of Rigid Polyurethane Foams. Procedia Eng. 2013, 52, 377–385.
32. Lefebvre, J.; Duquesne, S.; Mamleev, V.; le Bras, M.; Delobel, R. Study of the kinetics of pyrolysis of a rigid polyurethane foam: Use of the invariant kinetics parameters method. Polym. Adv. Technol. 2003, 14, 796–801. [CrossRef]
33. Jiang, L.; Zhang, D.; Li, M.; He, J.; Gao, Z.; Zhou, Y.; Sun, J. Pyrolytic behavior of waste extruded polystyrene and rigid polyurethane by multi kinetics methods and Py-GC/MS. Fuel 2018, 222, 11–20. [CrossRef]
34. Friedman, H.L. Kinetics of thermal degradation of char-forming plastics from thermogravimetry. Application to a phenolic plastic. J. Polym. Sci. 1965, 6, 183–195. [CrossRef]
35. Coat, A.W.; Redfern, J.P. Kinetic Parameters from Thermogravimetric Data. Nature 1964, 201, 68–69. [CrossRef]
36. Orava, J.; Greer, A.L. Kissinger method applied to the crystallization of glass-forming liquids: Regimes revealed by ultra-fast-heating calorimetry. Thermochim. Acta 2015, 603, 63–68. [CrossRef]
37. Font, R.; Garrido, M.A. Friedman and n-reaction order methods applied to pine needles and polyurethane thermal decompositions. Thermochim. Acta 2018, 660, 124–133. [CrossRef]
38. Flynn, J.H. The ‘Temperature Integral’—Its use and abuse. Thermochim. Acta 1997, 300, 83–92. [CrossRef]
39. Lima, A.C.R.; China, B.L.F.; Jawada, Z.A. Kinetic analysis of rice husk pyrolysis using Kissinger-Akahira-Sunose (KAS) method. Procedia Eng. 2016, 148, 1247–1251. [CrossRef]
40. Opfermann, J.; Kaisersberger, E. An advantageous variant of the Ozawa-Flynn-Wall analysis. Thermochim. Acta 1992, 203, 167–175. [CrossRef]

© 2019 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (http://creativecommons.org/licenses/by/4.0/).

