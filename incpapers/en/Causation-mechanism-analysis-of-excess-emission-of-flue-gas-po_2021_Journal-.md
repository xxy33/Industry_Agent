## Page 1

Causation mechanism analysis of excess emission of flue gas pollutants from municipal solid waste incineration power plants by employing the Fault Tree combined with Bayesian Network: A case study in Dongguan

Weiqing Huang<sup>a, *</sup>, Han Li<sup>a</sup>, Hongbo Fan<sup>a, **</sup>, Yu Qian<sup>b</sup>

<sup>a</sup> School of Environment and Civil Engineering, Dongguan University of Technology, Dongguan, Guangdong, 523808, China  
<sup>b</sup> School of Chemical Engineering, South China University of Technology, Guangzhou, Guangdong, 510640, China

A R T I C L E I N F O

Handling editor: Prof. Jiri Jaromir Klemeš

Keywords:
MSWI power plant
Flue gas
Fault tree
Bayesian network
Fuzzy set theory
Environmental risk evaluation

A B S T R A C T

As municipal solid waste incineration (MSWI) gradually became the mainstream treatment for MSW in China, some backward MSWI power plants caused severe environmental problems of excess emission of flue gas (FG) pollutants and aroused wide concern. For analyzing the causation mechanism about excess emission of FG pollutants from MSWI power plants (top event/leaf node) in China, an efficient risk evaluation framework is established in this work. Correspondingly, an exploratory classical Fault Tree and Bayesian Network model is developed for the first time for the excess emission of FG pollutants of MSWI power plants. To figure out the key risk factors associated with the occurrence of top event/leaf node, several real MSWI power plants in Dongguan, representing advanced (Plant B), general (Plant A2), and outdated (Plant A1), are taken as case studies. After the analysis, compared with Plant B, the occurrence probability of the top event/leaf node in Plant A1 and A2 is 0.81724 and 0.44720. The key risk factors are determined as: “Outdated FG treatment process \((X_4)\)”, “Complex composition of MSW \((X_1)\)”, “Incineration technology defect \((X_6)\)”, “Aging of FG treatment equipment \((X_8)\)”, “Insufficient maintenance of FG treatment equipment \((X_9)\)” and “Aging of incineration equipment \((X_7)\)”. This work may provide a novel perspective to the environmental risk evaluation for the excess emission of FG pollutants from MSWI power plants in China, which also can offer cleaner production decision support for FG pollutants reduction in the MSWI industry.

1. Introduction

In recent years, with the rapid development of the economy and urbanization in China, a huge amount of municipal solid waste (MSW) has brought tremendous pressure on the ecological environment of many cities. From 2010 to 2019, China’s GDP grew from 4.01 × 10<sup>13</sup> RMB to 9.99 × 10<sup>13</sup> RMB, with an average annual growth rate of 5.7%. Meanwhile, MSW volume increased from 1.55 × 10<sup>8</sup> tons to 2.40 × 10<sup>8</sup> tons, with an average annual growth rate of 5.2% (NBS, 2020). The growth rate of MSW in China was high-speed. Compared with conventional MSW landfill treatment that occupies a large amount of urban land, MSWI not only allows a good volume reduction effect of MSW but enables recovery energy from MSW (Kumar and Samadder, 2017). MSWI had achieved rapid development in China (Li et al., 2015b). The number of MSWI power plants increased from 104 to 389 during 2010–2019, with an annual average growth rate of 30.45%. In 2019, the harmless treatment capacity of MSWI was 3.65 × 10<sup>6</sup> tons per day, accounting for 50.7% of the total daily harmless treatment capacity (NBS, 2020). MSWI has become a key measure for Chinese cities to solve the “MSW siege” problem.

Nevertheless, MSWI also produces a series of flue gas (FG) pollutants, including NO<sub>x</sub>, SO<sub>2</sub>, HCl, CO, PM, dioxins, and heavy metals (Hg, Cd, Cr, etc.). Those pollutants cause a severe negative impact on the atmospheric environment and human health. In recent years, the excess emission of FG pollutants from MSWI power plants has aroused the wide concern of the government and the public. According to the report from the Environment Department of China, the excess emission of FG still exists in some MSWI power plants (MOEEP, 2020a). Hung et al. (2016) indicated that when the start-up temperature of the incinerator was below 850 °C, dioxins emissions would be increased. Tian et al. (2012)

* Corresponding author.  
** Corresponding author.  
E-mail addresses: huangwq@dgut.edu.cn (W. Huang), fhb@dgut.edu.cn (H. Fan).

## Page 2

showed that the average annual growth rate of NOx and PM emissions from MSWI in China reached 30% during 2003–2010. Zhou et al. (2018) further pointed out that the emission of PM, NOx, SO2, HCl, and CO increased by 21%, 169%, 113%, 157%, and 161% in 2015 compared with 2010. Air pollutants (including NOx, SO2, and PM) reduction had been taken as a significant target in China (China State Council, 2018). A relevant report showed that the FG pollutants discharged by 45 MSWI power plants exceeded the national standard 6335 times just in April 2018 (WEC, 2018). Some FG pollutants produced by backward technology cannot meet the emission standards (Wan et al., 2015). Some FG pollutants were discharged directly for profit (Xu et al., 2015). Therefore, the serious problem of excess emission of FG pollutants caused by the MSWI power plants cannot be ignored. Toxic FG not only triggered respiratory diseases in nearby residents (Wan et al., 2015), but also posed a serious risk of cancer (Zhou et al., 2018). Zheng et al. (2021) revealed that health impact is the most concerning risk for residents to accept the MSWI facilities. Based on the above-mentioned pollution situation, large-scale mass protests occurred in Beijing, Shanghai, Wuhan, and other cities in China (Song et al., 2017). At present, the excess emission of FG pollutants has become a key factor restricting the comprehensive benefits and sustainable development of MSWI power plants in China.

Due to the increasingly stricter emission regulations of FG pollutants, the serious environmental risk of FG pollution from MSWI power plants has attracted extensive attention from domestic and foreign scholars. In terms of the efficiency of FG treatment technology, Wen et al. (2018) used Life Cycle Assessment (LCA) to conduct a comprehensive evaluation and comparison of three FG treatment technologies and found that the “spray semi-dry reactor + dry decaidification reactor + activated carbon + filter bag” allows the best emission reduction effect of FG pollutants. Pozzo et al. (2017) used LCA to evaluate three different dry acid removal technologies and found that the two-stage dry acid removal technology allows a lower contribution to environmental impact. There are also some studies focused on the formation and removal mechanism of FG pollutants. Pozzo et al. (2018) discussed the reaction mechanism of Ca(OH)2 with HCl in FG under low temperature (120–180 °C) and pointed out that the low utilization rate of Ca(OH)2 was due to the formation of stable CaOHCl. Ma et al. (2019) studied the influence of oxygen concentration on the formation of FG pollutants and found that oxygen-enriched combustion can reduce the emission of SO2 and HCl, but it also promotes the production of NOx and dioxins. Ren et al. (2020) explained the “memory effect” mechanism on the emission promoting of highly toxic chlorinated aromatic hydrocarbons in the FG treatment system, and suggested that using chlorination inhibitor and clean alternating current can suppress the “memory effect”. Regarding the relationship between MSW composition and FG pollution, Li et al. (2015a) conducted a fluidized bed incineration experiment with refuse-derived fuel and found that the emission concentration of HCl increased significantly as the proportion of plastic components in the MSW increased from 35% to 45%. Li et al. (2019) found MSW classification can reduce dioxin emission after studying the relationship between MSW classification, combustion conditions, and dioxins emission.

## Page 3

However, most of the above-mentioned contributions and studies on the formation mechanism and control strategy of FG pollutants were based on complicated and professional aspects, such as chemical reaction mechanism and engineering technology principles, which may not be easily understood by the government and public. Besides, to the best of our knowledge, no study has been performed on the application of Fault Tree theory (FT) and Bayesian Network (BN) to the causation mechanism of excess emission of FG pollutants from MSWI power plants. Those theories may be good tools for risk assessment and causality analysis for the MSWI industry. In this work, based on the exploration and application of FT combined with BN theory, we intend to develop a new useful and effective model/framework to explain the causation mechanism of excess emissions of FG pollutants. By comprehensively considering the elements of equipment, technology, and management, several representative MSWI power plants in Dongguan are taken as case studies to validate the efficacy of the proposed evaluation framework/method. Some prevention and control measures are proposed after the qualitative and quantitative analysis. This work may provide a new idea and strategy for risk assessment, management, and decision-making of MSWI power plants in China.

2. Methodology

Before exploring the causation mechanism of excess emission of FG pollutants, we have successfully applied FT to the causation mechanism analysis of urban haze related to coal combustion (Huang et al., 2016a). Later, Fuzzy Fault Tree theory was employed for the haze causation system related to vehicle emission (Huang et al., 2019). Based on the previous experience, an efficient risk evaluation framework by extending the FT combined with the BN theory to figure out the causation mechanism of excess emission of FG pollutants from MSWI power plants is proposed and shown in Fig. 1.

In the proposed strategy, firstly, through the technical information collection and summary based on a large number of historical operation and management data of the MSWI power plants in China, the risk factors causing excess emission of FG pollutants are precisely identified. Then, a FT model related to the excess emission of FG pollutants is established, where the qualitative analysis of the basic risk factors is carried out. For further implementing quantitative analysis, based on a large amount of extraction and induction of technical information and data, the occurrence probabilities of basic risk factors are identified. In this step, the Fuzzy Set Theory (FST) is embedded to enhance the objectivity of the probability identification. After that, the FT model is converted to a BN model, the top, intermediate, and basic events are converted to leaf, intermediate, and root nodes. During the reasoning analysis, the bidirectional analysis function of BN is adopted to predict the prior probability of “Excess emission of FG pollutants from MSWI power plants” and diagnose the posterior probability of basic risk factors. Finally, the sensitivity analysis of BN is carried out to accurately identify the key basic risk factors that require priority prevention and control, coupling with the qualitative analysis of the FT model. After that, the prevention and control strategies are proposed for pollution reduction, cleaner production, and sustainable development of MSWI. Some necessary details of FT, FST, and BN theory in the proposed framework are depicted below.

2.1. Fault Tree theory

Fault Tree analysis (FTA) is a top-down logical inference analysis method, which is used to identify the potential causes of risk accidents and improve the safety performance for complex systems (Khakzad et al., 2011). Conciseness is one of the main advantages of FT (Huang et al., 2016b). A typical FT is a causal model diagram that connects top events, intermediate events, and basic events through the logic “AND” gate \(\bigcirc\) and “OR” gate \(\bigcap\) (Vesely et al., 2002). The “OR” gate indicated that as long as one of the lower-level events occurs, upper-level events will occur. The “AND” gate indicated that upper-level events occur only when all the lower-level events occur (Piadeh et al., 2018).

The qualitative analysis of the FT includes solving the minimum cut set (MCS) and the structure importance degree of basic events. The MCS is the minimum basic events combination that induces the top event (Makajic-Nikolic et al., 2016). When the precise probability of the basic events is not determined, we can qualitatively analyze the contribution and impact of the basic event to the top event with the structure importance degree. The approximate discriminant of structure importance degree is as follows.

\[
I_{\varphi} \left( X_i \right) = 1 - \prod_{X_i \in X_j} \left( 1 - \frac{1}{2^{N_{ij} - 1}} \right)
\]  

(1)

where \(I_{\varphi} (X_i)\) denotes the structure importance degree of the basic event \(X_i\); \(N_{ij}\) represents the number of basic events in the MCS \(K_j\) where \(X_i\) is located.

2.2. Fuzzy Set Theory

In the conventional FT and BN model, the occurrence probability of basic risk factors generally relies on a large amount of statistical data. However, some data often lack detailed records. Fuzzy Set Theory (FST) coupling expert evaluation can be adopted to estimate the occurrence probability of basic risk factors without sufficient data (Zarei et al., 2019). Triangular fuzzy number is a relatively simple and easy-understanding method in FST, which is used to overcome the ambiguity and absence of data in this work. To obtain reliable evaluation results, expert evaluation about the occurrence probability of basic risk factors can be expressed by linguistic terms instead of the precise number (Zhang et al., 2020). Referring to the relevant literature (Saaty and Ozdemir, 2003), firstly 7 linguistic terms including “Very Low (VL)”, “Low (L)”, “Fairly Low (FL)”, “Medium (M)”, “Fairly High (FH)”, “High (H)”, “Very High (VH)” are selected and transformed to the

## Page 4

triangular fuzzy number for expert evaluation. The relationship between the linguistic terms and the triangular fuzzy number is shown in Fig. 2, where \(1^*\), \(m^*\), and \(u^*\) represent the lower, the core, and the upper boundary of the triangular fuzzy number.

According to the triangular fuzzy number algorithm, the aggregation fuzzy number \(\tilde{Z}(X_i)\) is obtained by adopting the \(\alpha\)-weighted estimation method (Zhang et al., 2020) to unify the expert opinions. This method can ensure the integrity of the information conversion process (Detyniecki and Yager, 2000), as shown in Eq. (2).

\[\tilde{Z}(X_i) = \frac{\tilde{q}_{X_1} \oplus \tilde{q}_{X_2} \oplus \cdots \oplus \tilde{q}_{X_n}}{n} = (I_{X_i}, m_{X_i}, u_{X_i})\] (2)

where \(\tilde{q}_{X_n}\) is the fuzzy number of the nth expert assessing the basic event \(X_i\), \(n\) is the number of experts. Finally, the clear occurrence probability \(P(X_i)\) of basic event \(X_i\) can be determined by Eq. (3):

\[P(X_i) = \frac{1_{X_i} + 2m_{X_i} + u_{X_i}}{4}\] (3)

### 2.3. Bayesian Network theory

Similar to FT, the BN as a directed acyclic graph (DAG) can analyze the causation of accidents. With the powerful risk evaluation ability to quantify causality in complex systems (Zhang et al., 2020), BN is employed in this work. A BN is composed of node, directed edge, and conditional probability table (CPT) (Zhao et al., 2020). The node represents the variables of the system. The directed edges represent the causal relationship between nodes. The parent node is the reason for the child node, and CPT represents the influence relationship between the parent node and the child node. According to the conditional dependence and chain rule proposed by Jensen and Nielsen (2007), a joint probability distribution \(P(U)\) of a set of variables/nodes \((V_1, V_2, \ldots, V_k)\) in BN can be expressed as:

\[P(U) = P(V_1, V_2, \ldots, V_k) = \prod_{i=1}^{k} P(V_i | \pi(V_i))\] (4)

where \(\pi(V_i)\) is the parent node set of variable \(V_i\) in BN, \(i = 1, 2, \ldots, k\). \(P(V_i | \pi(V_i))\) is the conditional probability of variable \(V_i\).

Different from the quantitative analysis of FT that can only predict the occurrence probability of the top event based on empirical data, the BN can simultaneously forward predict the occurrence probability of the top event and reversely diagnose the posterior probability of the basic risk factors (Rostamabadi et al., 2020). This paper further couples the bidirectional analysis function of the BN to improve the accuracy of quantitative analysis.

The predictive reasoning is to calculate the prior probability of the unknown variable along the directed edge of the BN. The calculation method of the prior probability of the node \(V_i\) is shown in Eq. (5) (Wang et al., 2017).

\[P(V_i) = \sum_{\pi(V_i)} P(V_i | \pi(V_i)) P(\pi(V_i)) = \sum_{\pi(V_i)} P(\pi(V_i), V_i)\] (5)

where \(P(V_i)\) is the prior probability of node \(V_i\), \(P(V_i | \pi(V_i))\) is the conditional probability of node \(V_i\), \(P(\pi(V_i))\) is the probability distribution of parent node set \(\pi(V_i)\) of node \(V_i\), \(P(\pi(V_i), V_i)\) is the joint probability of \(\pi(V_i)\) and \(V_i\).

The diagnostic reasoning of BN is to update the prior probability of a variable based on actual data or given evidence (E) to make it more in line with the actual situation. The updated probability is called the posterior probability (Yazdi and Kabir, 2017). The posterior probability can reflect the accident characteristics of the target system more accurately than the prior probability, providing real-time analysis for the accident (Khakzad et al., 2011). The calculation method of the posterior probability is shown in Eq. (6) (Wang et al., 2017).

Fig. 3. Change trend in the number of different harmless treatment plants in China during 2010–2019.

Fig. 4. Change trend of the MSW treatment capacity and the proportion of different MSW harmless treatment methods in China during 2010–2019.

\[P(U | E) = \frac{P(U, E)}{P(E)} = \frac{P(U, E)}{\sum_{U} P(U, E)}\] (6)

where the \(P(U | E)\) is the posterior probability distribution of node set \(U\) under the condition of inputting evidence (E) into BN, \(P(U, E)\) is the joint probability of \(E\) and \(U\), \(P(E)\) is the probability of \(E\).

3. Case study

Before the sources tracing and risk evaluation of excess emission of FG pollutants, it is necessary to understand the technical information of MSWI and the basic situation of FG emission in China, and then to select representative and suitable plants for the case study. Dongguan has a history of operating MSWI power plants for 18 years, the relatively complete information of operation, maintenance, and cleaner production can be attained as a reference. In addition, there are considerable differences in equipment, technology, management, and FG emissions among them, which are feasible to make a comparative analysis. Based on our cleaner production audit experiences, several MSWI power plants in Dongguan are selected as the target cases.

## Page 5

Fig. 5. The 24-h average emission concentration of FG pollutants from MSWI power plants in China in 2020 compared with the emission standard of European Union (2010).

3.1. Background information about MSWI in China and Dongguan

3.1.1. Background information about MSWI in China

According to the China Statistics Yearbook (NBS, 2020), the development tendency in the number of different types of MSW harmless treatment plants and harmless treatment capacity in China is shown in Fig. 3 and Fig. 4. Compared with landfill, both the number of MSWI power plants and its proportion of harmless treatment capacity were increasing rapidly. During 2010–2019, the number of MSWI power plants was increased from 104 to 389. In 2010, MSWI only accounted for 18.81% of the total harmless treatment capacity, while the data was up to 50.7% in 2019 (NBS, 2020). It made MSWI become the mainstream method of MSW harmless treatment in China.

However, the explosive increase in the scale of MSWI can lead to explosive emission of FG pollutants (Zhou et al., 2018). According to Qingyue Open Environmental Data Center (QOEDC, 2021), the 24-h average emission concentration of FG pollutants from MSWI power plants in China in 2020 is shown in Fig. 5. The emission standard of the European Union in 2010 (Makarichi et al., 2018) is exhibited for the comparison, which is more advanced than the emission standard of China at the current stage. There are obvious significant differences in the emission level of FG pollutants in different MSWI power plants in China. Taking NO\(_x\) as an example, the minimum emission concentration of NO\(_x\) in some advanced plants can be lower as 19.81 mg/m\(^3\), while the national average emission concentration of NO\(_x\) is 146.35 mg/m\(^3\), and the maximum emission concentration is 218.8 mg/m\(^3\), which exceeds the emission standard of EU (2010). The maximum value of NO\(_x\) was 18 times the minimum value. The maximum emission concentration of CO is even 1296.80 times the minimum. (QOEDC, 2021) In conclusion, compared with the advanced MSWI power plants in China, some plants have the risk of excess emission of FG pollutants, which need to upgrade the potential for emission reduction.

Fig. 6. The annual average emission concentration of FG pollutants of the selected MSWI power plants.

## Page 6

3.1.2. Background information and the selected plants about MSWI in Dongguan

According to the Dongguan Statistics Yearbook, the GDP of Dongguan in 2019 was \(9.48 \times 10^{11}\) RMB, and the permanent population reached \(8.65 \times 10^{6}\) (DSB, 2020). The rapid economic development and the increasing population caused the sharp increase of MSW. In 2019, five MSWI power plants were running in Dongguan, and the output of MSW in Dongguan reached \(4.49 \times 10^{6}\) tons, ranking the ninth of major and medium cities in China (MOEEP, 2020b). In addition, as a manufacturing center in China, the huge amount of MSW in Dongguan is mixed with some industrial solid waste. According to the data from our cleaner production audit project in Dongguan and the Report of Qingyue Open Environmental Data Center (QOEDC, 2021), two MSWI power plants (Plant B and Plant A) in Dongguan are selected as the illustrated cases, and the annual FG emission information of the selected plants of them is shown in Fig. 6.

Plant B started operation in 2017. According to the statistics data in 2020 (QOEDC, 2021), the emission concentration of FG pollutants from Plant B was much lower than the average value of Guangdong province and China. In China, the emission standard and the level of MSWI power plants were updated very fast in some big cities. We hope the selected plants can respectively represent outdated, general, and advanced technology and operation level of MSWI power plants. Plant A1 and Plant A2 represent the different operating periods of Plant A with different operation technologies before and after the release of the MSWI emission standard of China (2014). Plant A1 operated from 2005 to 2014 as the first project. After that, the technology was updated deeply by a renovation project. And we use Plant A2 to represent it after the new running in 2015. Compared with Plant B, Plant A has a serious risk of excess emission of FG pollutants, with a large space for emission reduction. Until now, there are still some MSWI power plants in China similar to Plant A. Those were constructed earlier with relatively

## Page 7

outdated equipment and backward technology. Plant A1, Plant A2, and Plant B can represent outdated, general, and advanced MSWI power plants. Therefore, this paper takes Plant B as the benchmark plant and Plant A as the target analysis object to comprehensively analyze and explore the causation mechanism of excess emissions of FG pollutants from the technology, equipment and management. And finally, provide theoretical support for other MSWI power plants in China to promote emission reduction of FG pollutants.

The technology information detail including incineration and FG treatment process of Plant A and Plant B in Dongguan is shown in Fig. 7. The incineration technology of Plant A1 was based on the circulating fluidized bed incinerator with coal mixed. The FG treatment process consists of spray semi-dry reactor + activated carbon + bag filter. For Plant A2, the new incineration technique is based on the reverse thrust mechanical grate incinerator, and the FG treatment process is SNCR (selective non-catalytic reduction) + spray semi-dry reactor + activated carbon + bag filter. Plant B utilizes the “Multi-stage reciprocating push + flip mechanical grate incinerator” for MSW incineration. The FG treatment process consists of SNCR + PNCR (polymer non-catalytic reduction) + spray semi-dry reactor + dry deacidification reactor + activated carbon + bag filter. More detailed descriptions are discussed in Table S3 of the appendix section.

3.2. Build the “Excess emission of FG from MSWI power plants” Fault Tree model

According to the above-mentioned information in section 3.1, an original FT model for the causation mechanism of excess emission of FG pollutants from MSWI power plants (top event (T)) is established, as shown in Fig. 8. Through the deep understanding of the equipment, technology, and management, the risk factors that lead to the top event are finally identified by the deductive method and the logical relationship of logic gates.

In the established FT model, the top event of “Excess emission of FG pollutants from MSWI power plants (T)” can be caused by the intermediate events of “Insufficient MSW incineration (M₁)”, “Direct FG emission (M₂)”, or “Defect in FG treatment (M₃)”. The “Insufficient MSW incineration (M₁)” is caused by “Complex composition of MSW (X₁)” and “Bad operating condition of the incinerator (M₄)”. The MSW composition in Dongguan is complex, where the MSW classification is just in the beginning. The intermediate event “Bad operating condition of the incinerator (M₄)” can be caused by “Parameter control defect of the incineration process (X₅)” related to the principle of “3T + E” (the FG temperature should be above 850 °C, the residence time should be longer than 2 s, and sufficient gas-solid turbulence and excess air should be maintained), “Incineration technology defect (X₆)” or “Aging of incineration equipment (X₇)”. China’s MSW contains more moisture and low calorific value. The mechanical grate incinerator is more adaptable to the uneven MSW with a different humidity than the fluidized bed incinerator (Makarichi et al., 2018). So, appropriate incineration technology should be adopted to avoid the risk factor of X₆.

The intermediate event “Direct FG emission (M₂)” can be caused by “Without operating FG pollutant treatment equipment (X₂)” and “Non-strict monitoring of MSWI online monitoring (X₃)”, which is generally related to the interests driving and management defect.

The intermediate event “Defect in FG treatment (M₃)” can be caused

## Page 8

Table 1 Expert's judgment of the occurrence/prior probability of basic events of Plant A1.

| Basic event | Experts' judgment | Aggregation fuzzy number | Defuzzication (Prior probability) |
|-------------|-------------------|---------------------------|-----------------------------------|
|             | E1 | E2 | E3 | E4 |
| Complex composition of MSW (X1) | M | M | FH | M |
| Without operating FG treatment equipment (X2) | VL | FL | M | L |
| Non-strict supervision on online monitoring (X3) | VL | FL | L | M |
| Outdated FG treatment process (X4) | M | FH | M | FH |
| Parameter control defect of the incineration process (X5) | FL | L | FL | M |
| Incineration technology defect (X6) | FL | M | FH | M |
| Aging of incineration equipment (X7) | FL | L | FL | M |
| Aging of FG treatment equipment (X8) | FL | L | FL | M |
| Inadequate maintenance of FG treatment equipment (X9) | FL | L | FL | L |
| Using inferior FG treatment raw materials (X10) | FL | L | FL | L |
| Lack of strict supervision during the use (X11) | FL | L | FL | L |

by "Defect in FG treatment equipment (M5)", "Outdated FG treatment process (X4)" or "Defect in raw materials for FG treatment (M6)", which can further cause top even (T) to occur. "Aging of FG treatment equipment (X8)" and "Inadequate maintenance of FG treatment equipment (X9)" can cause the "Defect in FG treatment equipment (M5)" to occur. MSWI power plants usually need to purchase denitrifiers, activated carbon, calcium hydroxide, filter bags, and other FG treatment raw materials, the use of inferior FG treatment raw materials (X10), and the lack of strict supervision on the use of raw materials (X11) will directly lead to the occurrence of "Defect in raw materials for FG treatment (M6)". A related report (EPIA, 2018) pointed out that some MSWI plants cut corners on FG processing raw materials to reduce operating costs.

3.3. Simplify the FT model and carry on the qualitative analysis

The qualitative analysis of the FT can be used for the comparison of BN analysis in the next section. Use Boolean algebra to simplify the FT, 7 MCSs are obtained: \( K_1 = \{X_1, X_5\} \); \( K_2 = \{X_1, X_6\} \); \( K_3 = \{X_1, X_7\} \); \( K_4 = \{X_2, X_3\} \); \( K_5 = \{X_8, X_9\} \); \( K_6 = \{X_4\} \); \( K_7 = \{X_{10}, X_{11}\} \).

According to Eq. (1), the order of the structure importance degree of \( X_1 \sim X_{11} \) is identified as: \( I_4 (X_4) > I_4 (X_1) > I_4 (X_2) = I_4 (X_3) = I_4 (X_5) = I_4 (X_6) = I_4 (X_7) = I_4 (X_8) = I_4 (X_9) = I_4 (X_{10}) = I_4 (X_{11}) \). It is obvious that the "Outdated FG treatment process (X4)" and "Complex composition of MSW (X1)" have a greater contribution to the top event (T). Therefore, it is a priority to take control measures for \( X_4 \) and \( X_1 \) to avoid the occurrence of the top event.

Table 2 Expert's judgment of the occurrence/prior probability of basic events of Plant A2.

| Basic event | Experts' judgment | Aggregation fuzzy number | Defuzzication (Prior probability) |
|-------------|-------------------|---------------------------|-----------------------------------|
|             | E1 | E2 | E3 | E4 |
| Complex composition of MSW (X1) | L | FL | L | M |
| Without operating FG treatment equipment (X2) | L | VL | FL | L |
| Non-strict supervision on online monitoring (X3) | L | VL | FL | L |
| Outdated FG treatment process (X4) | L | FL | L | M |
| Parameter control defect of the incineration process (X5) | L | FL | L | FL |
| Incineration technology defect (X6) | L | FL | L | FL |
| Aging of incineration equipment (X7) | L | FL | L | FL |
| Aging of FG treatment equipment (X8) | L | FL | L | FL |
| Inadequate maintenance of FG treatment equipment (X9) | L | VL | FL | L |
| Using inferior FG treatment raw materials (X10) | L | VL | FL | VL |
| Lack of strict supervision during the use (X11) | L | VL | FL | VL |

3.4. Data extraction for quantitative analysis of the causation system

To carry out quantitative risk evaluation of the causation system of "Excess emission of FG pollutants from MSWI power plants", it is necessary to determine the occurrence probability of the basic events of the FT. As mentioned above, Plant A1, Plant A2, and Plant B can represent outdated, general, and advanced MSWI power plants in China. This work takes Plant B as the benchmark plant and Plant A as the target analysis object. Based on the operation and management historical data and other relevant statistical information of MSWI power plants in Dongguan, especially the information of Plant A and Plant B from our cleaner production audit project, several experts in chemical engineering, cleaner production, MSW treatment and management are invited to evaluate the occurrence probability of basic events. The experts' final judgment information for Plant A1 and Plant A2 is shown in the 2nd column of Table 1 and Table 2. It's necessary to note that the occurrence probability of a basic event refers to the value on an average day of the target plant.

3.5. Convert the FT into BN model for further quantitative analysis

For improving the accuracy of quantitative risk assessment, the "Excess emission of FG pollutants from MSWI power plants" Fault Tree is converted into Bayesian Network for further quantitative analysis. According to the transformation principles proposed by Khakzad et al. (2011), a BN model of "Excess emission of FG pollutants from MSWI power plants" is obtained, as shown in Fig. 9.

## Page 9

For improving the understanding of the transformation and relevant calculation, an example of CPT corresponding to FT logic gates is shown in Fig. 10, where “occurrence” is defined as “yes” and “no occurrence” is defined as “no”.

4. Results and discussions

4.1. Reasoning analysis of the BN model

As mentioned in the above section, BN can perform predictive reasoning and diagnostic reasoning at the same time (Rostamabadi et al., 2020). Based on Eq. (5), the occurrence probability of the leaf node (T) can be calculated as Eq. (7).

\[
P(T = yes) = \sum_{\pi(T)} P(T = yes | \pi(T)) P(\pi(T)) = \sum_{\pi(T)} P(\pi(T), Y = yes) \tag{7}
\]

According to Eq. (7) and the CPT, the occurrence probability of the leaf node “Excess emission of FG pollutants (T)” from Plant A1 is calculated as P (T = yes) = 0.81724. Compared with the benchmark Plant B, the risk of “Excess emission of FG pollutants (T)” from Plant A1 is quite high. Similarly, the occurrence probability of the leaf node “Excess emission of FG pollutants (T)” from Plant A2 is calculated as P (T = yes) = 0.44720, which also has some disadvantages comparing with benchmark Plant B.

The occurrence of an accident is one of the main types of evidence (E) (Zarei et al., 2017). According to Eq. (6), when the leaf node “Excess emission of FG pollutants (T)” from Plant A1 or Plant A2 occurs (T = yes), the occurrence probability (posterior probability) of root nodes \(X_i\) can be calculated by inputting this evidence into BN, as shown in Eq. (8).

\[
P(X_i = yes | T = yes) = \frac{P(T = yes, X_i = yes)}{P(T = yes)} \tag{8}
\]

The calculation results of the posterior probability for Plant A1 and Plant A2 are shown in the 2nd and the 5th column of Table 3. Fig. 11 and Fig. 12 intuitively reveal the change and comparison of the prior and posterior probability of root nodes.

Taking Plant A1 as an example, when the leaf node event occurs, the occurrence probability of the “Outdated FG treatment process (X4)” increases from 0.6 to 0.73772, and that of “Complex composition of MSW (X1)” increases from 0.55 to 0.62703. But for Plant A2, the occurrence

## Page 10

Table 3 Quantitative risk evaluation results about Plant A1 and Plant A2.

| Basic event/Root node | Plant A1 | Plant A2 |
|-----------------------|----------|----------|
|                       | Posterior probability | \(I_{BRW}\) | \(I_{BIM}\) | \(I_{BRW}\) |
| \(X_1\)              | 0.62703   | 0.25313   | 0.13922   | 0.39975   | 0.31706   | 0.08323   |
| \(X_2\)              | 0.24796   | 0.04699   | 0.01116   | 0.16608   | 0.08114   | 0.01166   |
| \(X_3\)              | 0.24796   | 0.04699   | 0.01116   | 0.16608   | 0.08114   | 0.01166   |
| \(X_4\)              | 0.73772   | 0.46671   | 0.28002   | 0.68482   | 0.79683   | 0.24403   |
| \(X_5\)              | 0.32132   | 0.05770   | 0.01767   | 0.25229   | 0.10632   | 0.02259   |
| \(X_6\)              | 0.52461   | 0.08005   | 0.04003   | 0.17067   | 0.09779   | 0.01406   |
| \(X_7\)              | 0.37378   | 0.06218   | 0.02215   | 0.30423   | 0.11258   | 0.02885   |
| \(X_8\)              | 0.32310   | 0.06451   | 0.01976   | 0.26424   | 0.13827   | 0.02938   |
| \(X_9\)              | 0.32920   | 0.06322   | 0.01976   | 0.28760   | 0.12371   | 0.02938   |
| \(X_{10}\)            | 0.22105   | 0.04155   | 0.00883   | 0.13433   | 0.06658   | 0.00791   |
| \(X_{11}\)            | 0.22105   | 0.04155   | 0.00883   | 0.13433   | 0.06658   | 0.00791   |

probability of the “Outdated FG treatment process \((X_4)\)” increases from 0.30625 to 0.68482, and that of “Complex composition of MSW \((X_1)\)” increases from 0.2625 to 0.39975. Among the 11 root nodes, root nodes \(X_4\) and \(X_1\) have the largest change for both Plant A1 and Plant A2. Therefore, when excess emission of FG pollutants occurs, priority should be given to improving the FG treatment process and controlling the composition of the MSW into the furnace for those plants.

4.2. Sensitivity analysis of the BN model

Birnbaum Importance Measure (BIM) and Risk Reduction Worth (RRW) (Yazdi and Kabir, 2017) are quantitative indicators for sensitivity analysis to reveal the contribution and influence of the root node to the leaf node.

Birnbaum Importance Measure (BIM) represents the difference between the occurrence probability of the leaf node based on the condition of a root node in the two states of “yes” and “no”. The calculation formula is as follows.

\[
I_{BIM}(X_i) = P(T = yes|X_i = yes) - P(T = yes|X_i = no)
\]

(9)

where \(I_{BIM}(X_i)\) is the Birnbaum Importance Measure of the root node \(X_i\), \(P(T = yes|X_i = yes)\) is the occurrence probability of the leaf node (T) when \(X_i\) is in the “yes” state, and \(P(T = yes|X_i = no)\) is the occurrence probability of the leaf node (T) when \(X_i\) is in the “no” state. The larger the \(I_{BIM}(X_i)\) is, the greater the contribution of the root node \(X_i\) to the leaf node is.

Risk Reduction Worth (RRW) indicates the reduction degree of the occurrence probability of a leaf node when a root node is in the “no” state. The calculation formula is as follows.

\[
I_{RRW}(X_i) = P(T = yes) - P(T = yes|X_i = no)
\]

(10)

where \(I_{RRW}(X_i)\) is the Risk Reduction Worth of the root node \(X_i\), \(P(T = yes)\) is the occurrence probability of the leaf node (T). The larger the \(I_{RRW}(X_i)\) is, the greater the contribution of the root node \(X_i\) to the leaf node is.

The BIM and RRW of the 11 root nodes calculated by Eq. (9) and Eq. (10) for Plant A1 and Plant A2 are shown in Table 3. The rank of the BIM and RRW of the basic risk factors in the causation system of “Excess emission of FG pollutants (T)” from Plant A1 are as follows:

## Page 11

Fig. 11. Priori and posteriori probability of the root nodes in Plant A1.

Fig. 12. Priori and posteriori probability of the root nodes in Plant A2.

\[
\begin{align*}
I_{BIM}(X_4) &> I_{BIM}(X_1) > I_{BIM}(X_6) > I_{BIM}(X_8) > I_{BIM}(X_9) > I_{BIM}(X_7) > \\
I_{BIM}(X_5) &> I_{BIM}(X_2) = I_{BIM}(X_3) > I_{BIM}(X_{10}) = I_{BIM}(X_{11})
\end{align*}
\]

\[
I_{RRW}(X_4) > I_{RRW}(X_1) > I_{RRW}(X_6) > I_{RRW}(X_7) > I_{RRW}(X_8) = I_{RRW}(X_9) > \\
I_{RRW}(X_5) > I_{RRW}(X_2) = I_{RRW}(X_3) > I_{RRW}(X_{10}) = I_{RRW}(X_{11})
\]

The rank of the BIM and RRW of the basic risk factors in the causation system of “Excess emission of FG pollutants (T)” from Plant A2 are as follows.

\[
I_{BIM}(X_4) > I_{BIM}(X_1) > I_{BIM}(X_8) > I_{BIM}(X_9) > I_{BIM}(X_7) > I_{BIM}(X_5) > \\
I_{BIM}(X_6) > I_{BIM}(X_2) = I_{BIM}(X_3) > I_{BIM}(X_{10}) = I_{BIM}(X_{11})
\]

\[
I_{RRW}(X_4) > I_{RRW}(X_1) > I_{RRW}(X_6) = I_{RRW}(X_7) > I_{RRW}(X_8) = I_{RRW}(X_9) > \\
I_{RRW}(X_5) > I_{RRW}(X_2) = I_{RRW}(X_3) > I_{RRW}(X_{10}) = I_{RRW}(X_{11})
\]

4.3. Discussions

According to the comprehensive qualitative and quantitative analysis results, the “Outdated FG treatment process (X₄)” and “Complex composition of MSW (X₁)” have the greatest impact on “Excess emission of FG pollutants (T)” for both Plant A1 and Plant A2. Compared with the benchmark Plant B, Plant A1 did not adopt the SNCR + PNCR denitrification and dry decaification process, and the FG treatment technology was quite backward. Plant A2 did not use PNCR for denitrification and the dry decaification process, and the FG treatment technology of Plant A2 is relatively backward. In addition, it can be further pointed out that “Incineraton technology defect (X₆)” shows more impact on the top event of Plant A1 than Plant A2. The reason is Plant A1 used the fluidized bed incinerator, whereas Plant A2 used the mechanical grate incinerator similar to benchmark Plant B. “Aging of FG treatment equipment (X₈)”, “Inadequate maintenance of FG treatment equipment (X₉)” and “Aging of incineration equipment (X₇)” also have an obvious negative influence on the top event for both Plant A1 and Plant A2. However, the impact degree and rank is different due to the different situation of Plant A1 and Plant A2, such as the running time and management level. The analysis results also reveal that the excess emission

## Page 12

Table 4 Prevention/cleaner production strategies for excess emission of FG pollutants.

| Key risk factors | Prevention/cleaner production strategies |
|-----------------|----------------------------------------|
| Outdated FG treatment process (X4) | Conduct continuous cleaner production, introduce or develop advanced processes with higher FG treatment efficiency, such as adding PNCR and SCR(selective catalytic reduction). Improve the process control of MSWI, such as FG recirculation combustion (Shi et al., 2018). |
| Complex composition of MSW (X1) | Improve the MSW classification system to prevent harmful components from entering the incinerator. Reduce food waste enter the incinerator for increasing the incineration calorific value of the waste in the furnace. |
| Incineration technology defect (X6) | Replace the fluidized bed incinerator gradually with the mechanical grate incinerator. |
| Aging of FG treatment equipment (X8), Inadequate maintenance of FG treatment equipment (X9), Aging of incineration equipment (X7) | Strengthen the maintenance of FG treatment equipment and incinerator equipment. Regularly clean and replace parts, pay attention to the corrosion, scaling, and damage. Update the equipment at the appropriate time. Improve the vocational skills of factory technicians for standard operation and management. |

risk of FG pollutants of Plant A1 is higher than Plant A2. MSWI technology and management of those plants need to be updated and improved to catch up with advanced plants such as the benchmark Plant B.

In response to the above-mentioned basic risk factors, which have a significant contribution to the excess emission of FG pollutants, some prevention/cleaner production strategies can be proposed based on the analysis results, as shown in Table 4.

For the risk prevention and control of the excess emission of FG pollutants from MSWI power plants, the Chinese government has partially issued a series of strict policies. The National Development and Reform Commission of China has announced a cleaner production indicator system for the MSWI industry since 2016 (NDRC, 2016). It emphasized that the FG treatment process should be advanced and reliable, and the FG pollutant emission level that meets the national and local standards only rated as the lowest level. China State Council issued a strict policy to promote MSW classification in 2020, and hazardous waste should be classified and collected (China State Council, 2020a). The development of MSW classification, in the long run, can reduce pollutants from the source (the precursor substances of synthetic FG pollutants) (Li et al., 2019). The Ministry of Ecology and Environment Protection in China required that newly-built incinerators should be adapted to waste characteristics (MOEEP, 2020c). Fluidized bed incinerators in China are not sufficiently stable and lack efficiency in actual operation. For example, fluidized bed incinerators are highly sensitive to the calorific value and homogeneity of waste components, which is more difficult to operate and easily causes excess emission of FG pollutants (Makarichi et al., 2018). For the newly-built incinerator, the mechanical grate incinerator may be a better choice in China. The Ministry of Housing and Urban-Rural Development of China has announced a requirement for the equipment operation and maintenance of MSWI power plants to reduce the risk of equipment aging and failure (MOHURD, 2017). China State Council has also required a comprehensive investigation of the technology, management, and operation of MSWI power plants to ensure stable FG pollutants emission (China State Council, 2020b). These measures and guidance proposed by the government are consistent with the risk assessment results of this work.

The operating costs and benefits of MSWI enterprises and the environmental awareness of the personnel and public will also bring obstacles to these prevention and control measures, which require further planning and guidance from the government.

5. Conclusions

To solve the new environmental problem of excess emission of FG pollutants from MSWI power plants in China, this work takes several real MSWI power plants in Dongguan as case studies. For the first time, a FT coupled with BN model for the causation mechanism of excess emission of FG pollutants from MSWI is developed. The risk factors in the causation system model were identified by comprehensively considering the technology, equipment, and management of MSWI power plants. Those key risk factors and the analysis results are consistent with the cleaner production guidelines issued by the authoritative government department for MSWI power plants (NDRC, 2016). The proposed framework/method in this work may provide an interesting and reliable perspective for environmental risk evaluation and cleaner production decision support for the MSWI industry.

The analysis results show that some key risk factors including "Outdated FG treatment process (X4)", "Complex composition of MSW (X1)", "Incineration technology defect (X6)", "Aging of FG treatment equipment (X9)", "Inadequate maintenance of FG treatment equipment (X9)" and "Aging of incineration equipment (X7) have a greater impact on the top event/leaf node of "Excess emission of FG pollutants from MSWI power plant(T)". Compared with the benchmark Plant B, the occurrence probability of excess emission of FG pollutants from MSWI power Plant A1 and Plant A2 of Dongguan is 0.81724 and 0.44720. Those MSWI power plants that constructed earlier with relatively outdated equipment and backward technology, should be eliminated or introduced advanced technology. Some general MSWI power plants similar to Plant A2 also have to improve the incineration and FG treatment efficiency to catch up with the level of advanced plants. As mentioned in section 4, these results are consistent with the government's policies about cleaner production and sustainable development of MSWI. In addition, other risk factors also cannot be ignored as well.

However, this work also has some shortcomings. Since it's hard to obtain accurate statistical data, relying on experts' subjective experience to obtain the occurrence probability of basic risk factors limits this work to carry out the precise quantitative analysis. Through the application of FST, the effectiveness of quantitative analysis is improved as possible. The self-monitoring information big data platform for MSWI power plants has been established in China in 2020 (MOEEP, 2020d). In the future, for precise quantitative analysis, some mathematical models for extracting big data can be developed to obtain the occurrence probability of basic risk factors. In addition, the proposed theoretical framework may be further applied to the risk assessment of biomass utilization or fossil energy consumption in different Chinese cities. MSWI has become the mainstream treatment for municipal solid waste in many countries (Cudjoe and Acquah, 2021), the findings of this study may also be further applied to other countries that used similar MSWI technologies.

CRediT authorship contribution statement

Weiqing Huang: Conceptualization, Methodology, Writing – original draft, Writing – review & editing, Funding acquisition, Project administration. Han Li: Investigation, Data curation, Methodology, Writing – original draft. Hongbo Fan: Resources, Funding acquisition, Supervision. Yu Qian: Validation, Project administration, Supervision.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Page 13

This work was supported by the National Natural Science Foundation of China (Nos. 21706029, 21736004), the Innovation Project of Guangdong Graduate Education (No. 2021JGXM106) and the Research Fund Program of Guangdong Provincial Key Lab of Green Chemical Product Technology (GC201817).Appendix A. Supplementary dataSupplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2021.129533.ReferencesChina State Council, 2018. Three-year action plan to win the blue sky defense war. http://www.gov.cn/zhengce/content/2018-07/03/content_5303158. htm. (Accessed 20 March 2021).China State Council, 2020a. Several opinions on further promoting the MSW classification. http://www.gov.cn/index.htm. (Accessed 17 September 2021).China State Council, 2020b. Implementation plan for the strengths and weaknesses of MSW classification and treatment facilities to make up for the shortcomings. http://www.gov.cn/index.htm. (Accessed 17 September 2021).Cudjoe, D., Acquah, P.M., 2021. Environmental impact analysis of municipal solid waste incineration in African countries. Chemosphere 265, 129186. https://doi.org/10.1016/j.chemosphere.2020.129186. Detyniecki, M., Yager, R.R., 2000. Ranking fuzzy numbers using α-weighted valuations. Int. J. Uncertain. Fuzziness Knowledge-Based Syst. 573-591. https://doi.org/10.1142/S021848850000040X, 08(05).DSB (Dongguan Statistics Bureau), 2020. Dongguan statistical Yearbook 2020. http://tjj.dg.gov.cn/tjnj/index.html. (Accessed 26 March 2021).EPIA (Environmental Protection Industry Association of China), 2018. Investigation report on the construction, operation and management of China's municipal solid waste incineration power plants. https://www.cenews.com.cn/pollution_ctr/xykp/201802/t20180222_866472. html. (Accessed 20 March 2021).Huang, W., Fan, H., Qian, Y., 2019. Modeling and efficient quantified risk assessment of haze causation system in China related to vehicle emissions with uncertainty consideration. Sci. Total Environ. 668, 74-83. https://doi.org/10.1016/j.scitotenv.2019.03.019. Huang, W., Fan, H., Qiu, Y., Cheng, Z., Qian, Y., 2016a. Application of fault tree approach for the causation mechanism of urban haze in Beijing-Considering the risk events related with exhausts of coal combustion. Sci. Total Environ. 544, 1128-1135. https://doi.org/10.1016/j.scitotenv.2015.10.009. Huang, W., Fan, H., Qiu, Y., Cheng, Z., Xu, P., Qian, Y., 2016b. Causation mechanism analysis for haze pollution related to vehicle emission in Guangzhou, China by employing the fault tree approach. Chemosphere 151, 9-16. https://doi.org/10.1016/j.chemosphere.2016.02.024. Hung, P., Chang, S., Buekens, A., Chang, M., 2016. Continuous sampling of MSWI dioxins. Chemosphere 145, 119-124. https://doi.org/10.1016/j.chemosphere.2015.11.111. Jensen, F., Nielsen, T., 2007. Bayesian networks and decision graphs. https://doi.org/10.1007/978-0-387-68282-2. Khakzad, N., Khan, F., Amyotte, P., 2011. Safety analysis in process facilities: comparison of fault tree and Bayesian network approaches. Reliab. Eng. Syst. Saf. 96 (8), 925-932. https://doi.org/10.1016/j.ress.2011.03.012. Kumar, A., Samadder, S.R., 2017. A review on technological options of waste to energy for effective management of municipal solid waste. Waste Manag. 69, 407-422. https://doi.org/10.1016/j.wasman.2017.08.046. Li, X., Ma, Y., Zhang, M., Zhan, M., Wang, P., Lin, X., Chen, T., Lu, S., Yan, J., 2019. Study on the relationship between waste classification, combustion condition and dioxin emission from waste incineration. Waste Dispos. Sustain. Energy 1 (2), 91-98. https://doi.org/10.1007/s42768-019-00009-9. Li, Y., Wang, H., Jiang, L., Zhang, W., Li, R., Chi, Y., 2015a. HCl and PCDD/Fs emission characteristics from incineration of source-classified combustible solid waste in fluidized bed. RSC Adv. 5 (83), 67866-67873. https://doi.org/10.1039/C5RA08722H. Li, Y., Zhao, X., Li, Y., Li, X., 2015b. Waste incineration industry and development policies in China. Waste Manag. 46, 234-241. https://doi.org/10.1016/j.wasman.2015.08.008. Ma, C., B, Li, Chen, D., Wenga, T., Ma, W., Lin, F., Chen, G., 2019. An investigation of an oxygen-enriched combustion of municipal solid waste on flue gas emission and combustion performance at a 8 MWh waste-to-energy plant. Waste Manag. 96, 47-56. https://doi.org/10.1016/j.wasman.2019.07.017. Makajic-Nikolic, D., Petrovic, N., Belic, A., Rokvic, M., Radakovic, J.A., Tubic, V., 2016. The fault tree analysis of infectious medical waste management. J. Clean. Prod. 113, 365-373. https://doi.org/10.1016/j.jclepro.2015.11.022. Makarichi, L., Jutidamrongphan, W., Techato, K., 2018. The evolution of waste-to-energy incineration: a review. Renew. Sustain. Energy Rev. 91, 812-821. https://doi.org/10.1016/j.rser.2018.04.088. MOEEP (Ministry of Ecology and Environment Protection of China), 2020a. List of punishments for environmental violations of domestic waste incineration power plants. https://www.mee.gov.cn/ywgzz/sthjzf/. (Accessed 13 April 2021).MOEEP (Ministry of Ecology and Environment Protection of China), 2020b. 2020 annual report on the prevention and control of environmental pollution by solid waste in China's large and medium cities. https://www.mee.gov.cn/hjzl/sthjzk/gftwwfrz/. (Accessed 26 March 2021).MOEEP (Ministry of Ecology and Environment Protection of China), 2020c. Environmental access conditions for MSWI power plant construction projects (for trial implementation). https://www.mee.gov.cn/. (Accessed 23 September 2021).MOEEP (Ministry of Ecology and Environment Protection of China), 2020d. A self-monitoring information big data platform for MSWI power plants. https://ljgk.envsc.cn/. (Accessed 23 September 2021).MOHURD (Ministry of Housing and Urban-Rural Development of China), 2017. Technical standard for operation maintenance and safety of municipal solid waste incineration plants. http://www.mohurd.gov.cn/wjfb/201801/t20180105_234707.html. (Accessed 20 March 2021).NBS (National Bureau of Statistics of China), 2020. China statistical Yearbook. http://www.stats.gov.cn/tjsj/ndsj/. (Accessed 20 March 2021).NDRC (National Development and Reform Commission of China), 2016. Cleaner production indicator system for the MSWI industry (draft for comments). https://www.ndrc.gov.cn/. (Accessed 17 September 2021).Piadeh, F., Ahmadi, M., Behzadian, K., 2018. Reliability assessment for hybrid systems of advanced treatment units of industrial wastewater reuse using combined event tree and fuzzy fault tree analyses. J. Clean. Prod. 201, 958-973. https://doi.org/10.1016/j.jclepro.2018.08.052. Pozzo, A.D., Guglielmi, D., Antonioni, G., Tugnoli, A., 2017. Sustainability analysis of dry treatment technologies for acid gas removal in waste-to-energy plants. J. Clean. Prod. 162, 1061-1074. https://doi.org/10.1016/j.jclepro.2017.05.203. Pozzo, A.D., Moricone, R., Antonioni, G., Tugnoli, A., Cozzani, V., 2018. Hydrogen chloride removal from

## Page 14

Zhao, X., Peng, B., Elahi, E., Zheng, C., Wan, A., 2020. Optimization of Chinese coal-fired power plants for cleaner production using Bayesian network. J. Clean. Prod. 273, 122837. https://doi.org/10.1016/j.jclepro.2020.122837. Zheng, J., Yu, L., Ma, G., Mi, H., Jiao, Y., 2021. Residents' acceptance towards waste-to-energy facilities: formation, diffusion and policy implications. J. Clean. Prod. 287, 125560. https://doi.org/10.1016/j.jclepro.2020.125560.

