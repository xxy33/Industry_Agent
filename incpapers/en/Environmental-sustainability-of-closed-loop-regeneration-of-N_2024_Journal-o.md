## Page 1

Environmental sustainability of closed-loop regeneration of NaHCO₃ in CO₂ utilization-driven desulfurization ash: From the perspective of integrated hybrid life cycle assessment

Qing Zhang a, Luying Xiao a, Hao Zhang a, Yao Wang b, c, *, Yang Yue d, Jia Zhang a, Guangren Qian a, *

a SHU Center of Green Urban Mining & Industry Ecology, School of Environmental and Chemical Engineering, Shanghai University, 381 Nanchun Road, 200444, Shanghai, China
b Department of Environment and Architecture, University of Shanghai for Science and Technology, 516 Jungong Road, 200093, Shanghai, China
c Shanghai Non-carbon Energy Conversion and Utilization Institute, Shanghai, 200240, China
d The Materials Genome Institute (MGI) of Shanghai University, Shanghai University, 333 Nanchun Road, 200444, Shanghai, China

A R T I C L E I N F O

Handling Editor: Mingzhou Jin

Keywords:
Desulfurization ash reuse
CO₂ utilization
Integrated hybrid life cycle assessment
Closed-loop
Coking plant

ABSTRACT

The closed-loop regeneration of NaHCO₃ by treating sodium-based desulfurization ash (SDA) using CO₂ in flue gas and ammonia by-products demonstrates an attractive perspective of low-cost sodium-based dry desulfurization (SDD) application. To push generation reuse of desulfurization ash into more practices, taking the application in coking plants as a case, this study first compares the environmental and economic performance of four scenarios of flue gas desulfurization (FGD) and desulfurization ash disposal by integrated hybrid life cycle assessment (IHLCA) with life cycle costing. Compared with process-based LCA, IHLCA captures more environmental impacts through the economic input-output (EIO) system, especially 36.40–67.89% of terrestrial ecotoxicity comes from the EIO system. Based on evaluation results of four scenarios, among the ten environmental impact categories (excluding photochemical oxidation), the SDD scenario with NaHCO₃ regeneration by CO₂ and ammonia (S2) is not only the most environmentally friendly route, but also has the lowest total hourly operating cost. These are mainly due to the offsetting effect of by-products replacing traditional chemicals on the total impact and avoiding landfill and raw material transportation. Furthermore, sensitivity analysis also shows that when technical parameters change, the environmental and economic performance of S2 still remains the best, except for the case when the NaHCO₃ regeneration rate is 60%. The findings will be valuable for the selection and optimization of FGD in coking plants, incineration plants, and others.

1. Introduction

Sodium-based dry desulfurization (SDD) is a new type of industrial kiln flue gas desulfurization (FGD) technology that uses sodium bicarbonate (NaHCO₃) as a desulfurizer to remove sulfur dioxide (SO₂) from high-temperature flue gas (Zhang et al., 2023). SDD has been widely adopted in Europe and the United States (Kalisz et al., 2023), mainly for flue gas treatment in coal-fired power plants (Raclavska et al., 2010) and waste-to-energy plants (Grieco and Poggio, 2009). Nearly 70% of China’s coking desulfurization processes have applied the SDD process and some waste incineration plants in China have also begun to try to combine calcium-based FGD+SDD to efficiently purify flue gas hydrogen chloride (HCl) and SO₂. As compared to traditional calcium-based dry and semi-dry FGD, SDD has unique technical advantages such as high desulfurization efficiency of up to 95%, high utilization efficiency of desulfurizer, and high removal rate of other acids (Zhang et al., 2023). Specially, the amount of sodium-based desulfurization ash (SDA) produced is only 50% or less of that of calcium-based desulfurization ash (CDA). However, it is worrying that the cost of NaHCO₃ and the disposal of SDA are very expensive (Govindan et al., 2015). Unlike CDA, which can be directly used as a cement retarder (Meng et al., 2023), SDA must be disposed of in a concrete landfill due to its high salt solubility (sodium sulfate (Na₂SO₄))

## Page 2

according to China's solid waste landfill regulations. It is estimated that millions of tons of SDA need to be disposed of in landfills in China each year. Therefore, the key to promoting SDD is to reduce its operating costs.

Based on basic chemical principles, Na₂SO₄ is expected to spontaneously convert to NaHCO₃ under certain conditions. It has been determined that NaHCO₃ and ammonium sulfate ((NH₄)₂SO₄) can be recovered by adding ammonium bicarbonate (NH₄HCO₃) or carbon dioxide (CO₂) and ammonia to the Na₂SO₄ solution (Bichel and Stephen, 2004); Hungaro Yoshi et al., 2022 simulated the carbonization of Na₂SO₄ in Aspen Plus®, while Lee et al., 2023 regenerated NaHCO₃ from industrial Na-based desulfurization waste using ammonium hydroxide. Moreover, the loop-recycle utilization using NH₄HCO₃ as a reactant to reuse SDA has also been successfully explored in industrial production (CAS, 2020). At the same time, the coking production process is accompanied by a large amount of CO₂ flue gas and ammonia by-products (Zhao et al., 2021). And 90% of CO₂ can be captured from flue gas, with a purity of up to 95% (Jiang et al., 2020). Therefore, it seems to be technically practical to apply the coking plant by-products CO₂ and ammonia to the SDA pathway to regenerate NaHCO₃. This closed-loop recovery of desulfurization-desulfurization ash-desulfurization process (3D process) not only conforms to the zero waste and high value-added management of the circular economy (Morseletto, 2020) but also opens up a new path for the high-value utilization of CO₂ (Zhang et al., 2020) and is conducive to the clean production of Na₂SO₄-NaHCO₃ regeneration loop. However, the systematic assessment of whether this closed-loop recycling of 3D process is environmentally and economically feasible remains blank.

Life cycle assessment (LCA) with life cycle costing (LCC) is a systematic method for investigating and quantifying the potential environmental and economic impacts associated with a product's life cycle (ISO, 2006). In recent years, there have been some LCA studies on flue gas treatment. Feng et al., 2014 found that the total energy consumption and environmental impact of semi-dry FGD are 1.24 and 1.64 times that of wet FGD, respectively. And the performance of NaHCO₃ dry technology is better when the load of acidic pollutants in flue gas is low (Dal Pozzo et al., 2018). Moreover, among the three sintering flue gas treatment technologies evaluated by Cui et al., 2021, the semi-dry FGD + bag filter + selective catalytic reduction (SCR) denitration technology has the optimal environmental performance, while wet FGD + wet electrostatic precipitator + SCR denitration technology has the lowest economic cost. Meanwhile, the environmental and economic characteristics of closed-loop recycling of solid waste utilization processes, such as the application of recycled coarse aggregates to concrete production, have been analyzed (Ding et al., 2016). However, these studies adopt traditional process-based LCA (PLCA), which is inevitably affected by system truncation errors, resulting in underestimated environmental impacts.

Integrated hybrid life cycle assessment (IHLCA) is capable of expanding system boundaries to the entire economy through the integration of upstream and downstream cutoff flows (Suh and Huppes, 2005). This integration approach not only effectively avoids system truncation errors (Crawford et al., 2018), but also reduces the problem of duplicate counting (Agez et al., 2019). IHLCA has been applied to the food industry (Li et al., 2020), incineration fly ash utilization (Zheng et al., 2022), and alumina dross utilization (Xiao et al., 2023). In addition, the application of the cradle-to-cradle theory instead of the common cradle-to-grave theory to the closed-loop cycle process has been widely accepted and has attracted the attention of many scholars (Ding et al., 2016; van Dijk et al., 2014). However, there is still a gap in using IHLCA to evaluate the priorities for different FGD and desulfurization ash reuse technologies in coking plants based on the closed-loop regeneration of desulfurizer.

Consequently, this work aims to evaluate the environmental and economic performance of four scenarios of FGD and desulfurization ash disposal in coking plants using IHLCA and LCC. The sources of differences in environmental impacts and costs of different scenarios are explored through the sector contribution and cost composition analysis. Furthermore, the sensitivity of the performance of all scenarios to changes in parameters (ammonia price, NaHCO₃ regeneration rate, and desulfurizer dosage) are discussed. Importantly, this work verifies that the SDD scenario of regenerating NaHCO₃ from SDA through CO₂ and ammonia (S2) is always the most environmentally friendly route and has the lowest operating cost, except when the NaHCO₃ regeneration rate is only 60%. To our knowledge, this study is the first to evaluate the environmental and economic performance of FGD and desulfurization ash disposal technologies in coking plants by IHLCA and LCC, and to extend the system boundary by the EIO system to avoid system truncation errors caused by PLCA. The research results can provide support for the decision-making of FGD and desulfurization ash reuse technologies in Chinese coking plants.

2. Methods

2.1. Goal and scope definition

The goal of this study is to comparatively evaluate the environmental and economic performance of four scenarios for FGD and desulfurization ash disposal, namely S1 (Dry FGD-SDA-to-landfill), S2 (Dry FGD-SDA-to-NaHCO₃ by CO₂ and ammonia), S3 (Dry FGD-SDA-to-NaHCO₃ by NH₄HCO₃), and S4 (Semi-dry FGD-CDA-to-desulfurization gypsum). The functional unit in this study is defined as the amount of desulfurization ash generated by coking production in 1 h of operation time.

Fig. 1a illustrates the structure of the IHLCA model for FGD and desulfurization ash disposal technology, which mainly includes process systems, economic input-output (EIO) systems, upstream cutoff flows, and downstream cutoff flows. For process systems, the system boundary includes the transportation of raw materials, the operation of the FGD and denitration system, and the disposal of desulfurization ash. Moreover, construction, decommissioning, etc. phases are not included in this

## Page 3

study. The EIO systems are based on the Input-Output Tables of China (2017). The upstream cutoff flows from the industrial sectors of the EIO systems are added to the process systems as inputs, thus improving the truncation of the process systems data. The downstream cutoff flows represent outputs from the process system to the EIO systems.

The coke oven flue gas purification technology used in scenarios S1–S3 is NaHCO₃ dry FGD + fabric filter + SCR denitration, while S4 uses calcium-based semi-dry FGD + fabric filter + SCR denitration (Fig. 1). And the main difference between S1–S3 is the disposal of SDA (Fig. 1b).

S1 (Dry FGD-SDA-to-landfill) is to pack SDA in ton bags and then

## Page 4

transport it to the landfill for disposal by a transport vehicle.

S2 (Dry FGD-SDA-to-NaHCO₃ by CO₂ and ammonia) regenerates NaHCO₃ using SDA, CO₂, and ammonia as raw materials. By dissolving and filtering SDA to prepare a Na₂SO₄ solution, the by-products CO₂ and 20% ammonia from the coking plant are added to the solution and undergo a metathesis reaction. After solid-liquid separation, NaHCO₃ can be obtained as a desulfurizer for dry FGD. The filtrate undergoes cooling crystallization, sulfuric acid acidification, evaporation, and multiple solid-liquid separation steps to obtain the by-product (NH₄)₂SO₄ (Bichel and Stephen, 2004).

S3 (Dry FGD-SDA-to-NaHCO₃ by NH₄HCO₃) uses SDA and industrial NH₄HCO₃ as raw materials to regenerate NaHCO₃. Except for replacing the raw materials CO₂ and ammonia used in S2 with industrial NH₄HCO₃, the other process flows in S3 are consistent with those in S2.

S4 (Semi-dry FGD-CDA-to-desulfurization gypsum) adopts semi-dry desulfurization with lime slurry, whereby the resulting CDA is used as a cement retarder. In addition, a more detailed description of the four scenarios can be found in Appendix 1.

2.2. Life cycle inventory analysis

2.2.1. Collection and calculation of process data

In this study, the input-output data of each process within the system boundary were collected from the bottom-up. First, the input-output data of FGD and SCR denitration processes in all scenarios were collected from the actual production process of a 2-million-ton/year coking project at a coking plant in Yunnan Province, China. The project adopts two sets of desulfurization and denitration systems to treat the standard flow rate of 210,000 Nm³/h of coke oven flue gas generated from 1-million-ton/year of coke-making, respectively, with an annual operating time of 7000 h. The two systems are NaHCO₃ dry FGD + fabric filter + SCR denitration system (corresponding to S1–S3) and calcium-based semi-dry FGD + fabric filter + SCR denitration system (corresponding to S4), respectively. The monthly average concentrations of SO₂, nitrogen oxides (NOx), and particulate matter in the flue gas were detected to be 291.00, 522.30, and 8.63 mg/m³, respectively, which can be reduced to 29.08, 186.00, and 2.00 mg/m³ after desulfurization and denitration system. According to the project operational data, the stoichiometric excess ratios of NaHCO₃ and slaked lime dosages were 1.1 and 2.1, respectively. Consistent with the findings that NaHCO₃ is usually dosed at stoichiometric excess ratio 1.05–1.4 (Vehlow, 2015; Zach et al., 2021), whereas the input of the calcium-based desulfurizers is in the range of 2.0–2.5 (Kalisz et al., 2023; Liu et al., 2022). In addition, the CO₂ emitted during the dry FGD in S1–S3 due to the activation of NaHCO₃ was also included in the total emission data (Biganzoli et al., 2015), as detailed in Appendix 2.

Second, the input-output data during the desulfurization ash disposal process were obtained from the literature or calculated through data estimation methods. Data related to the SDA landfill in S1–S3 were obtained from the literature (Qian et al., 2021). Moreover, the input-output data associated with the SDA reuse process in S2 and S3 were estimated based on the energy and mass balances of the available process data (Dal Pozzo et al., 2017).

Furthermore, the construction of the IHLCA model was based on the 2017 Chinese Environmentally Extended Input-Output (CEEIO) Database (Tian et al., 2021). Finally, all energy and raw material inputs, by-product outputs, and pollutant emissions of the four scenarios were established (Appendix 1; Table A1.1).

2.2.2. Integration of process data information and EIO system

The environmental impact calculated by IHLCA is represented in Eqs. (1) and (2) (Suh, 2004).

\[
E = B * (I - A_{\text{hybrid}})^{-1} * f
\]  

\[
E = \begin{bmatrix} B_p & B_{IO} \end{bmatrix} \begin{bmatrix} A_p & -C^d \\ -C^u & I - A_{IO} \end{bmatrix}^{-1} * f
\]  

(2)

Where E represents the total environmental impact generated by the integration of the process system and the EIO system. \(B_p\) is the environmental extension vector of the process system, representing the environmental impacts for each process, which can be obtained from the Ecoinvent database v3.6 (Ecoinvent-Center, 2019). \(B_{IO}\) is the environmental extension vector of the EIO system, representing the environmental impacts for each economic sector, which can be obtained from the CEEIO database (Tian et al., 2021). \(A_p\) is a matrix of physical flows within the boundary of the process system. \(A_{IO}\) represents a commodity-by-commodity direct requirement coefficient matrix constructed on the basis of the Input-Output Tables of China (2017), which requires the deduction of commodity flows that have been incorporated into the process-based system to avoid double counting. \(C^u\) and \(C^d\) represent the upstream and downstream cutoff flows, respectively, and the negative sign before them represents the flow relationship between the process system and the EIO system. \(f\) symbolizes the final demand vector corresponding to the functional unit.

The upstream requirement matrix \(C^u\) is constructed based on the five-step method (Wiedmann et al., 2011).

Step 1: Create a concordance matrix between the process system and the EIO system, where rows represent the 149 sectors in the CEEIO, and columns denote the unit processes contained in the process system. If the process matches the sector, fill in one in the corresponding cell and zero in the remaining cells.

Step 2: Collect the unit price of each process. It is worth noting that the consumer unit price should be converted to the 2017 producer unit price through the sectoral price index (NBS, 2022), and the price conversion formula is detailed in Appendix 3.

Step 3: Create a technical coefficient matrix that matches the process matrix based on the concordance matrix. Put the technical coefficients \(a_{ij}\) from IO into the cells of the matrix \(a_k\), where \(i\) is the product and \(j\) is the industry that matches the process \(k\). Please note that these coefficients have not been weighted with the unit prices yet.

Step 4: Calculate price-weighted coefficients. Multiply the columns of the matrix \(c_k\) in step 3 by the unit price \(p_k\) of the corresponding product to obtain the price-weighted coefficients \(u_k\).

Step 5: Correct to avoid duplicate calculations. The inputs already included in the process system need to be deleted from the upstream matrix \(C^u\). Specifically, \(x_k\) represents the elements in the process matrix, and \(l\) is the product that matches the sector \(i\) of \(C^u\) (\(u_k = 0\), if \(x_k \neq 0\)).

In addition, \(C^d\) is set as a zero matrix in this study because the economic scale of the FGD and desulfurization ash disposal systems can be neglected compared to the EIO system in China (Peters and Hertwich, 2006).

2.3. Impact categories and contribution analysis

Based on previous LCA research results on flue gas cleaning (Cui et al., 2021; Dal Pozzo et al., 2017), this study evaluates ten environmental impact categories from the CML-IA database (Guineé, 2001), namely acidification potential (AP), eutrophication (EP), freshwater aquatic ecotoxicity (FAETP), global warming potential (GWP), human toxicity potential (HTP), marine aquatic ecotoxicity (MAETP), photochemical oxidation (POCP), terrestrial ecotoxicity (TETP), primary energy demand (PED), and water use (WU). In addition, a detailed interpretation of each environmental impact category can be found in Appendix 4, Table A4.3.

The contribution analysis facilitates the identification of the sources

## Page 5

of differences in the environmental performance of the four scenarios. This study allocates all inputs and environmental impact results to 149 traditional economic sectors within CEEIO and uses structural path analysis to determine the direct impact of the scenario (Malik et al., 2015). The formula (1) is decomposed into the following form (Lenzen, 2007; Suh and Heijungs, 2007):

\[
E = B \times \left( I + A_{\text{hybrid}} + A_{\text{hybrid}}^2 + A_{\text{hybrid}}^3 + \ldots + A_{\text{hybrid}}^n \right) \times f
\]

\[
= \sum_{i=1}^{n} b_i f_i + \sum_{i=1}^{n} b_i \sum_{j=1}^{n} A_{ij} f_j + \sum_{i=1}^{n} b_i \sum_{j=1}^{n} A_{ik} \sum_{j=1}^{n} A_{ik} f_j + \ldots
\]

(4)

The \(\sum_{i=1}^{n} b_i f_i\) denotes the impact caused by direct emissions during the FGD and desulfurization ash disposal process. The direct demand for impact categories related to inputs is equal to the sum of the first two terms in the formula (4). Moreover, the distribution between the sectors is made clearer through the consolidation of 149 sectors of CEEIO into 13 new sectors (Zheng et al., 2022), and the sector aggregation method is detailed in Appendix 4, Table A4.1.

2.4. Evaluation of operating costs

This study evaluates the economic performance of four scenarios of FGD and desulfurization ash disposal using the LCC methodology with a system boundary consistent with LCA. The current consumer prices for the process in this study are mainly derived from field investigation, the National Bureau of Statistics, and Alibaba (Appendix 3; Table A3.1). Then the operating cost per hour (treating 210,000 m\(^3\) of coke oven flue gas) for the four scenarios is calculated by Eq. (5) (Martinez-Sanchez et al., 2015):

\[
TC = C_M + C_E + C_W + C_R + C_T + C_L - C_B
\]

(5)

where TC represents the total operating cost per hour, \(C_M\) is raw material costs, \(C_E\) is energy consumption costs, \(C_W\) is personnel wage costs, \(C_R\) is the cost of regular maintenance or renewal of the equipment, \(C_T\) is transportation costs, \(C_L\) is landfill costs, and \(C_B\) is the revenue from the sale of by-products.

2.5. Sensitivity analysis

We conduct sensitivity analysis on the four main technical parameters involved in coke oven FGD and desulfurization ash disposal processes, as shown below. Four scenarios containing the actual operation data of FGD in the coking plant are used as the base case for S1–S4.

1) Ammonia price. In this work, the lower and upper limits of the ammonia unit price are set to 50% and 150% of the ammonia unit price in the base case (Li et al., 2020).

2) \(NaHCO_3\) regeneration rate. This work assumes that the lowest and highest \(NaHCO_3\) regeneration rates are 60% and 94%, respectively, while the base case is 84%. Moreover, the calculation of the regeneration rate of \(NaHCO_3\) is detailed in Appendix 5.

3) Desulfurizer dosage. As mentioned in Section 2.2.1, this study presumes minimum and maximum stoichiometric excess ratios for sodium-based and calcium-based desulfurizers are 1.05, 2.0, and 1.4, 2.5, respectively, whereas the base case is 1.1, 2.1.

4) Flue gas flow. According to the on-site monitoring, the fluctuation range of the standard flow rate of coke oven flue gas is \(\pm 30\%\). The average value (base case) of flue gas flow is 210,000 Nm\(^3\)/h, and the maximum and minimum values are 273,000 Nm\(^3\)/h and 147,000 Nm\(^3\)/h, respectively.

3. Results and discussion

3.1. Environmental impacts and sectoral contributions

Fig. 2a presents the environmental impacts from the four scenarios of FGD and desulfurization ash disposal calculated by the IHLCA. The four scenarios are S1 (Dry FGD-SDA-to-landfill), S2 (Dry FGD-SDA-to-\(NaHCO_3\) by \(CO_2\) and ammonia), S3 (Dry FGD-SDA-to-\(NaHCO_3\) by \(NH_4HCO_3\)), and S4 (Semi-dry FGD-CDA-to-desulfurization gypsum). Due to the differences in the various environmental impact category units horizontally, no horizontal comparison is conducted (Li et al., 2020). On the whole, among the ten environmental impact categories evaluated, except for POCP, the ranking of the impact of the four scenarios is S1>S4>S3>S2. This indicates that S2 is the most environmentally friendly route, while S1 has the worst environmental performance. S1>S4 is mainly due to the production of \(NaHCO_3\) consumes more energy as well as emits more air pollutants compared to slaked lime production (Dal Pozzo et al., 2017). Moreover, the environmental performance of scenarios (S2 and S3) containing SDA reuse is better than those without SDA reuse (S1), which is consistent with the research results of Biganzoli et al. (2015).

IHLCA captures more environmental impacts due to the contribution of the EIO-based system compared to PLCA. Especially on the GWP, PED and TETP, the contribution of the EIO-based system accounts for 13.62%–33.86%, 12.00%–21.87% and 36.40%–67.89% of the total impacts, respectively. Unlike this, Zheng et al. (2022) found that the impact of the EIO-based system plays an offsetting role in the total impact, especially the PED and HTP from EIO-based system account for 26%–65% and 93%–96% of the total avoided impact, respectively. Notably, the opposite results may be obtained using IHLCA compared to those obtained based on PLCA (Luo and Ierapetritou, 2020). For instance, for the HTP, TETP, and PED of S2 and S3, the environmental impacts based on PLCA are S2>S3, whereas after considering the environmental impacts of the EIO-based system, the total impacts calculated by IHLCA are S2<S3. In addition, the negative values of S2 and S3 observed on FAETP, PED, and TETP indicate an offsetting effect on the environmental impact, which is mainly related to the substitution of traditional chemicals by by-products (\(NaHCO_3\) and (\(NH_4\))\(_2\)SO\(_4\)) to reduce the extraction of raw materials (Rios et al., 2019).

The results of allocating the total environmental impact to 14 sectors are shown in Fig. 2b–d. Among all categories, the impact value of the chemical products sector is negative in S2 and S3, while it is almost positive in S1 and S4. A negative value means that it has a deduction effect on the total impact, just like the impact of certain sectors studied by Xiao et al. (2023) has a deduction effect on the total impact. As far as GWP is concerned (Fig. 2d), the contribution values of the chemical products sector in S1–S4 are 97.68, –211.92, –210.10, and 173.94 kg \(CO_2\)-eq, respectively. Among them, the offsetting effect of impact in S2 and S3 mainly comes from the by-products of SDA reuse, (\(NH_4\))\(_2\)SO\(_4\) (387.60 kg \(CO_2\)-eq) and \(NaHCO_3\) (20.75 kg \(CO_2\)-eq). And the GWP value (45.25 kg \(CO_2\)-eq) reduced by the by-product desulfurization gypsum in S4 is not sufficient to offset the impact caused by the use of other chemical feedstocks.

Secondly, the contribution of FGD and desulfurization ash disposal sector cannot be ignored. More than 95% of the total impacts on the AP and EP come from the FGD sector, and the magnitude of the values does not differ significantly (Fig. 2b), which is mainly related to the emissions of \(SO_2\) (6.11 kg), \(NO_x\) (39.06 kg), and ammonia (1.98–2.01 kg) are almost the same in the four scenarios. Moreover, the contribution of the FGD sector to POCP and HTP ranges from 52.59% to 72.01% (Fig. 2b), while the contribution to GWP ranges from 0.61% to 19.13% (Fig. 2d). In terms of GWP, the environmental impact values from the FGD sector in S1–S4 are 

## Page 6

Fig. 2. (a) The environmental impact of four scenarios evaluated by IHLCa. (b)–(d) Sectoral distribution of environmental impacts.

## Page 7

to S1, the GWP of S2 is reduced by 92.70% by using coking plant CO₂ as raw material. Conversely, the GWP of S3 is 1.25 times that of S1.

Finally, except for the two sectors mentioned above, the contribution of the electric power sector is also very important, especially accounting for over 86% of WU and MAETP in four scenarios (Fig. 2c). Furthermore, the contribution of the electric power sector in POCP and HTP is 24.84%–37.53% (Figs. 2b), 33.45%–95.72% in FAETP and TETP (Figs. 2c), and 54.55%–92.81% in PED and GWP (Fig. 2d). It is worth noting that from the perspective of power consumption of process-based system, S2 is 25.69 kWh more than S1. However, the GWP contribution of the electric power sector in S2 (342.83 kg CO₂-eq) is smaller than that in S1 (383.40 kg CO₂-eq). This phenomenon is mainly due to the different GWP contributions of the electric power sector based on the EIO system, which further reflects the importance of the EIO system.

3.2. Operating cost analysis

The total hourly operating (treating 210,000 m³ of coke oven flue gas) costs of S1–S4 are 906.20, 364.85, 467.08, and 446.95 Chinese Yuan (CNY), respectively (Fig. 3). This is equivalent to the cost of removing per kilogram of SO₂ from coke oven flue gas for S1–S4, which is 16.48, 6.63, 8.49, and 8.13 CNY, respectively (Appendix 6).

First, it can be seen that without SDA reuse, using dry FGD (S1) has higher operating costs compared to semi-dry FGD (S4). This is similar to the study by Dal Pozzo et al. (2018), where the cost of using dry acid gas removal technology to treat the waste gas generated from one ton of waste incineration is higher than using semi-dry technology. In addition, due to the reuse of SDA, the total cost of S2 is only 40.26% of S1. Compared with S1, the landfill, raw material, and transportation costs of S2 have decreased by 243.57, 178.60, and 11.85 CNY, respectively. And the revenue from by-products (119.77 CNY) of S2 can further reduce the total cost.

Secondly, it is more economical to use CO₂ and ammonia by-products (S2) during SDA reuse compared to industrial NH₄HCO₃ (S3). Compared with S3, the total cost of S2 has decreased by 21.89%, mainly reflected in the reduction of transportation costs and raw material costs. Specifically, due to the ammonia and CO₂ used in S2 coming from the coking plant, the transportation cost of S2 is only 22.97% of S3. Moreover, the raw material cost of S2 (152.61 CNY) has been reduced by 38.26% based on S3 (247.18 CNY), as the unit price of by-products CO₂ and ammonia in the coking plant is lower than that of NH₄HCO₃ (Appendix 3; Table A3.1).

Finally, dry FGD (S2) achieves lower total hourly operating costs through SDA reuse compared to semi-dry FGD (S4). Although the calcium-based desulfurizer used in S4 has a lower unit price than the dry desulfurizer NaHCO₃, in terms of by-products, the unit price of desulfurization gypsum in S4 is much lower than that of NaHCO₃ and (NH₄)₂SO₄ in S2. Since the by-product revenue of S2 is 31.89 times higher than that of S4, the total cost of S2 is 18.37% lower than that of S4. Generally speaking, the economic performance of S2 is significantly superior across all scenarios, which is attributed to by-product revenues, landfill avoidance, and the use of materials such as CO₂ and ammonia in industrial symbiotic systems.

3.3. Sensitivity analysis

Fig. 4 depicts the sensitivity analysis results of the four scenarios, in which the effects of ammonia price, NaHCO₃ regeneration rate, desulfurizer dosage, and flue gas flow are taken into account. Each of the effects of parameter changes is described in detail below.

Ammonia price. When the price of ammonia is 50% of the original, the overall environmental performance is better than the base case (Fig. 4a, black squares), with reductions ranging from 0.01% to 14.19% across all impact categories and scenarios. However, the opposite result occurs when the price of ammonia is increased to 150% of the original (Fig. 4a, red circles). In addition, raw material costs and total costs for all scenarios are positively correlated with ammonia prices. When referring to the impact of ammonia price changes on the total costs, S1 is less sensitive, with a variance of about 1.6% from the base case. Whereas, S2 has the largest variance of ±11.05% (Fig. 4b).

NaHCO₃ regeneration rate. Only the environmental and economic performance of S2 and S3 are affected by changes in NaHCO₃ regeneration rate, as they have an SDA reuse process (Fig. 4). When NaHCO₃ regeneration rate is the highest, S2 and S3 show a reduction in environmental impacts on all indicators, especially on GWP, PED, and TETP by 16.79%–226.09% (Fig. 4a, blue upward triangles). In contrast, the decrease in the regeneration rate of NaHCO₃ results in an increase in the environmental impacts of S2 and S3, especially on GWP, PED, and TETP by 48.19%–615.40% (Fig. 4a, green inverted triangles). Moreover, compared to the base case, increasing the NaHCO₃ regeneration rate of S2 and S3 results in a reduction of raw material costs, transportation costs, and total costs, as well as an increase in energy costs and by-product revenues. However, the decrease in the NaHCO₃ regeneration rate has the opposite effect (Fig. 4b).

Desulfurizer dosage. In the case of the minimum desulfurizer dosage, the environmental impacts of the four scenarios decrease in almost all indicators, with a maximum reduction of 28.01% compared to the base case (Fig. 4a, purple diamonds). In contrast, when the dosage of desulfurizer is maximum, the environmental impacts of all scenarios increase in almost all indicators (Fig. 4a, yellow left triangles). Besides, the total costs of S1–S4 decrease by 1.07%–3.84% from the base case at the minimum desulfurizer dosage and increase by 7.82%–18.26% at the maximum desulfurizer dosage (Fig. 4b).

Flue gas flow. The results show that the environmental impacts of the four scenarios are decreased in all categories due to the reduction in flue gas flow (Fig. 4a, light blue pentagrams). Compared with the base case, when the flue gas flow reaches its maximum value, the impacts of the four scenarios increase by 18.1%–156.2% (Fig. 4a, dark brown asterisk). Additionally, the hourly cost of each type for all scenarios is almost always positively correlated with the flue gas flow, and the flue gas flow varies almost uniformly with the total cost by about ±30% (Fig. 4b).

Four parameters changing simultaneously. Compared to the base case, assuming the best case is 50% ammonia price, highest NaHCO₃ regeneration rate, minimum desulfurizer dosage, and minimum flue gas flow, while the worst case is 150% ammonia price, lowest NaHCO₃ regeneration rate, maximum desulfurizer dosage, and maximum flue gas flow. As expected, in the best case (Fig. 4a, orange right triangle), the

## Page 8

environmental impact values (almost all categories) of the four scenarios reach their minimum, while in the worst case (Fig. 4a, cyan hexagon), the results are opposite. Taking the GWP of S2 as an example, the best case decreases by 53.11% and the worst case increases by 277.72% compared to the base case. Moreover, the total cost of S1–S4 decreases by 33.00%, 47.08%, 38.25%, and 32.34% in the best case, while in the worst case, the total cost increases by 43.72%, 133.02%, 102.21%, and 43.70%, respectively (Fig. 4b).

Overall, at the lowest NaHCO₃ regeneration rate, the economic advantage of S2 disappears, although it still has an environmental performance advantage. Except for this case, in all other cases of parameter variation, the environmental and economic performance of S2 is consistent with the base case and remains the best choice among S1–S4. Furthermore, from the sensitivity of each scenario to parameter changes, the larger the range of environmental and economic performance variations caused by parameter changes, the more sensitive the scenario is to parameter changes.

**Fig. 4.** Variations in the (a) environmental impacts and (b) cost per hour of the four scenarios caused by changes in the four technical parameters compared to the base case.

## Page 9

changes in that parameter. Therefore, among the four evaluation parameters, the environmental and economic performance of S2 and S3 are the most sensitive to changes in NaHCO₃ regeneration rate, while S1 and S4 are the most sensitive to changes in flue gas flow.

4. Implication of results

How to reduce the cost of NaHCO₃ desulfurizer is one of the key bottlenecks in the large-scale application and promotion of new sodium-based dry desulfurization (SDD) technology. The closed-loop regeneration of NaHCO₃ by reusing desulfurization ash using CO₂ in coke flue gas and ammonia by-products in the coking process opens an attractive perspective of low-cost SDD application. The results verified the fact that new closed-loop S2 (Dry FGD-SDA-to-NaHCO₃ by CO₂ and ammonia) has obvious environmental and economic advantages compared to traditional calcium-based semi-dry FGD.

Regeneration of NaHCO₃ constitutes an industry symbiosis chain. The bottleneck of the high cost of both desulfurizer NaHCO₃ and SDA disposal in SDD technology applications could be solved by closed-loop regeneration of NaHCO₃ from SDA. The regeneration process of NaHCO₃ uses CO₂ in coke oven flue gas and ammonia by-products in the coking process, which greatly reduces the cost of SDD, highly enhances the competitiveness of new technology market applications, and forms a new case of industrial symbiosis. Although the closed-loop regeneration of NaHCO₃ opens up a new path for CO₂ utilization, the reaction of the CO₂-NH₃-Na₂SO₄-H₂O system is a gas-liquid reaction, and the economic cost of the whole system is controlled by the CO₂ dissolution reaction rate. Therefore, further enhancement of the gas-liquid reaction is needed to improve CO₂ utilization.

Extend the application to other industries. Similar to coke oven flue gas desulfurization, calcium-based desulfurization is also commonly used in waste incineration systems. However, waste incineration fly ash is a hazardous waste, and due to the low reaction efficiency of calcium-based desulfurizers, it is estimated that China's domestic waste incineration fly ash will produce up to 8 million tons in 2022, and the treatment cost will be as high as 2000 CNY per ton. Although SDD has been proven to have less incineration fly ash, the high cost of NaHCO₃ consumption makes the adoption of SDD prohibitive in the waste incineration industry. Therefore, the closed-loop regeneration of NaHCO₃ from SDA makes it possible that the SDD process will replace the traditional calcium-based process in the near future. In addition, the market consumption of desulfurization gypsum has become saturated. Replacing the calcium-based FGD technology in the coal-fired power generation industry with SDD is expected to significantly reduce the yield of desulfurization gypsum as a by-product, which is a new development direction worthy of attention.

5. Conclusion

This study comprehensively evaluates the environmental and economic performance of four scenarios of FGD and desulfurization ash disposal in coking plants by IHLCA and LCC methods for the first time. It is found that S2 (Dry FGD-SDA-to-NaHCO₃ by CO₂ and ammonia) is the most environmentally friendly route, as among the ten evaluated categories, except for POCP, the environmental impact of the four scenarios is ranked as S1>S4>S3>S2. IHLCA captures more impacts through the EIO system than PLCA, especially 36.40%-67.89% of TETP coming from the EIO system.

The contribution analysis shows that the chemical products sector has an offsetting effect on the total environmental impact of S2 and S3. This is mainly because the by-products of SDA reuse, NaHCO₃ and (NH₄)₂SO₄, can reduce the use of traditional chemicals, thereby reducing the extraction amounts of raw materials. Furthermore, it is noteworthy that over 95% of AP and EP come from the FGD and desulfurization ash disposal sector, while over 86% of WU and MAETP come from the electric power sector.

Further cost assessment shows that the total hourly operating costs (in CNY) for all scenarios are S1 (906.20)>S3 (467.08)>S4 (446.95)>S2 (364.85). This indicates that compared to landfill (S1), the economic benefits of SDA reuse are higher, especially when using CO₂ and ammonia (S2) instead of NH₄HCO₃ (S3) for SDA reuse. In addition, SDD achieves lower operating costs than calcium-based semi-dry FGD (S4) through SDA reuse (S2). Sensitivity analysis also indicates that when technical parameters change, the environmental and economic performance of S2 still remains the best, except for the situation where the economic advantage of S2 disappears when the NaHCO₃ regeneration rate is 60%.

The closed-loop regeneration of NaHCO₃ from SDA using CO₂ in flue gas and ammonia by-products in the coking process not only conforms to the principle of circular economy, but also effectively utilizes CO₂, which is beneficial for the clean production of NaHCO₃. Since the fluctuation of parameters such as concentration and temperature of coking production off-gases in practice, future studies need to consider more parameter uncertainties. Additionally, the application of IHLCA can effectively avoid system truncation errors caused by PLCA. Therefore, further research using IHLCA to quantitatively evaluate the environmental impact of different flue gas purification technologies in the waste incineration or coal-fired power generation industry will also be valuable.

CRediT authorship contribution statement

Qing Zhang: Writing – original draft, Methodology, Conceptualization. Luying Xiao: Methodology, Conceptualization. Hao Zhang: Visualization, Methodology. Yao Wang: Writing – review & editing, Writing – original draft, Methodology, Conceptualization. Yang Yue: Visualization, Methodology. Jia Zhang: Visualization, Methodology. Guangren Qian: Writing – review & editing, Supervision, Methodology, Funding acquisition, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.143016.

References

Agez, M., Majeau-Bettez, G., Margni, M., Strömman, A.H., Samson, R., 2019. Lifting the veil on the correction of double counting incidents in hybrid life cycle assessment. J. Ind. Ecol. 24 (3), 517–533. https://doi.org/10.1111/jiec.12945.
Bichel, J., Stephen, S., 2004. Method for recovering purified sodium bicarbonate and ammonium sulfate. U.S. Patent, 0156775 A0156771.
Biganzoli, L., Racanella, G., Marras, R., Rigamonti, L., 2015. High temperature abatement of acid gases from waste incineration. Part II: comparative life cycle assessment study. Waste Manage. (Tucson, Ariz.) 35, 127–134. https://doi.org/10.1016/j.wasman.2014.10.021.
CAS, 2020. Successful industrialization of soda ash and baking soda from sodium sulfate at the Institute of Process Engineering. http://ipe.cas.cn/ztzl/stzl/kyjz/202204/t20 220401_6417435.html.
Crawford, R.H., Bontinck, P.-A., Stephan, A., Wiedmann, T., Yu, M., 2018. Hybrid life cycle inventory methods - a review. J. Clean. Prod. 172, 1273–1288. https://doi.org/10.1016/j.jclepro.2017.10.176.
Cui, L., Liu, M., Yuan, X., Wang, Q., Ma, Q., Wang, P., Hong, J., Liu, H., 2021. Environmental and economic impact assessment of three sintering flue gas treatment technologies in the iron and steel industry. J. Clean. Prod. 311, 127703 https://doi.org/10.1016/j.jclepro.2021.127703.

## Page 10

Q. Zhang et al.  
Dal Pozzo, A., Guglielmi, D., Antonioni, G., Tugnoli, A., 2017. Sustainability analysis of dry treatment technologies for acid gas removal in waste-to-energy plants. J. Clean. Prod. 162, 1061–1074. https://doi.org/10.1016/j.jclepro.2017.05.203.  
Dal Pozzo, A., Guglielmi, D., Antonioni, G., Tugnoli, A., 2018. Environmental and economic performance assessment of alternative acid gas removal technologies for waste-to-energy plants. Sustain. Prod. Consum. 16, 202–215. https://doi.org/10.1016/j.spc.2018.08.004.  
Ding, T., Xiao, J., Tam, V.W., 2016. A closed-loop life cycle assessment of recycled aggregate concrete utilization in China. Waste Manage. (Tucson, Ariz.) 56, 367–375. https://doi.org/10.1016/j.wasman.2016.05.031.  
Ecoinvent-Center, 2019. Ecoinvent Database V3, vol. 6. http://www.ecoinvent.org.  
Feng, C., Gao, X., Tang, Y., Zhang, Y., 2014. Comparative life cycle environmental assessment of flue gas desulphurization technologies in China. J. Clean. Prod. 68, 81–92. https://doi.org/10.1016/j.jclepro.2013.10.023.  
Govindan, M., Karunakaran, K., Nallasamy, P., Moon, I.S., 2015. Effective identification of (NH₄)₂CO₃ and NH₄HCO₃ concentrations in NaHCO₃ regeneration process from desulfurized waste. Talanta 132, 327–333. https://doi.org/10.1016/j.talanta.2014.08.044.  
Grieco, E., Poggio, A., 2009. Simulation of the influence of flue gas cleaning system on the energetic efficiency of a waste-to-energy plant. Appl. Energy 86 (9), 1517–1523. https://doi.org/10.1016/j.apenergy.2008.12.035.  
Guinée, J., 2001. Handbook on life cycle assessment - operational guide to the ISO standards. Int. J. Life Cycle Assess. 6 (5) https://doi.org/10.1007/bf02978784, 255-255.  
Hungaro Yoshi, H.C.M., Silva, A.B., de Souza, M., Bernardo de Faria, S.H., Bernardo, A., Bonfim-Rocha, L., 2022. Multi-criteria assessment of sodium bicarbonate optimized production through CO₂ utilization strategies. J. Clean. Prod. 349, 131419 https://doi.org/10.1016/j.jclepro.2022.131419.  
ISO, 2006. Environmental Management - Life Cycle Assessment - Principles and Framework.  
Jiang, N., Shen, Y., Liu, B., Zhang, D., Tang, Z., Li, G., Fu, B., 2020. CO₂ capture from dry flue gas by means of VPSA, TSA and TVSA. J. CO₂ Util. 35, 153–168. https://doi.org/10.1016/j.jcou.2019.09.012.  
Kalisz, S., Wejkowski, R., Maj, I., Garbacz, P., 2023. A novel approach to the dry desulfurization process by means of sodium bicarbonate: a full-scale study on SO₂ emission and geochemistry of fly ash. Energy 279, 128046. https://doi.org/10.1016/j.energy.2023.128046.  
Lee, D., Ho Yun, T., Gi Min, J., Byun, Y., Yim, C., 2023. Regeneration of sodium bicarbonate from industrial Na-based desulfurization waste using ammonium hydroxide. J. Ind. Eng. Chem. 122, 500–510. https://doi.org/10.1016/j.jiec.2023.03.012.  
Lenzen, M., 2007. Structural path analysis of ecosystem networks. Ecol. Model. 200 (3), 334–342. https://doi.org/10.1016/j.ecolmodel.2006.07.041.  
Li, S., Qin, Y., Subbiah, J., Dvorak, B., 2020. Life cycle assessment of the U.S. beef processing through integrated hybrid approach. J. Clean. Prod. 265, 121813 https://doi.org/10.1016/j.jclepro.2020.121813.  
Liu, P., Wu, X., Wang, Z., Bo, Y., Bao, H., 2022. Numerical simulation study on gas-solid flow characteristics and SO₂ removal characteristics in circulating fluidized bed desulfurization tower. Chem. Eng. Process 176, 108974. https://doi.org/10.1016/j.cep.2022.108974.  
Luo, Y., Ierapetritou, M., 2020. Comparison between different hybrid life cycle assessment methodologies: a review and case study of Biomass-based p-Xylene production. Ind. Eng. Chem. Res. 59 (52), 22313–22329. https://doi.org/10.1021/acs.iecr.0c04709.  
Malik, A., Lenzen, M., Ralph, P.J., Tamburic, B., 2015. Hybrid life-cycle assessment of algal biofuel production. Bioresour. Technol. 184, 436–443. https://doi.org/10.1016/j.biortech.2014.10.132.  
Martinez-Sanchez, V., Kromann, M.A., Astrup, T.F., 2015. Life cycle costing of waste management systems: overview, calculation principles and case studies. Waste Manage. (Tucson, Ariz.) 36, 343–355. https://doi.org/10.1016/j.wasman.2014.10.033.  
Meng, D.-x., Wei, R.-f., Zhang, F.-h., Long, H.-m., Zhou, Y.-y., 2023. Resource utilization of flue gas calcium-based desulfurization ash: a comprehensive review. J. Iron Steel Res. Int. 30 (3), 405–418. https://doi.org/10.1007/s42243-022-00904-2.  
Morseletto, P., 2020. Targets for a circular economy. Resour. Conserv. Recycl. 153, 104553 https://doi.org/10.1016/j.resconrec.2019.104553.  
NBS, 2022. China Statistical Yearbook 2022. China Statistics Press, Beijing. https://www.stats.gov.cn/sj/ndsj/2022/indexch.htm.  
Peters, G.P., Hertwich, E.G., 2006. A comment on "Functions, commodities and environmental impacts in an ecological-economic model". Ecol. Econ. 59 (1), 1–6. https://doi.org/10.1016/j.ecolecon.2005.08.008.  
Qian, D., Zhang, M., Su, W., 2021. Environmental impact assessment and research on the life cycle of desulfurization ash treatment. Chin. J. Environ. Eng. 15 (5), 1716–1723 (in Chinese).  
Raclavska, H., Matysek, D., Raclavsky, K., Juchelkova, D., 2010. Geochemistry of fly ash from desulphurisation process performed by sodium bicarbonate. Fuel Process. Technol. 91 (2), 150–157. https://doi.org/10.1016/j.fiproc.2009.09.004.  
Rios, F.C., Grau, D., Chong, W.K., 2019. Reusing exterior wall framing systems: a cradle-to-cradle comparative life cycle assessment. Waste Manage. (Tucson, Ariz.) 94, 120–135. https://doi.org/10.1016/j.wasman.2019.05.040.  
Suh, S., 2004. Functions, commodities and environmental impacts in an ecological-economic model. Ecol. Econ. 48 (4), 451–467. https://doi.org/10.1016/j.ecolecon.2003.10.013.  
Suh, S., Heijungs, R., 2007. Power series expansion and structural analysis for life cycle assessment. Int. J. Life Cycle Assess. 12 (6), 381–390. https://doi.org/10.1065/lca2007.08.360.  
Suh, S., Huppes, G., 2005. Methods for life cycle inventory of a product. J. Clean. Prod. 13 (7), 687–697. https://doi.org/10.1016/j.jclepro.2003.04.001.  
Tian, X., Liu, Y., Xu, M., Liang, S., Liu, Y

