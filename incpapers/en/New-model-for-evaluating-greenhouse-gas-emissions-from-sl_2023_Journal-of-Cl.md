## Page 1

New model for evaluating greenhouse gas emissions from sludge treatment based on fossil and biogenic carbon migration

Yu Pan\textsuperscript{a}, Pei Li\textsuperscript{b}, Kun Song\textsuperscript{a}, Gefei Liu\textsuperscript{a}, Lianming Li\textsuperscript{c}, Pingheng Zhang\textsuperscript{c}, Jun Gong\textsuperscript{c}, Qunxing Huang\textsuperscript{a, *}

\textsuperscript{a} State Key Laboratory of Clean Energy Utilization, Zhejiang University, Hangzhou, 310027, China
\textsuperscript{b} Institute of Thermal Science and Power Systems, Zhejiang University, Hangzhou, 310027, China
\textsuperscript{c} Jinxing New Jies Thermal Power Co., Ltd., Jinxing, 314016, China

ABSTRACT

Handling Editor: Cecilia Maria Villas Boas de Almeida

Keywords:
Greenhouse gas emission
Modeling
Fossil carbon dioxide
Carbon migration
Sludge treatment and disposal

The treatment and disposal of massive amounts of sewage sludge are potential emission sources of greenhouse gases (GHGs) which strongly depend on the migration of fossil and biogenic carbon into GHGs. Owing to the lack of fossil carbon data and suitable estimation models, CO\textsubscript{2} emissions generated from sludge combustion and biodegradation are considered carbon-neutral according to the Intergovernmental Panel on Climate Change (IPCC), increasing the inaccuracy of GHG emissions accounting. Therefore, this study aimed to build a new comprehensive assessment model to accurately evaluate GHG emissions from four typical sludge treatment and disposal approaches. Notably, fossil and biogenic carbon migration were considered, rather than the emission factor method when measuring direct GHG emissions. The results of \(^{14}C\) analysis, which quantified the contributions of fossil and biogenic carbon to the sludge samples, showed significant differences in the average fossil carbon fractions among the four types of sludge: 84.11% for chemical sludge, 25.99% for tannery sludge, 79.19% for textile dyeing sludge, and 45.97% for municipal sludge. According to our model, the route of safely landfilling deep-dewatered sludge possessed the highest GHG emission factors of 1.18–3.75 tCO\textsubscript{2eq}/t dry sludge. The optimal sludge treatment option was anaerobic digestion followed by land application. This treatment maintained a low and stable level of GHG emissions (0.48–0.54 tCO\textsubscript{2eq}/t dry sludge) and exhibited low sensitivity to changes in fossil carbon fraction and carbon content according to the sensitivity analysis results. For sludge with a high calorific value and a low fossil carbon fraction, the route of dry incineration + utilization of ash and slag as building materials was carbon-negative and more suitable than anaerobic digestion to achieve carbon neutrality. This study complements the fossil carbon data gaps of sludge in the IPCC Guidelines and provides a more accurate GHG emissions accounting model, which will support the sludge treatment industry in developing effective strategies to reduce GHG emissions.

1. Introduction

The continuous emission of greenhouse gases (GHGs) contributes to the warming of our planet, and addressing these emissions is critical to mitigate climate change. According to the Intergovernmental Panel on Climate Change (IPCC), global GHG emissions sources are usually attributed to four sectors: Energy, IPPU (industrial processes and product use), AFOLU (agriculture, forestry and other land use), and Waste (Akram et al., 2018; IPCC, 2019; Turan, 2019). Sludge treatment projects are regarded as important anthropogenic GHG emission sources that potentially generate carbon dioxide (CO\textsubscript{2}), methane (CH\textsubscript{4}), and nitrous oxide (N\textsubscript{2}O) during operation, and equivalent carbon dioxide (CO\textsubscript{2eq}) from energy and material consumption. In China, sludge treatment is an energy-intensive and comprehensive technology, with its GHG emissions contributing to 45% of the total GHG emissions from sewage treatment system (Hu et al., 2019) and 2% of the total social GHG emissions (Zhang et al., 2022). Sludge generation in China exceeded 72 million tonnes in 2020 and will reach 90 million tonnes in 2025 (Liu et al., 2023). Common sludge treatment technologies, such as dehydration, composting, anaerobic digestion, and pyrolysis carbonization, have been applied to reduce sludge volume and stabilize the sludge. The remaining sludge is usually disposed of in landfills, applied

\textsuperscript{*} Corresponding author.
E-mail address: hqx@zju.edu.cn (Q. Huang).

https://doi.org/10.1016/j.jclepro.2023.138845
Received 1 July 2023; Received in revised form 20 August 2023; Accepted 12 September 2023
Available online 18 September 2023
0959-6526/© 2023 Published by Elsevier Ltd.

## Page 2

as fertilizers, incinerated, or integrated into building materials (Moulato et al., 2022). Therefore, it is essential to select appropriate low-carbon sludge treatment technologies that meet the requirements of carbon neutrality and strict regulations.

There is increasing interest in developing assessment models to identify carbon footprints and quantify GHG emissions from sludge treatment and disposal routes as a necessary evaluation aspect. Although the IPCC Guidelines are the most commonly used empirical models to estimate GHG emissions, they are associated with high levels of uncertainty and variability because of many strong assumptions (Corominas et al., 2012). These assumptions include the fossil carbon fraction in sludge not commonly being considered and \( \text{CO}_2 \) emissions from sludge treatment being treated as biogenic (IPCC, 2019). However, sludge generally exists as a binary mixture of fossil and biogenic origin materials, mainly produced by human activities. The demand for petrochemical products, such as food additives, cosmetics, detergents, medications, and other persistent synthetic substances, is increasing substantially. These products are considered contributors to fossil carbon in sludge (Lorenz et al., 2022), which means that various sources of sludge may have distinct distributions of fossil and biogenic carbon. Sludge is classified into municipal sludge (MS) and industrial sludge (Shi et al., 2018). Compared to MS, industrial sludge has lower output and higher heavy metal content (Wang et al., 2021). In previous studies, Kang et al. (2017) found that the fossil carbon fraction of sludge ranged from 22.62% to 23.75% using radiocarbon dating method; Tseng et al. (2016) calculated the fossil carbon contributions of primary and secondary sludge from three municipal water resource recovery facilities (primarily residential wastewater and a portion of industrial wastewater) to be 0.5–5.2% and 14.3–16.4%, respectively; Lorenz et al. (2022) found that sludge generated from wastewater with an industrial contribution below 45% had a fossil carbon fraction of 24%, while sludge produced from wastewater with a higher industrial contribution (>45%) had a fossil carbon fraction ranging from 29% to 72%. It can be inferred that, although the fossil carbon fraction of sludge varies by region, it is generally always greater than 0. Therefore, it is necessary to investigate the fossil carbon characteristics of sludge from various sources and re-evaluate the GHG emissions from sludge treatment processes by applying more precise assessment models instead of the IPCC.

Fossil carbon is more difficult to degrade than biogenic carbon (Li et al., 2023). Therefore, fossil \( \text{CO}_2 \) is commonly regarded to be generated from sludge incineration and energy consumption (Mohn et al., 2008; Niu et al., 2013). In addition, only \( \text{CH}_4 \) and \( \text{N}_2\text{O} \) emissions are measured during the biological treatment of sludge (Xu et al., 2021; Yang et al., 2023). However, Law et al. (2013) found that during anaerobic digestion, the organic carbon in sludge was converted to biogas (mainly \( \text{CO}_2 \) and \( \text{CH}_4 \)), resulting in a 12% decrease in fossil carbon mass and a 54% loss of biogenic carbon. Liu et al. (2021) found that fossil \( \text{CO}_2 \) accounted for 36–65% of the total GHG emissions in a wastewater treatment plant with an incineration unit. Therefore, some of the fossil and biogenic carbon in sludge migrates into GHGs during the treatment processes (Ding et al., 2021). It can be concluded that fossil and biogenic carbon have different decomposition behaviors and migration shares to GHGs in various sludge treatment approaches. Moreover, a significant number of fossil region GHGs are underestimated (Wang et al., 2022). However, there are currently no comprehensive assessment models available for estimating direct GHG emissions from the perspective of fossil and biogenic carbon migration. Few studies have focused on GHG emissions from sludge generated from various sources.

Therefore, the MS and three typical types of industrial sludge were selected as the research subjects. Compared to MS, chemical sludge (CS) generated from petrochemical plants typically contains a high content of various petroleum hydrocarbons (Deng et al., 2020); tannery sludge (TS) contains nutrient-rich organic substances (Lee et al., 2018), while textile dyeing sludge (TDS) has a higher concentration of toxic organic matter (Wang et al., 2019). This study proposed a comprehensive model based on carbon migration to accurately evaluate GHG emissions from four typical sludge treatment and disposal routes. Fossil \( \text{CO}_2 \) and \( \text{CH}_4 \) emissions in oxygen-rich (incineration and composting) and oxygen-poor environments (landfills and anaerobic digestion) were estimated based on the degradation rates of fossil and biogenic carbon. Four types of sludge were examined to determine the fossil carbon fractions using the \( ^{14}\text{C} \) method. The specific objectives of this study were to (i) calculate the GHG emissions from four sludge treatment and disposal routes, (ii) identify the GHG emission contributions of key sludge treatment units, and (iii) evaluate the sensitivity of fossil carbon and carbon content to GHG emission factors. This study provides an accurate GHG emissions assessment model and quantitative data to improve the quality of evaluating sludge treatment processes.

2. Methods

2.1. Construction of GHG emissions assessment model

2.1.1. System boundary

In this study, four major sludge treatment routes were discussed: route 1 (R1): dry incineration + utilization of ash and slag as building materials; route 2 (R2): anaerobic digestion + land application; route 3 (R3): aerobic composting + land application; and route 4 (R4): deep dewatering + safe landfill. CS, TS, TDS, and MS samples were collected from a sludge incineration plant in Jiaxing, Zhejiang Province, China. The GHG emissions generated by sludge treatment processes were divided into three types: (1) direct GHG emissions, (2) indirect GHG emissions, and (3) carbon offsets. We estimated \( \text{CO}_2 \), \( \text{CH}_4 \), and \( \text{N}_2\text{O} \) emissions and converted them into \( \text{CO}_{2\text{eq}} \) by multiplying their respective global warming potentials (GWPs) of 1, 28, and 265 (Islam et al., 2022).

The evaluation boundaries for the four typical routes are illustrated in Fig. 1. In R1, sludge incineration resulted in an oxygen-rich environment and emitted fossil \( \text{CO}_2 \), \( \text{CH}_4 \), and \( \text{N}_2\text{O} \). In R2, biological conversion generated fossil \( \text{CO}_2 \), \( \text{N}_2\text{O} \), and \( \text{CH}_4 \), whereas \( \text{CH}_4 \) and \( \text{N}_2\text{O} \) were also emitted during sludge land utilization. In R3, the degradation rate of refractory organic matter (e.g., polycyclic aromatic hydrocarbons) during composting was higher than that during anaerobic digestion (McNally et al., 1998). Most petroleum hydrocarbons were biodegradable under oxygen-sufficient conditions (Prince and Walters, 2016). Therefore, we assumed that all organic carbon was biodegradable and that two-thirds was converted to \( \text{CO}_2 \) via microbial alienation in R3 (Jie et al., 2013; Xie et al., 2023). \( \text{N}_2\text{O} \) was also generated during composting, but \( \text{CH}_4 \) was not considered (Wei et al., 2020). After aerobic fermentation, the compost product contained 48.5% water and was dryer and less odorous than anaerobically digested sludge (Chen et al., 2012). Therefore, it did not require dehydration. In R4, the sludge landfilled seigniorated significant fugitive GHG emissions (\( \text{CO}_2 \), \( \text{CH}_4 \), and \( \text{N}_2\text{O} \)). Indirect GHG emissions were primarily generated from the consumption of electricity, heat, and chemicals, whereas indirect emissions from sludge transportation were not taken into account (Zhuang et al., 2020). The by-products (e.g., biogas, ash and slag, digestate, compost, and landfill gas) were utilized to replace carbon-intensive conventional products, such as coal, chemical fertilizer, and cement clinker, thus constituting carbon offsets and reducing GHG emission levels.

2.1.2. GHG emissions assessment model

Based on the above analysis, a new model was constructed within the boundaries. The generated GHG emissions referred to the sum of direct GHG emissions (\( E_1 \)) and indirect GHG emissions (\( E_2 \)). The net GHG emissions (\( E \)) were equal to the sum of the generated GHG emissions and the carbon offset (\( E_3 \)). The selected functional unit was 1 ton of dry-base sludge (DS). The GHG emission factor (\( EF \)) was used to assess the amount of GHG emissions per functional unit. It was calculated by dividing \( E \) by the dry-base quality of sludge (\( M_d \)):

\[
E = E_1 + E_2 + E_3
\]

## Page 3

Fig. 1. Analytical system boundary of four sludge treatment and disposal routes in this study.

\[
EF = E / M_d \tag{2}
\]

The key differences between this study and previous analyses were the measurements of the direct emissions of R1 (E_{R1,1}), R2 (E_{R2,1}), R3 (E_{R3,1}), and R4 (E_{R4,1}). Owing to the different biodegradabilities of fossil and biogenic carbon under oxygen-adequate and oxygen-insufficient conditions, they migrated into GHGs at different mass fractions: a 12% decrease in the mass of fossil carbon and a 54% loss of biogenic carbon during anaerobic digestion (Law et al., 2013), and complete decomposition of both fossil and biogenic carbon during composting. To simplify the calculation, several assumptions were made: (1) the isotopic fractionation of biogenic and fossil carbon was not considered in the production of CH\(_4\) and CO\(_2\) during anaerobic digestion, and CO\(_2\) and humus during composting; (2) the carbon migration behavior of sludge in landfills was assumed to be similar to that in anaerobic digesters, as landfills were relatively inefficient anaerobic digesters (Bogner et al., 2008); and (3) the oxidation rate of CH\(_4\) in landfill gas in landfill cover material was assumed to be 0. In summary, the equations for calculating direct emissions were written as follows:

\[
E_{R1,1} = E_{R1,CO2} + E_{R1,CH4} \cdot GWP_{CH4} + E_{R1,NO2} \cdot GWP_{NO2} = M_d \cdot C_d \cdot X_f \cdot OF \cdot 44/12 + M_d \cdot EF_{R1,CH4} \cdot GWP_{CH4} + M_d \cdot EF_{R1,NO2} \cdot GWP_{NO2} \tag{3}
\]

\[
E_{R2,1} = E_{R2,CO2} + E_{R2,CH4} \cdot GWP_{CH4} + E_{R2,NO2} \cdot GWP_{NO2} = M_d \cdot C_d \cdot X_f \cdot DR_f \cdot R_{CO2} \cdot 44/12 + (M_d \cdot N_d \cdot EF_{R2,NO} + M_{R2,l} \cdot EF_{N2,O,l}) \cdot GWP_{N2,O} \tag{4}
\]

\[
E_{R3,1} = E_{R3,CO2} + E_{R3,CH4} + E_{R3,NO2} = M_d \cdot C_d \cdot X_f \cdot Y \cdot 44/12 + M_{R3,l} \cdot EF_{CH4,l} \cdot GWP_{CH4} + (M_d \cdot N_d \cdot EF_{N2,O,c} + M_{R3,l} \cdot N_{R3,l} \cdot EF_{N2,O,l}) \cdot GWP_{N2,O} \tag{5}
\]

\[
E_{R4,1} = E_{R4,CO2} + E_{R4,CH4} + E_{R4,NO2} = M_d \cdot C_d \cdot X_f \cdot DR_f \cdot R_{CO2} \cdot 44/12 + M_d \cdot C_d \cdot (X_f \cdot DR_f + X_b \cdot DR_b) \cdot R_{CH4} \cdot 16/12 \cdot (1 - \lambda) \cdot GWP_{CH4} + M_d \cdot N_d \cdot EF_{R4,N2,O} \cdot GWP_{N2,O} \tag{6}
\]

where \( GWP_{CH4} \) and \( GWP_{NO2} \) are the GWPs of CH\(_4\) and N\(_2\)O, respectively; \( C_d \) and \( N_d \) are the carbon and nitrogen content of sludge on a dry basis, respectively; \( X_f (\%) \) and \( X_b (\%) \) are fossil and biogenic carbon fractions, respectively; \( OF (\%) \) is the oxidation factor of \( C_d \) 44/12 and 16/12 are the molecular weight ratios of CO\(_2\) and C, CH\(_4\) and C, respectively; \( R_{CH4} (\%) \) and \( R_{CO2} (\%) \) are the mass ratios of CH\(_4\) and CO\(_2\) in biogas or landfill gas, respectively; \( M_{R2,l} \) (t) and \( M_{R3,l} \) (t) are the dry basis qualities of digestate and sludge compost for land application, respectively; \( N_{R2,l} (\%) \) and \( N_{R3,l} (\%) \) are the nitrogen content of digestate and compost, respectively; \( DR_f (\%) \), \( DR_b (\%) \), \( \varphi (\%) \), \( \gamma (\%) \), and \( \lambda (\%) \) are the ratios of fossil carbon degradation, biogenic carbon degradation, biogas leakage, microbial alienation and landfill gas recovery, respectively; \( EF_{R1} \), \( CH4 \) (tCH\(_4\)/t DS), \( EF_{R1} \), \( N_{2O} \) (tN\(_2\)O/t DS), \( EF_{CH4,l} \) (tCH\(_4\)/t DS), \( EF_{NO2,l} \) (tN\(_2\)O/t N), \( EF_{R2} \), \( N_{2O} \) (tN\(_2\)O/t N), \( EF_{NO,c} \) (tN\(_2\)O/t DS), and \( EF_{R4} \), \( N_{2O} \) (tN\(_2\)O/t N) are the GHG emission factors of CH\(_4\) of incineration, N\(_2\)O of incineration, CH\(_4\) of land application, N\(_2\)O of land application, N\(_2\)O of anaerobic digestion, N\(_2\)O of composting, and N\(_2\)O of landfill, respectively.

Indirect GHG emissions and carbon offsets were calculated using the emission factor method, which has been commonly adopted in previous studies (Chen and Kuo, 2016; Wang et al., 2022), and the model equations are shown in Text S1.

2.2. Determination of fossil carbon fractions

Accelerator mass spectrometer (AMS) was used to determine the fossil and biogenic carbon fractions of sludge samples. By performing ionization acceleration of the sample atoms and analyzing their energy,

where \( GWP_{CH4} \) and \( GWP_{NO2} \) are the GWPs of CH\(_4\) and N\(_2\)O, respectively; \( C_d \) and \( N_d \) are the carbon and nitrogen content of sludge on a dry basis, respectively; \( X_f (\%) \) and \( X_b (\%) \) are fossil and biogenic carbon fractions, respectively; \( OF (\%) \) is the oxidation factor of \( C_d \) 44/12 and 16/12 are the molecular weight ratios of CO\(_2\) and C, CH\(_4\) and C, respectively; \( R_{CH4} (\%) \) and \( R_{CO2} (\%) \) are the mass ratios of CH\(_4\) and CO\(_2\) in biogas or landfill gas, respectively; \( M_{R2,l} \) (t) and \( M_{R3,l} \) (t) are the dry basis qualities of

## Page 4

Table 1
Compositions and HHVs of sludge samples.

| Sample | Proximate analysis (wt%) | Ultimate analysis (wt%) | HHV<sup>db</sup> (kJ/kg) |
|--------|----------------------------|-------------------------|---------------------|
|        | \(M^{ar}\) | \(A^{db}\) | \(V^{db}\) | \(F^{db}\) | \(C\) | H | N | S | \(O^{a}\) | |
| CS     | 71.58 | 54.23 | 45.53 | 0.24 | 19.05 | 2.54 | 0.85 | 0.22 | 23.11 | 7569.10 |
| TS     | 72.43 | 31.81 | 63.82 | 4.37 | 40.37 | 5.92 | 5.72 | 6.98 | 9.20 | 19758.32 |
| TDS    | 73.19 | 49.31 | 50.48 | 0.39 | 23.79 | 3.69 | 2.47 | 3.46 | 17.28 | 11509.20 |
| MS     | 80.4  | 61.57 | 34.66 | 3.77 | 16.14 | 3.18 | 2.43 | 5.26 | 11.42 | 8260.93 |

M, moisture; A, ash content; V, volatile matter; F, fixed carbon; C, carbon content; H, hydrogen content; N, nitrogen content; S, sulfur content; O, oxygen content; HHV, high heating value; ar, as received; db, dry basis; a, calculated by the difference.

sludge samples were sealed in vacuum quartz tubes and oxidized to \(CO_2\) at 850 °C for 12 h. The \(CO_2\) was then purified in a −90 °C alcohol liquid nitrogen cold trap to remove water and frozen in a liquid nitrogen cold trap to eliminate impurity gases using a vacuum pump. Finally, the purified \(CO_2\) was converted to graphite following the procedure described by Liu et al. (2019).

2.3. Data sources

The ultimate and proximate analysis results and higher heating values (HHVs) of the sludge samples are presented in Table 1. According to on-site data from the sludge incineration plant, the water content of hot-dried sludge was 35.7%. Data on the GHG emission factors for key sludge treatment and disposal units were collected and are summarized in Table S1. Table S2 lists the material inventories, including electricity and chemicals. Additionally, the recommended biogas leakage rate was 5% (Zhang et al., 2022). The conservative value selected for the ratio of landfill gas recovery was 40% (Xiaoqian et al., 2018).

2.4. Sensitivity analysis

A sensitivity analysis was conducted to evaluate the influence of the selected parameters on the GHG emission factors. In this study, fossil carbon and C content were selected as key parameters and independent variables to evaluate their sensitivity to GHG emissions. These two parameters increased and fell by 15% at 5% intervals. It was assumed that the HHVs of the sludge remained constant when the C content changed. The sensitivity ratios (SRs) of the GHG emission factors were calculated using the equation: \(SR = [(result \ variation)/(parameter \ variation)] \cdot [(initial \ parameter)/(initial \ result)]\) (Delre et al., 2019). A higher SR indicates that the GHG emission factors are more sensitive to this parameter.

3. Results and discussion

3.1. Fossil carbon fractions

The \(^{14}C\) experiments were conducted three times for CS, TS, and TDS, and twice for MS. As shown in Fig. 2, the fossil carbon fractions of sludge from different sources ranges from 13.62% to 97.37%. The average fossil carbon fractions of the four typical types of sludge differ noticeably: 84.11% for CS, 25.99% for TS, 79.19% for TDS, and 45.97% for MS, although there are slight fluctuations between different samples of the same sludge type.

Petrochemical products are a latent source of fossil carbon that enters sewage treatment plants (Petrovic and Barceló, 2004). Moreover, hydrophobic compounds (e.g., hydrocarbons and oils) in sewage tend to sorb onto settling particles and enter the sludge (Heidler and Halden, 2008). Therefore, sludge samples from chemical plants contain higher proportions of fossil carbon. We speculate that the high fossil carbon fraction values of CS and TDS are due to the abundant use of petrochemical products, such as chemicals and dyes, during the production or disposal of refuse in factories. Natural materials of modern animal products enter tanneries, resulting in a high proportion of biogenic carbon and a low fossil carbon fraction in the TS. In the MS, fossil carbon is likely to be generated from materials used in daily life, including medicines, cosmetics, personal care products, and detergents. The fossil carbon fractions of sludge in this study are higher than the value range reported in earlier studies, which were 3.3–6.2% (Liu et al., 2021) and less than 35% (Kang et al., 2018). However, this range is close to 11–72% (Lorenz et al., 2022). This further proves that the fossil carbon fraction is greatly affected by the geographic region of the collected sludge.

3.2. GHG emission factors

In this section, a detailed analysis was conducted on the generated GHG emissions, carbon offsets, and net GHG emissions of four sludge treatment and disposal routes (Fig. 3). The relative magnitude of the GHG emission levels under different sludge treatment and disposal routes is comparable to that in a previous study, that is, the highest GHG emission level was from landfilling, followed by incineration, composting, and anaerobic digestion (Xu et al., 2021).

In general, among the four routes, R2 has relatively low and concentrated GHG emission factors (0.48–0.54 t \(CO_2eq/t\) DS). R4 has the highest GHG emission levels (1.18–3.75 t \(CO_2eq/t\) DS) due to a significant amount of landfill gas escaping into the atmosphere. R1 (0.69–0.93 t \(CO_2eq/t\) DS) (excluding TS) and R3 (0.52–0.78 t \(CO_2eq/t\) DS) have GHG emission levels between R2 and R4. In Fig. 3 (b), it is noteworthy that R1 has the lowest GHG emission level (−0.10 t \(CO_2eq/t\) DS), and R4 has the highest GHG emission level (3.75 t \(CO_2eq/t\) DS), which is attributed to the highest calorific value (19758.32 kJ/kg) and the lowest fossil carbon fraction (25.99%) of TS. As shown in Fig. 3 (d), the GHG emission factor of R3 is lower than that of R2. This is because MS has the lowest absolute amount of fossil carbon (C content multiplied by the fossil carbon fraction), resulting in lower GHG emissions from aerobic composting compared to anaerobic digestion.

## Page 5

Table 2Comparative results of GHG emission factors in this study and other literatures (t/t DS).\begin{tabular}{|c|c|c|c|c|c|}
\hline
Sludge treatment and disposal route & Sludge sources & Total CO\textsubscript{2eq} (including biogenic CO\textsubscript{2}) & Net CO\textsubscript{2eq} (excluding the biogenic CO\textsubscript{2}) & Net CO\textsubscript{2eq} (excluding CO\textsubscript{2}) & References \\
\hline
R1 & MS & - & 0.69 & - & This study \\
Thickening+centrifugal dewatering+drying+incineration & - & - & - & 1.458 & Zhao et al. (2021) \\
Sludge incineration & MS & 2.341 & - & - & Wei et al. (2020) \\
R2 & MS & - & 0.53 & - & This study \\
Thickening+anaerobic digestion+dewatering+residue land application & - & 1.133 & 0.372 & - & Niu et al. (2013) \\
Thickening+anaerobic digestion+centrifugal dewatering+drying+land application & - & - & - & 0.7592 & Zhao et al. (2021) \\
Anaerobic digestion+land application & MS & 0.960 & - & - & Wei et al. (2020) \\
Anaerobic digestion+land use & Urban sludge & - & - & 0.572 & Xu et al. (2021) \\
R3 & - & - & 0.52 & - & This study \\
Aerobic composting+land use & - & - & - & 0.763 & Xu et al. (2021) \\
Centrifugal dewatering+transportation+composting+transportation+fertilizer for urban greening & MS & - & - & 0.509 & Liu et al. (2013) \\
Aerobic compost+land application & MS & 0.731 & - & - & Wei et al. (2020) \\
R4 & MS & - & 1.58 & - & This study \\
Deep dewatering+emergency landfill & Urban sludge & - & - & 2.161 & Xu et al. (2021) \\
Thickening+filter pressing+landfilling & - & - & - & 4.322 & Zhao et al. (2021) \\
Filter pressing+transportation+landfilling & MS & - & - & 1.992 & Liu et al. (2013) \\
Sanitary landfills & MS & 1.587 & - & - & Wei et al. (2020) \\
\hline
\end{tabular}

## Page 6

Among the various approaches to carbon offsets, substituting coal equivalent and construction materials accounts for the largest offset proportion of generated GHG emissions (48.6–106.02%), followed by biogas utilization and fertilizer substitute (15.44–54.29%); the lowest is sludge landfill gas utilization (2.37–3.61%). However, the energy-intensive incineration and drying processes of the sludge in R1 generate significant amounts of direct and indirect GHG emissions. Thus, R1 has a relatively high GHG emission level owing to the insufficient recovery of energy and materials to offset the associated emissions.

In conclusion, despite the high GHG emission levels of R1, it effectively reduces sludge volume, stabilizes heavy metals, and minimizes environmental impact, thus making it a beneficial treatment and disposal approach. For sludge with a high calorific value and a low fossil carbon fraction, R1 is an ideal strategy for reducing GHG emissions. R3 has low GHG emissions and little carbon compensation, making it an environmentally friendly choice. Among the four routes considered for the different types of sludge, R2 is a highly promising alternative for sludge treatment because of its energy recovery capabilities and relatively low GHG emissions.

3.3. Comparison of GHG emission factors in this study and others

Extensive previous studies on the GHG emission factors of sludge treatment have primarily focused on MS or urban sludge. Therefore, only MS was compared in this section. The comparative results are shown in Table 2. The results from the total \( \text{CO}_{2\text{eq}} \) (including biogenic \( \text{CO}_{2} \) ) show that, including biogenic \( \text{CO}_{2} \) in the emission inventory generally overestimates GHG emissions. The net \( \text{CO}_{2\text{eq}} \) (excluding biogenic \( \text{CO}_{2} \) ) in other studies are lower because of the additional consideration of \( \text{CO}_{2} \) converted from fossil carbon oxidation of the sludge in this study. In terms of net \( \text{CO}_{2\text{eq}} \) (excluding \( \text{CO}_{2} \) ), the majority of GHG emission factors in this study are generally lower than those in other studies. This difference is attributed to the inclusion of additional processes (e.g., sludge concentration and transport) and different power and chemical inputs in the calculations of other studies. It is worth noting that in this study, “biogenic \( \text{CO}_{2} \)” refers to \( \text{CO}_{2} \) derived from biogenic carbon, while other studies regard it to include \( \text{CO}_{2} \) generated from organic carbon oxidation and biogas combustion (Niu et al., 2013; Pagilla et al., 2009), or only \( \text{CO}_{2} \) produced during sludge degradation (Houillon and Jolliet, 2005). However, further discussion is not possible owing to the numerous complex factors that influence GHG emission performance, such as the physical and chemical properties of sludge, process conditions, transport distances, and GHG emission factors of various process units and materials.

3.4. Contributions to GHG emissions

The GHG emission shares of various units were analyzed to identify the main contributors to high GHG emissions. The results are illustrated in Figs. 4-7.

The distribution of direct emissions is significantly higher than that of indirect emissions in R3 and R4, regardless of the sludge type, whereas in R1, the inverse is true. In terms of direct emissions, fossil \( \text{CO}_{2} \) emissions account for 50.8–72.4% in R1, 1.5–7.2% in R2, 33.1–57.2% in R3, and 3.6–3.7% in R4; while \( \text{CH}_{4} \) emissions contribute to 0.07–0.13% in R1, 57.6–74.2% in R2, 8.8–15.0% in R3, and 91.8–94.0% in R4; and \( \text{N}_{2}\text{O} \) emissions account for 27.5–49.0% in R1, 18.6–40.3% in R2, 31.9–55.6% in R3, and 2.2–4.6% in R4. Therefore, fossil \( \text{CO}_{2} \) and \( \text{N}_{2}\text{O} \) contribute to the majority of the direct GHG emissions in R1 and R3, which illustrates that fossil \( \text{CO}_{2} \) emissions are not negligible. Compared to anaerobic conditions, aeration is not only preferable for \( \text{CO}_{2} \) emissions, but also for \( \text{N}_{2}\text{O} \) emissions. In R3, improving the aeration measures, adding materials for co-composting, and regularly turning the pile could effectively reduce GHG emissions (Huang et al., 2022). Because the GWP of \( \text{CH}_{4} \) is 25 times greater than that of \( \text{CO}_{2} \), \( \text{CH}_{4} \) emitted in oxygen-starved environments (anaerobic digesters and landfills) is the primary contributor to direct GHG emissions. This highlights the importance of biogas and landfill gas recovery for mitigating GHG emissions.

Regarding indirect GHG emissions, chemicals and electricity consumption make significant contributions: the \( \text{CO}_{2\text{eq}} \) generated by electricity consumption accounts for 32.0–45.9% of indirect emissions in R1, 19.2–22.4% in R2, 100% in R3, and 19.2% in R4; while chemicals consumption contributes to 77.0–80.9% of \( \text{CO}_{2\text{eq}} \) in R2 and 80.8% in R4. Sludge drying is a significant source of GHG emissions. The moisture content of the sludge is 71.58%, 72.43%, 73.19%, and 80.4% for CS, TS, TDS, and MS, respectively. Correspondingly, the proportion of \( \text{CO}_{2\text{eq}} \) produced by heat consumption to indirect GHG emissions in R1 follows the same trend as the moisture content. Consequently, reducing chemicals and heat consumption in the sludge dewatering process, enhancing the efficiency of the dewatering process and flocculants, and improving

## Page 7

the energy recovery rate of biogas and waste heat are crucial for lowering GHG emissions.

3.5. Sensitivity analysis

The results of the sensitivity analysis are shown in Fig. 8. Regardless of variations in fossil carbon fraction or C content change rates (±15%, ±10%, ±5%), the SR values remain consistent for the same type of sludge treated by the same route. Among the four types of sludge, the GHG emission factors of TS in R1 are the most sensitive to variations in fossil carbon fraction and C content, owing to its highest C content and lowest fossil carbon fraction. Considering the findings from Section 3.2, it is evident that sludge with a high calorific value and a low fossil carbon fraction treated by R1 exhibits lower GHG emission performance. Furthermore, variations in these parameters of this type of sludge result in more pronounced fluctuations in GHG emissions. In oxygen-sufficient environments (R1 and R3), the GHG emission factors of sludge increase remarkably when the fossil carbon fraction and C content increase (as the GHG emission factor and SR of TS in R1 are both negative, GHG emissions also increase).

However, these two parameters have little effect on the GHG emissions of R2, regardless of the sludge type. One possible reason for this is that the increased GHG emissions generated by the rise in fossil carbon and C content are countered by the enhanced carbon offsets induced by an increase in biogas utilization. This further proves that R2 is a stable low-GHG emission route. For R4, it is worth noting that the GHG emission factors increase as the fossil carbon fraction decreases, whereas they are positively associated with variations in C content. This is because a decrease in the fossil carbon fraction results in a corresponding increase in the content of decomposable biogenic carbon, thus leading to an increase in fugitive landfill gas emissions.

## Page 8

Fig. 7. GHG emission contributions of process units in R4 of (a) CS, (b) TS, (c) TDS, and (d) MS.

Fig. 8. Sensitivity of the fossil carbon fraction and C content.

4. Conclusions

In this study, a comprehensive model was firstly proposed for GHG emissions assessment by considering fossil and biogenic carbon migration behaviors. The GHG emission performances of four typical sludge treatment and disposal routes for four types of sludge were evaluated. This evaluation utilized sludge-specific data, including the determination results of fossil carbon fractions, measured ultimate and proximate analysis data, and HHVs. The key findings of the study are as follows:

- CS had the highest fossil carbon fraction (84.11%), followed by TDS (79.19%), MS (45.97%), and TS (25.99%). Sludge from different regions had different distribution characteristics of fossil and biogenic carbon.
- Only the TS treated by R1 was carbon-negative (−0.10 t CO₂eq/t DS). GHG emission factors of other approaches were all positive: R4 had the highest GHG emission levels (1.18–3.75 t CO₂eq/t DS), followed by R1 (0.69–0.93 t CO₂eq/t DS) (excluding TS), R3 (0.52–0.78 t CO₂eq/t DS), and R2 (0.48–0.54 t CO₂eq/t DS). For sludge with a high calorific value and a low fossil carbon fraction, R1 is an ideal carbon reduction strategy to achieve carbon neutrality. R2 exhibits stable advantages in low GHG emissions and is a highly promising alternative for sludge treatment. Landfill sludge disposal should be minimized in the future.
- The net CO₂eq (excluding biogenic CO₂) in this study was higher than that in other studies, because our model considered the CO₂ generated from fossil carbon oxidation.
- Fossil CO₂ and N₂O contributed the majority of the direct GHG emissions under oxygen-adequate conditions (R1 and R3), whereas in an anoxic treatment environment, CH₄ was the primary contributor. Chemical consumption was the primary source of indirect GHG emissions in R2 and R4. The proportion of indirect GHG emissions generated by heat consumption increased as the moisture content of the sludge increased. To generate more avoided emissions, it is important to improve the efficiencies of drying and dewatering and enhance the rates of energy recovery from combustion and landfill gases.
- The sensitivity analysis results demonstrated that the GHG emission factors of R1 and R3 were positively correlated with the fossil carbon fraction and C content. The GHG emission factors of R4 were positively correlated with sludge's C content and negatively correlated with the fossil carbon fraction. However, they had little effect on the GHG emissions of R2, regardless of the sludge type. Thus, R2 is the preferred treatment route for sludge with unclear chemical properties.

Extant research rarely involves the issue of the migration shares of fossil and biogenic carbon in different types of sludge, which were assumed to be the same regardless of the sludge type in this study. In addition to GHG emissions, it is crucial to consider other environmental impacts of sludge treatment, such as heavy metals, air pollution, acidification, and human toxicity. Further research is necessary to improve the database of this model and to develop an overall assessment model that incorporates various environmental impact assessments.

**CRediT authorship contribution statement**

Yu Pan: Conceptualization, Methodology, Formal analysis, Writing – original draft. Pei Li: Resources, Investigation, Writing – review &

## Page 9

editing. Kun Song: Investigation, Writing - review & editing. Gefei Liu: Resources, Investigation, Writing - review & editing. Lianming Li: Resources, Investigation. Pingheng Zhang: Resources, Investigation. Jun Gong: Resources, Investigation. Qunxing Huang: Conceptualization, Methodology, Resources, Supervision, Funding acquisition.  

# Declaration of competing interest  

We declare that we have no financial and personal relationships with other people or organizations that can inappropriately influence our work, there is no professional or other personal interest of any nature or kind in any product, service and/or company that could be construed as influencing the position presented in, or the review of, the manuscript entitled "New model for evaluating greenhouse gas emissions from sludge treatment based on fossil and biogenic carbon migration".  

# Data availability  

Data will be made available on request.  

# Acknowledgments  

The authors would like to greatly acknowledge the Key Research and Development Program of Zhejiang Province, China (2021C03164). We thank the Institute of Heavy Ion Physics of Peking University, Xi' an Accelerator Mass Spectrometry Center, and Third Institute of Oceanography, and Ministry of Natural Resources for determinations of fossil carbon fractions.  

# Appendix A. Supplementary data  

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2023.138845.  

# References  

Akram, R., Turan, V., Wahid, A., Ijaz, M., Shahid, M.A., Kaleem, S., Hafeez, A., Maqbool, M.M., Chaudhary, H.J., Munis, M.F.H., Mubeen, M., Sadiq, N., Murtaza, R., Kazmi, D.H., Ali, S., Khan, N., Sultana, S.R., Fahad, S., Amin, A., Nasim, W., 2018. Paddy land Pollutants and their role in climate change. In: Hashmi, M.Z., Varma, A. (Eds.), Environmental Pollution of Paddy Soils. Springer International Publishing, Cham, pp. 113-124. Bogner, J., Pipatti, R., Hashimoto, S., Diaz, C., Mareckova, K., Diaz, L., Kjeldsen, P., Monni, S., Faaji, A., Gao, Q., 2008. Mitigation of global greenhouse gas emissions from waste: conclusions and strategies from the intergovernmental Panel on climate change (IPCC) fourth assessment report. Working group III (mitigation). Waste Manage. (Tucson, Ariz.) 26 (1), 11-32. Chen, H., Yan, S., Ye, Z., Meng, H., Zhu, Y., 2012. Utilization of urban sewage sludge: Chinese perspectives. Environ. Sci. Pollut. Res. 19, 1454-1463. Chen, Y.-C., Kuo, J., 2016. Potential of greenhouse gas emissions from sewage sludge management: a case study of Taiwan. J. Clean. Prod. 129, 196-201. Corominas, L., Flores-Alsina, X., Snip, L., Vanrolleghem, P.A., 2012. Comparison of different modeling approaches to better evaluate greenhouse gas emissions from whole wastewater treatment plants. Biotechnol. Bioeng. 109 (11), 2854-2863. Delre, A., ten Hoeve, M., Scheutz, C., 2019. Site-specific carbon footprints of Scandinavian wastewater treatment plants, using the life cycle assessment approach. J. Clean. Prod. 211, 1001-1014. Deng, S., Tan, H., Wang, X., Lu, X., Xiong, X., 2020. Ash fusion characteristics and mineral matter transformations during sewage sludge/petrochemical sludge co-firing with wheat straw. J. Clean. Prod. 260, 121103. Ding, A., Zhang, R., Ngo, H.H., He, X., Ma, J., Nan, J., Li, G., 2021. Life cycle assessment of sewage sludge treatment and disposal based on nutrient and energy recovery: a review. Sci. Total Environ. 769, 144451. Heidler, J., Halden, R.U., 2008. Meta-analysis of mass balances examining chemical fate during wastewater treatment. Environ. Sci. Technol. 42 (17), 6324-6332. Houillon, G., Jolliet, O., 2005. Life cycle assessment of processes for the treatment of wastewater urban sludge: energy and global warming analysis. J. Clean. Prod. 13 (3), 287-299. Hu, W., Tian, J., Chen, L., 2019. Greenhouse gas emission by centralized wastewater treatment plants in Chinese industrial parks: inventory and mitigation measures. J. Clean. Prod. 225, 883-897. Huang, D., Gao, L., Cheng, M., Yan, M., Zhang, G., Chen, S., Du, L., Wang, G., Li, R., Tao, J., 2022. Carbon and N conservation during composting: a review. Sci. Total Environ., 156355  

IPCC, 2019. 2019 refinement to the 2006 IPCC Guidelines for national greenhouse gas inventory. stl. (Accessed 16 June 2023). Islam, S.M., Gairhe, Y.K., Islam, M.R., Ahmed, M.N., Akter, M., Singh, U., Sander, B.O., 2022. Mitigating greenhouse gas emissions from irrigated rice cultivation through improved fertilizer and water management. J. Environ. Manag. 307, 114520. Jie, P., Xingzhong, Y., Hongwei, J., Huajun, H., wenkai, B., 2013. Analysis on greenhouse gas emissions from different sewage sludge treatments and disposal processes (in Chinese), 7 (6), 2285-2290. Kang, S., Cho, C., Kim, K.-H., Jeon, E.-c., 2018. Fossil carbon fraction and measuring cycle for sewage sludge waste incineration. Sustainability 10 (8), 2790. Kang, S., Kim, S., Lee, J., Jeon, Y., Kim, K.-H., Jeon, E.-c., 2017. A study on applying biomass fraction for greenhouse gases emission estimation of a sewage sludge incinerator in Korea: a case study. Sustainability 9 (4), 557. Law, Y., Jacobsen, G.E., Smith, A.M., Yuan, Z., Lant, P., 2013. Fossil organic carbon in wastewater and its fate in treatment plants. Water Res. 47 (14), 5270-5281. Lee, L.H., Wu, T.Y., Shak, K.P.Y., Lim, S.L., Ng, K.Y., Nguyen, M.N., Teoh, W.H., Biotechnology, 2018. Sustainable approach to biotransform industrial sludge into organic fertilizer via vermicomposting: a mini-review. J. Chem. Technol. Biotechnol. 93 (4), 925-935. Li, L., Du, G., Yan, B., Wang, Y., Zhao, Y., Su, J., Li, H., Du, Y., Sun, Y., Chen, G., 2023. Carbon footprint analysis of sewage sludge thermochemical conversion technologies. Sustainability 15 (5), 4170. Liu, B., Wei, Q., Zhang, B., Bi, J., 2013. Life cycle GHG emissions of sewage sludge treatment and disposal options in Tai Lake Watershed, China. Sci. Total Environ. 447, 361-369. Liu, C., Oshita, K., Takaoka, M., Fukutani, S., 2021. Behaviour of fossil and biogenic carbon in sewage sludge treatment processes and their impacts on greenhouse gas emissions. Chem. Eng. Trans. 89, 97-102. Liu, H., Qiao, H., Liu, S., Wei, G., Zhao, H., Li, K., Weng, F., 2023. Energy, environment and economy assessment of sewage sludge incineration technologies in China. Energy 264, 126294. Liu, S., Yang, Y., Sheng, X., Zhang, H., Jiang, Y., Shi, H., 2019. 14C Sample preparation vacuum line and graphite preparation method for 14C-AMS measurement (in Chinese). Rock Miner. Anal. 38 (3), 270-279. Lorenz, G.D., Voerkelius, S., Huxol, S., Garvens, H.J., 2022. Biogenic and fossil carbon in sewage sludge and digester gas determined by isotope investigation. Researchgate web pages. https://www.researchgate.net/publication/367201665_Biogenic_and_fossil_carbon_in_sewage_sludge_and_digester_gas_determined_by_isotope_investigati on. (Accessed 16 June 2023). McNally, D.L., Mihelicic, J.R., Lueking, D.R., 1998. Biodegradation of three-and four-ring polycyclic aromatic hydrocarbons under aerobic and denitrifying conditions. Environ. Sci. Technol. 32 (17), 2633-2639. Mohn, J., Szidat, S., Fellner, J., Rechberger, H., Quartier, R., Buchmann, B., Emmenegger, L., 2008. Determination of biogenic and fossil CO₂ emitted

## Page 10

on exploratory data and CO2-equivalent emissions analysis. Environ. Int. 144, 106093.

