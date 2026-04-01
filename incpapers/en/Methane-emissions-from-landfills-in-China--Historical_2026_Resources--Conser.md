## Page 1

Methane emissions from landfills in China: Historical trends, future trajectories, and mitigation strategies

Weijie Liu\textsuperscript{a}, Nan Li\textsuperscript{a}, Liying Liu\textsuperscript{a,b, *}, Peng Gao\textsuperscript{a}, Xiaojing Di\textsuperscript{a}, Gang Kevin Li\textsuperscript{c, *}

\textsuperscript{a} State Environmental Protection Key Laboratory of Eco-Industry, Northeastern University, Shenyang, 100819, China
\textsuperscript{b} Foshan Graduate School of Innovation, Northeastern University Foshan 528311, China
\textsuperscript{c} Department of Chemical Engineering, The University of Melbourne, VIC 3010, Australia

A R T I C L E I N F O

Keywords:
Municipal solid waste
Methane emission inventory
Panel data regression model
Mitigation strategy
Scenario analysis

A B S T R A C T

Waste sector represents a significant source of anthropogenic methane emissions in China, however, its spatial distribution, future trajectories, and mitigation potential remain underexplored. This study presented a provincial-level methane emission inventory (2003-2021), revealing a rise from 1.0 Mt in 2003 to 1.8 Mt in 2019, then decline to 1.6 Mt in 2021 due to increased incineration. We applied panel data regression models and five Shared Socioeconomic Pathways to project emissions, estimating cumulative emissions could reach 29.10-30 Mt by 2050. Based on BAU scenario, mitigation effectiveness ranked as: organic waste treatment (58%), half waste (50%), LFG utilization (44%), and landfill renovation (33%). An integrated mitigation strategy could achieve up to 88.4% abatement. Spatial heterogeneity analysis revealed half waste strategies policies worked best in high-income provinces, while organic waste treatment strategies was optimal in low-income regions. These findings underscore the need for targeted and comprehensive strategies to significantly reduce landfill methane emissions.

1. Introduction

Methane is a potent greenhouse gas that plays a critical role in short-term climate mitigation (Cornwall, 2021). Over 20-year and 100-year time horizons, the global warming potential (GWP) of methane (CH\textsubscript{4}) is 80.5-82.5 times and 27.2-29.8 times that of carbon dioxide (CO\textsubscript{2}), respectively (IPCC, 2023). In 2022, the global atmospheric methane concentration reached 1911.8 ppb, marking the third-largest annual increase of 14.1 ppb since the initiation of systematic measurements nearly 40 years ago (Lan et al., 2022). The atmospheric lifetime of methane is approximately a decade (Prather et al., 2012), and its rapid climate response, combined with relatively low emission abatement costs, makes it a high-priority target for mitigation. As highlighted at the 26th United Nations Climate Change Conference of the Parties (COP26) (Masood and Tollefson, 2021), substantial reductions in methane emissions by 2030 are critical to achieving the 1.5 °C-2 °C temperature targets set by the Paris Agreement (DeFabrizio, 2021; Hoy et al., 2023).

Since 1978 (China’s reform and opening up), the rapid economic growth and urbanization have led to a substantial increase in the generation of municipal solid waste (MSW). The volume of MSW sent to sanitary landfills has surged from 64.04 Mt in 2003 to 109.48 Mt in 2019 (NBS, 2000-2021b). Currently, the primary methods for waste disposal in China are sanitary landfilling, incineration, and compost. With the advancement of waste management technology and the implementation of environmental policies, the proportion of MSW disposed of by landfilling has declined. A series of complementary policy measures is systematically promoting the transition from landfills to incineration and recycling. Among them, the Implementation Plan for the Domestic Waste Classification System provides a foundational framework for source classification and recycling (GSC, 2017). The Pilot Work Program for the Construction of ‘Zero-Waste Cities’ aims to maximize resource recovery and minimize final disposal through comprehensive process management (GSC, 2018). Additionally, policies strengthening MSW incineration capacity have significantly advanced the development and upgrading of incineration power generation infrastructure (NDRC, 2021; 2022). However, in the foreseeable future, a dual emphasis on both incineration and landfilling would persist, especially in small and medium-sized cities with limited infrastructure (Cai et al., 2018). When landfills are used for MSW treatment, the anaerobic degradation of organic matter generates landfill gas (LFG), approximately 50-60 % of which is methane. LFG not only has significant potential for fuel recovery but also presents safety and health risks to surrounding

\textsuperscript{*} Corresponding authors.
\textsuperscript{E-mail addresses: liuly@smn.neu.edu.cn (L. Liu), li.g@unimelb.edu.au (G.K. Li).}

https://doi.org/10.1016/j.resconrec.2025.108625
Received 2 July 2025; Received in revised form 30 August 2025; Accepted 2 October 2025
Available online 12 October 2025
0921-3449/© 2025 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

populations due to its flammability and foul odor (Huang et al., 2022; Liu et al., 2022).

The waste sector is the third-largest source of anthropogenic methane emissions in China, accounting for approximately 12% of total emissions. Within this sector, MSW treatment contributes nearly 58% (NDRC, 2013). According to China’s official GHG emission inventories submitted to the United Nations Framework Convention on Climate Change (UNFCCC), methane emissions from landfills increased from 2.20 million tons in 2005 to 4.69 million tons in 2018 (the latest) (NDRC, 2013, 2023). Research suggests that by 2050, nearly 90% of CH₄ emissions from the solid waste sector could be mitigated using existing technologies (Hoy et al., 2023). Overall, Landfilled MSW represent a rapidly growing source of methane emissions with substantial potential for reduction (Höglund-Isaksson, 2012; Höglund-Isaksson et al., 2020; Saunois et al., 2020). However, China’s methane emission inventory lacks consistency and has not been updated in recent years. Thus, compiling a comprehensive and continuous inventory is essential for evaluating the effectiveness of mitigation strategies and guiding policy development.

Previous studies have extensively examined methane emission trends from China’s waste sector at the national, provincial, and municipal levels (Bo-Feng et al., 2014; Chen et al., 2012; Kang et al., 2022; Peng et al., 2016; Xiao et al., 2021). However, most existing research provides only qualitative analyses of emission patterns and influencing factors from a static perspective (Chen et al., 2023; Cheng et al., 2020; Chu et al., 2022; Gautam and Agrawal, 2021; Li, 2011; Liu and Wang, 2023; Wang and Geng, 2015). Although MSW generation is closely associated with economic and population growth (Hoy et al., 2023), few studies adopt comprehensive modeling approaches to quantitatively assess these relationships.

In terms of mitigation potential, prior research often concentrates on individual urban case studies or isolated policy interventions (R. Bian et al., 2022; Liao et al., 2022; Zhou et al., 2022). Due to significant regional disparities in policy implementation and technological infrastructure across provinces (Huang et al., 2023; Liao et al., 2022; Xiao et al., 2020), these findings are difficult to generalize at the national scale. Therefore, a multi-faceted and regionally differentiated strategy is essential for reducing methane emissions in the waste sector (Barra and Falcone, 2023; Bertolino et al., 2023; Falcone, 2023; Falcone and De Rosa, 2020; Falcone et al., 2021). Accurately quantifying and projecting the mitigation potential of such strategies in China’s solid waste sector can assist policymakers in designing and implementing effective GHG abatement measures. Moreover, these insights may inform solid waste management practices in other developing countries (Shindell et al., 2017).

In this contribution, we constructed a provincial-level methane emission inventory for MSW landfills in China from 2003 to 2021, and analyzed emission patterns and regional disparities across spatial and temporal dimensions. We also employed panel data regression model and incorporated population and GDP per capita projections under five Shared Socioeconomic Pathways (SSPs) to forecast future MSW generation and corresponding methane emissions. In addition, the study assessed the mitigation potential of multiple strategies through scenario analysis, including half waste, organic waste treatment, LFG utilization, landfill renovation, and integrated strategy combining all the measures. By combining bottom-up emission inventories with scenario simulation and policy evaluation, our research enhances the continuity and accuracy of methane accounting in China’s MSW sector and offers critical insights for designing regionally differentiated, multidimensional mitigation strategies.

2. Methodology and data

2.1. Emission calculation method

The Intergovernmental Panel on Climate Change (IPCC) provides two methods for estimating methane emissions from landfills. The mass balance method estimates emissions using fixed empirical parameters, assuming that the degradable organic carbon (DOC) component is instantaneously and completely degraded. In contrast, the first-order decay (FOD) method assumes that the degradation of organic waste in landfills follows an exponential decay process, with emission factors influenced by variables such as the time since landfilling, waste composition, and landfill management practices (IPCC, 2006, 2019; NDRC, 2013, 2023). This method is generally regarded as more accurate and is widely applied for estimating landfill methane emissions in different countries.

In this study, we adopt the FOD model as recommended by the IPCC (IPCC, 2006, 2019) and Nation Development and Reform Commission (NDRC) (NDRC, 2013, 2023) to estimate methane emissions from MSW landfills in China from 2003 to 2021. According to the FOD model, the calculation method for methane emissions is shown in Eq. (1)-(2):

\[
E_{CH_4} = \sum_T \left( \left( e^{-(T-1)K} - e^{-TK} \right) \times MSW \times MCF \times DOC \times DOC_{F} \times F \times \frac{16}{12} - R \right) \times (1 - OX)
\]

\[
K = \frac{\ln 2}{t_1/2}
\]

(1)
(2)

where \( E_{CH_4} \) represents the landfill methane emissions and \( T \) represents the total number of year emissions were calculated, \( MSW \) represents the amount of landfilled MSW. \( K \) represents the reaction rate constant, \( t_1/2 \) represents the half-life of methane, \( k \) is 0.3/year, \( t_0.5 \) is 2.3 years (Liu et al., 2014). This reference study focuses on MSW landfilled in China, which better reflects the degradation characteristics of waste components specific to the region. \( MCF \) is methane correction factor obtained based on the disposal method and landfill depth of the landfill site (Zhang and Chen, 2014), \( DOC \) is the fraction of degradable organic carbon in the garbage, and \( DOC_f \) is the proportion of decomposable DOC. \( F \) represents the volume fraction of methane in LFG. \( R \) represents the amount of methane recovered, as there is no significant scale of \( CH_4 \) recovery in China, this study assumes that the methane recovery amount is 0. OX stands for oxidation factor. For \( DOC_f \), \( F \), and \( OX \), our calculations used the default values recommended by IPCC and NDRC, which were 0.5, 0.5, and 0.1, respectively. The use of default values is necessary due to the lack of localized measurement data. However, this approach also ensures the comparability of our results with those from other countries and regions. To enhance the accuracy of our model, we have extensively referenced previous studies on MSW management in China for relevant parameters, such as DOC, MCF, and waste composition (Cai et al., 2018; Kang et al., 2022; Xiao et al., 2021). These studies provide parameter values tailored to China’s landfill management practices, ensuring our model aligns with both international standards and local conditions.

2.2. Construction of MSW inventory based on panel data regression model

Since 2003, the China Statistical Yearbook has been reporting direct data on MSW landfill volumes (NBS, 2000-2021b). We collected provincial-level MSW landfill data in China from 2003 to 2021 and applied regression approach recommended by the World Bank (Kaza et al., 2018) to project MSW generation from 2022 to 2050. Our analysis indicates that MSW generation is primarily driven by growth in GDP and population (Hoy et al., 2023). Accordingly, we constructed a panel data regression model using GDP and population as independent variables to estimate the quantity of MSW sent to landfills.

We examined three common panel data regression models: (1) Pooled Ordinary Least Squares (OLS), which ignores individual and temporal effects; (2) fixed effects, which treat individual and temporal effects as constant parameters; and (3) random effects, which treat these

## Page 3

effects as random variables. In this context, individual effects capture the individual relationship between the independent variable and the amount of MSW landfilled, while time effects capture the temporal relationship between the independent variable and the amount of MSW landfilled.

To identify the most appropriate regression model, we first applied fixed effects regression and conducted F-test (Supplementary Table S1). The results indicated the model had statistical significance (p-value < 0.05), rejecting the null hypothesis. This suggested that the fixed effects model was preferable to the OLS model. Next, we employed random effects regression and performed the Breusch Pagan Lagrange Multiplier (BPLM) test. The test showed that the model has statistical significance (p-value < 0.05), indicating that the random effects model was superior to the OLS model. To choose between the fixed and random effects models, we conducted the Hausman endogeneity test. The test results were significant (p-value < 0.05), indicating the model had endogeneity, and the fixed effects model was selected as the most suitable model.

The selected fixed effects model acknowledges data heterogeneity between provinces and time series by estimating their respective fixed effects (Supplementary Table S2-S3). The panel data regression equation is shown in Eq. (3):

\[
y_{it} = \exp^{0.374\ln x_{it} + 2.162 + a_t + a_i} \tag{3}
\]

where \( i \) represents the province, \( t \) represents the year, \( y_{it} \) represents MSW generation per capita for country \( i \) in year \( t \), \( x \) represents the GDP per capita; \( a_t \) captures the cross-section effects of each province and \( a_i \) represents the time-series effect for each year.

We employed fixed effects model and actual observed data to calibrate the volume of MSW landfilled using a selected base year. This allowed us to estimate the MSW landfilled per capita for each province in the target year (Eq. (4)):

\[
\frac{w_{it}}{w_{ib}} = \frac{y_{it}}{y_{ib}} \tag{4}
\]

where \( t \) represents the target year, and \( b \) represents the base year. \( W \) represents the estimated amount of MSW landfilled per capita, and \( y \) represents the proxy result of the amount of MSW landfilled per capita. \( W_{it} \) is the estimated amount of MSW landfilled per capita for province \( i \) in the target year, \( y_{it} \) is the proxy amount of MSW landfilled per capita in the target year, \( y_{ib} \) is the proxy amount of MSW landfilled per capita in the base year, and \( W_{ib} \) is the actual amount of MSW landfilled per capita in the base year. The base year is selected as the year closest to the available observed data for the target year.

2.3. Future emission prediction based on the shared socioeconomic pathways (SSPs)

Shared Socioeconomic Pathways (SSPs) describe five future trajectories that reflect the global capacity to mitigate and adapt to climate change, based on varying socio-economic assumptions. These include: SSP1 (Sustainability), SSP2 (Middle of the road), SSP3 (Regional rivalry), SSP4 (Inequality), and SSP5 (Fossil-fueled development). The SSP framework has been widely adopted in the IPCC Sixth Assessment Report to explore potential future climate scenarios (IPCC, 2023).

In this study, we extracted projections of population and GDP per capita for 34 provinces in China from the SSP database through 2050 (Guo et al., 2024; Yang et al., 2024). Since the SSP database provides projections at five-year intervals, and the most recent baseline year is 2015 (i.e., the first projected year is 2020), we applied linear interpolation (Fallah et al., 2020) to estimate annual values for the intervening years.

The interpolated population and GDP forecasts were input into the panel data regression model described above to estimate future MSW landfilled volumes in each province from 2022 to 2050. Similar cross-section fixed effects for each province were applied (Supplementary Table S2). For the time effects, we adopted the 2021 period effect and assumed it remained constant through 2050. The projected MSW generation under each SSP scenario is presented in Fig. 4a.

2.4. Description of scenarios

Scenario analysis is a widely used approach for energy and environmental forecasting, aimed at quantifying the impact of various policies and technological interventions under business-as-usual trends and targeted mitigation strategies (Yang et al., 2017). By integrating qualitative assumptions with quantitative modeling, scenario analysis offers valuable insights and has been extensively applied in emission prediction research, particularly in the context of the dual carbon goal (Duan et al., 2021). We reviewed the mitigation policies related to landfills and summarized eight mitigation measures (Cai et al., 2018). Based on the emission reduction targets of each measure, we developed six combination scenarios to assess the methane emissions abatement potential from MSW landfills in China (Table 1): business-as-usual (BAU) scenario, LFG utilization scenario, landfill renovation scenario, organic waste treatment scenario, half waste scenario and integrated mitigation scenario.

The BAU scenario reflects the current development trends, assuming no additional mitigation policies or technologies are implemented for methane emissions from landfills. This scenario serves as a reference (or no-policy) scenario, helping to evaluate the effectiveness of other mitigation measures (IPCC, 2023). In this study, we used the SSP2 (Middle of the road) pathway as the baseline scenario, given its consistency with current energy policies and investment trends predicted by the International Energy Agency (Hausfather and Peters, 2020; IEA, 2022). To ensure comparability, this study assumes that the composition of MSW remains unchanged at the 2021 level, while the amount of MSW landfill generated is consistent with projected population and GDP growth under the SSP2 (Middle of the road). This scenario serves as a benchmark for evaluating the emission mitigation potential of different mitigation strategies.

To explore mitigation potential, four representative strategies were selected based on technological maturity, cost-effectiveness, mitigation potential, and the existing waste management context in China. LFG utilization scenario evaluates the potential for mitigating methane emissions through landfill gas (LFG) collection and utilization. Key technologies include LFG collection and combustion, LFG collection for power generation, and LFG purification and utilization technologies. It is assumed that, upon full implementation, all large and medium-sized landfills would be equipped with gas recovery systems, achieving an average methane capture rate of 50% (EEA, 2021; EPA, 2020). The rate is based on measured data from typical landfills in China, where the capture rate of mature recycling systems generally ranges from 40% to 70% (Cai et al., 2018). Accordingly, a capture efficiency of 50% is adopted as a reasonable median under full implementation, reflecting both the potential for improvement in LFG recovery and the need to avoid overestimation.

Landfill renovation scenario simulates the effect of in-situ emission abatement in landfills, including functional soil covers technology and renewable landfill technology. Functional soil covers enable low-cost oxidation of methane under room temperature and pressure, making them broadly applicable. Renewable landfill involves the recycling of mineralized waste after the landfill site has stabilized, extracting recyclable materials and compostable materials for secondary use (Cai et al., 2018). This scenario assumes that 100% of unmanaged landfill sites are transformed into managed sites with cover layer systems and regular resource recycling. This aligns with China's recent policy direction of ecological landfill transformation. The renovation process is assumed to occur in three stages. By 2030, 50% of large landfills would be upgraded. By 2040, 80% of large and medium-sized landfills would be covered, and by 2050, all landfills would be fully renovated.

## Page 4

Table 1
Descriptions of simulated scenarios.

| No. | Key technology | Combined scenarios | BAU | landfill renovation | LFG utilization | Half waste | Organic waste treatment | Integrated mitigation |
|-----|----------------|-------------------|-----|-------------------|----------------|------------|-----------------------|---------------------|
| M1  | Functional soil covers | × | √ | × | × | × | √ | √ |
| M2  | Renewable landfill | × | √ | × | × | × | √ | √ |
| M3  | LFG collection and combustion | × | × | √ | × | × | √ | √ |
| M4  | LFG collection for power generation | × | × | √ | × | × | √ | √ |
| M5  | LFG purification and utilization | × | × | √ | × | × | √ | √ |
| M6  | Half waste | × | × | × | √ | × | √ | √ |
| M7  | Composting | × | × | × | × | √ | √ | √ |
| M8  | Anaerobic digestion | × | × | × | × | √ | √ | √ |

Since organic matter decomposition is the primary source of methane in landfills, organic waste treatment scenario uses the specialized treatment of kitchen waste as another methane abatement lever in the MSW sector (DeFabrizio, 2021), which typically has high moisture and organic content. Anaerobic digestion offers high mitigation potential and biogas recovery value, but its deployment is limited by high capital and operational costs (Breitenmoser et al., 2019; United Nations, 2022). Composting is considered the more feasible approach under current conditions due to its low cost and technical maturity. This scenario assumes that 100% of kitchen waste is separated at the source and treated through a combination of composting and anaerobic digestion based on local conditions. It is important to note that assigning a 100% renovation rate represents the long-term potential of comprehensive policy implementation under ideal conditions, consistent with China's strategic goals of waste classification and resource utilization.

Half waste scenario focuses on reducing MSW by half as the main mitigation plan (European Parliament, 2018). This scenario assumes that after fully adopting the mitigation strategy, the amount of MSW generated in all provinces would be reduced by 50%. This target aligns with United Nations Sustainable Development Goal 12.3, which aims to halve global food waste by 2030 (United Nations, 2022). Source emission abatement has the top priority in the waste management hierarchy, and reducing the burden on the entire waste management system can bring substantial environmental benefits. By referencing international policy benchmarks, the assumption of half waste reflects both the global consensus and the feasible pathways for source-level emission reduction.

Integrated mitigation scenario evaluates the synergistic effect of multiple strategies simultaneously implemented progressively from 2022 to 2050. The mitigation strategies are prioritized based on their effectiveness: half waste and organic waste treatment are given top priority, followed by landfill renovation and LFG recovery. Sequential accounting methods are used to estimate the total mitigation potential, ensuring that overlapping effects are not double-counted.

2.5. Error propagation method

Uncertainty estimation is a critical component in the construction of emission inventories. According to the 2006 IPCC Guidelines for National Greenhouse Gas Inventories, uncertainties in methane emissions from MSW landfills primarily arise from two sources: activity data and emission factors (IPCC, 2006). Activity data include annual landfilled waste volumes and the degradable organic carbon (DOC) content of the waste. Uncertainty in this component is mainly attributed to biases in waste generation statistics, inaccuracies in historical data reconstruction, and spatial-temporal variability in waste composition (Adelodun et al., 2021). Emission factor-related parameters, such as the methane correction factor (MCF), the proportion of decomposable DOC (DOC<sub>f</sub>), the volume fraction of methane in LFG (F), and oxidation factor (OX), also possess inherent uncertainties, which propagate through the emission model (Abushammala et al., 2014).

The two primary approaches for uncertainty quantification are Monte Carlo simulation and error propagation method. Monte Carlo simulation yields high-precision results by sampling from assumed probability distributions, but requires detailed empirical distribution data and substantial computational resources. In contrast, the error propagation method, based on a first-order Taylor series approximation, estimates the variance of the output as a weighted sum of the variances of input variables, with weights determined by the partial derivatives (sensitivity coefficients) of the output with respect to each input (Zhang, 2006). Given the limited availability of detailed distributional information and computational constraints, this study employs the error propagation approach.

The methane emissions \(\text{E}_{\text{CH4}}\) are a function composed of multiple variables \(x_1, x_2, \ldots, x_n\) (Eq. (5)-(6)):

\[
E_{\text{CH4}} = f(x_1, x_2, \ldots, x_n) \\
= \sum_T \left( \left[ f(T, K) \times \text{MSW} \times \text{MC} \times \text{DOC} \times \text{DOC}_F \times F \times \frac{16}{12} \right] \times (1 - \text{OX}) \right)
\]

(5)

\[
f(T, K) = e^{-(T-1)K} - e^{-TK}
\]

(6)

The total uncertainty \(\text{u}\) can be calculated by the following equation (Eq. (7)):

\[
u = \sum_{i=1}^{n} \left| \frac{\partial f}{\partial x_i} \times u_i \right|
\]

(7)

To avoid overestimation, the IPCC recommends calculating total uncertainty as the square root of the sum of squared individual uncertainties, and specifies two rules for combining uncertainties:

Rule A (Multiplicative Combination): When parameters are multiplicatively related, their relative uncertainties are first calculated and then combined using the root-sum-of-squares method (Eq. (8)).

\[
U_{\text{Total}} = \sqrt{U_1^2 + U_2^2 + \cdots + U_n^2} \\
= \sqrt{U_f^2 + U_{\text{MSW}}^2 + U_{\text{MC}}^2 + U_{\text{DOC}}^2 + U_{\text{DOC}_F}^2 + U_f^2 + U_{\text{OX}}^2}
\]

(8)

Rule B (Additive Combination): When parameters contribute additively and are independent, their absolute uncertainties are combined using the root-sum-of-squares method weighted by their contributions (Eq. (9)).

\[
U_{\text{Total}} = \frac{\sqrt{(U_1 \times X_1)^2 + (U_2 \times X_2)^2 + \cdots + (U_n \times X_n)^2}}{|X_1 + X_2 + \cdots + X_n|}
\]

(9)

To derive the uncertainty of \(f(T, K)\), it is necessary to calculate the partial derivative of \(f\) over \(K\) (Eq. (10)):

\[
\frac{\partial f}{\partial K} = -(T-1) \times e^{-(T-1)K} + T \times e^{-TK}
\]

(10)

By substituting \(U_f\) into rule B, the uncertainty of each year can be merged (Eq. (11)).

## Page 5

\[U_f = \left| \frac{\partial f}{\partial K} \times \frac{\Delta K}{f} \right| = \sqrt{\frac{1 - (T - 1) \times e^{-(T-1) \times K} + T \times e^{-T \times K}}{e^{-(T-1) \times K} - e^{-T \times K}}} \times \frac{\Delta K}{K} \tag{11}\]

Where \( U_{Total} \) represents the percentage uncertainty of the product of all quantities; \( u_i \) represents the percentage uncertainty associated with each quantity, \( x_i \) represents the estimated value involved in uncertainty analysis.

In the FOD model, the methane emission value for a specific year is the cumulative result of landfilled MSW from previous years. For example, the emissions in 2021 mainly come from landfill waste between 2002 and 2021. For the contribution of a landfill year (such as 2020) to the calculation year (such as 2021), the parameters involved (MSW, MCF, DOC, DOCF, F, OX) exhibit a multiplicative relationship and are applicable to Rule A. For the addition of emissions from multiple years, Rule B is used, which combines the uncertainty of each year using the weighted root mean square (RSS) method. This uncertainty merging method of intra year multiplication and cross year addition is more suitable for FOD models.

2.6. Data sources

The data utilized in this study were obtained from multiple authoritative sources to ensure reliability and scientific rigor. The volume of MSW landfilled at the provincial level was primarily collected from official statistical publications, including the China Statistical Yearbook (NBS, 2000-2021b), China Environmental Statistical Annual Report (MEP, 2000-2021) and China Environmental Yearbook (NBS, 2000-2021a). Forecast data for population and GDP per capita in 34 provinces up to 2050 were derived from the SSPs database (Guo et al., 2024; Yang et al., 2024). The complete raw dataset supporting this study has been deposited in the open-access repository Figshare and is available at https://doi.org/10.6084/m9.figshare.29060237.

The MCF values were obtained from Zhang et al. (Zhang and Chen, 2014), which investigated landfill management conditions across various landfill types and regional contexts in China. Parameters including DOC, DOCF, F, OX, and k were sourced from the 2006 IPCC Guidelines for National Greenhouse Gas Inventories (IPCC, 2006), Guidelines for the compilation of provincial greenhouse gas inventories (Trial) (NDRC, 2011), and relevant literature (Liu et al., 2014; NDRC, 2023). Due to the absence of large-scale methane recovery practices in China, the methane recovery rate (R) is assumed to be zero in the BAU emission calculations.

3. Results and analysis

3.1. The spatiotemporal characteristics of methane emissions from landfills

This study compiles a provincial-level inventory of landfill methane emissions from MSW in China from 2003 to 2021. Temporally, from

![Fig. 1. Spatial-temporal changes in methane emissions from landfills in China. a, Methane emissions from landfills in seven regions from 2003 to 2021. b, Methane emissions from landfills in three types of income provinces from 2003 to 2021. c, Comparison of regional composition of emissions between 2003 and 2021. d, Comparison of emissions by income composition between 2003 and 2021. Original data are available in Supplementary Table S4-S5.](image-url)

## Page 6

2003 to 2007, methane emissions remained stable at approximately 1 Mt (1047 kt averaged). Between 2008 and 2019, emissions exhibited a steady upward trend, increasing from 1.1 Mt (1100 kt calculated) to 1.8 Mt (1783 kt calculated). Emissions in 2020 showed no significant fluctuation, but declined to 1.6 Mt (1631 kt calculated) in 2021 (Fig. 1a). This trend corresponds with the increasing adoption of waste incineration technologies, particularly in eastern and coastal provinces. The expansion of incineration infrastructure has alleviated pressure on landfills, curbing the growth of methane emissions despite rising waste generation.

Spatially, eastern China was the only region to experience a decline in emissions over the study period, falling from 365 kt in 2003 to 306 kt in 2021, a decrease of 16.2%. This decline reflects policy interventions such as the “zero growth of landfill sites” initiative in developed urban clusters like the Yangtze River Delta. In contrast, other regions in China exhibited overall increases in emissions, driven by ongoing economic and urban development. The southern, central, and southwestern China experienced the highest emission growth, with increases of 177 kt, 150 kt, and 113 kt, respectively (Fig. 1c). The southern China’s share of national emissions rose from 10.3% to 17.4%, the central China from 15.6% to 19.1%, and the southwestern China from 5.8% to 10.6%. Other regions also exhibited varying degrees of increase.

From economic development perspective, high-income provinces maintained the most stable emission levels, likely due to earlier adoption of advanced waste treatment technologies and stricter regulatory enforcement. In contrast, methane emissions in middle-income and low-

---

**Fig. 2.** Spatial distribution of methane emissions from landfills in China in 2003 (a), 2009 (b), 2015 (c) and 2021 (d). Original data are available in Supplementary Table S6.

## Page 7

income provinces grew rapidly, peaking at 985 kt in 2019 and 516 kt in 2020, respectively. Middle-income provinces recorded the largest absolute increase, from 516 kt in 2003 to 894 kt in 2021. Emissions from low-income provinces reached 500 kt in 2021, almost twice the level of 2003 (Fig. 1b, d). These trends highlight regional disparities in the modernization of waste management systems and underscore the need for targeted policy support and technology transfer to strengthen methane mitigation capacity in economically underdeveloped areas.

Fig. 2 shows the spatiotemporal evolution of methane emissions from landfills in China from 2003 to 2021. In 2003, the spatial distribution of emissions showed a clear gradient, with higher methane emission concentrated in the economically developed eastern and central China, while lower emission in the southwestern and northwestern China (Fig. 2a). This pattern reflects a strong correlation between landfill emissions and regional differences in economic activity and population density. Over time, high emission geographic centers gradually shift westward and northward (Fig. 2b-d), reflecting China's broader economic rebalancing and urban expansion under regional development policies such as the Western Development Plan (Ma et al., 2024). In 2021, Guangdong (229 kt), Henan (119 kt), Liaoning (105 kt), Hunan (80 kt), and Shandong (75 kt) ranked among the top five provinces in terms of emissions. These five provinces are representatives of economic development and population density.

In terms of the annual growth rate of methane emissions from landfills during the accounting period, the annual growth rates in Shanghai, Chongqing, Guizhou, Hunan, and Shaanxi all exceeded 10%. In contrast, emissions in Zhejiang, Hunan, Jilin, Shandong, and Jiangsu are showing a downward trend. This can be attributed to the structural transformation of waste management strategies, especially the large-scale deployment of waste incineration facilities. However, it is important to emphasize that the decrease in methane emissions from landfills does not necessarily mean abatement in the total GHG emissions of the waste sector. The rapid expansion of MSW incineration in many provinces has effectively reduced landfill methane emissions, but has led to an increase in \( \text{CO}_2 \) emissions, especially the combustion of plastics and other fossil derived waste components.

3.2. Projection of China's landfilled MSW generation and methane emissions

Correlation analysis was further conducted to measure the degree of correlation between methane emissions from landfills and GDP per capita (Supplementary Table1). The p-value was less than 0.01 and the Pearson correlation coefficients were over 0.80, meaning that the emissions were extremely correlated with GDP and population. Provinces were grouped according to their GDP levels and population sizes to explore the heterogeneity of methane emissions from landfills. In terms of GDP classification, 13 middle-income provinces collectively contributed approximately 55% of the total methane emissions, a share significantly higher than that of both high-income and low-income provinces. Moreover, the median emission levels show an increasing trend with rising GDP levels (Fig. 3a). Similarly, when classified by population size, provinces with larger populations exhibited higher median methane emissions from landfills (Fig. 3b). These results suggest that GDP and population are the primary drivers influencing the magnitude methane emissions from landfills across provinces.

The generation of MSW is closely linked to population dynamics and economic development (Kaza et al., 2018). In this study, we employ the SSP framework developed by the IPCC to project MSW generation in China from 2022 to 2050. The SSP framework outlines five distinct global socioeconomic trajectories, each based on varying assumptions regarding economic growth, population trends, and technological advancement. According to our estimates, the MSW sent to landfills in China is projected to reach 5.66 to 6.03 Mt by 2050. Among these pathways, SSP5 (Fossil-fuel development) and SSP1 (Sustainability) are most relevant to economic growth scenarios, both featuring high projections for GDP per capita, driven by rapid traditional economic expansion and sustainable economic transformation, respectively. In these scenarios, projected MSW generation is correspondingly high. SSP2 (Middle of the road) reflects moderate economic and demographic changes, leading to intermediate levels of landfilled MSW generation. Development is uneven under the SSP4 (Inequality), with only economically advanced regions experiencing substantial GDP growth, resulting in relatively low national landfilled MSW generation. Under SSP3 (Regional rivalry), international cooperation is limited and economic growth remains weak, leading to the lowest level of landfilled MSW generation among the scenarios (Fig. 4a).

Based on the population and GDP projections under the five SSP pathways, we further estimated methane emissions from landfills in China from 2022 to 2050. Our model indicated that cumulative methane emissions over this period would reach approximately 29.1 to 30 Mt (Fig. 4b). This level of emission is particularly significant given methane's high global warming potential. Under the BAU scenario, assuming no additional climate or waste sector mitigation policies, methane emissions from Chinese landfills could constitute a substantial share of the global methane emissions budget for the waste sector, posing a

Fig. 3. Emission characteristics of different province clusters divided by GDP (a), population (b) in 2003, 2009, 2015, 2021. Note: The box plots show the scattered distribution of the emission data.

## Page 8

Fig. 4. Projection of landfilled MSW generation and methane emissions in China. a, The forecasted landfilled MSW generation based on the panel data regression model. b, The forecasted methane emissions from landfills based on the MSW generation under the five SSPs. Original data are available in Supplementary Table S7-S8.  

<center>Fig. 5. Simulation scenario analysis of methane emissions from landfills in China. a, Annual methane emissions from different mitigation scenarios from 2022 to 2050. b, Methane emissions abatement potential from landfills for different scenarios in 2050. c, Methane emissions abatement for each single-strategy scenario. Original data are available in Supplementary Table S9-S10. </center>

## Page 9

major challenge to achieving global climate goals. These findings underscore the urgent need for proactive and targeted strategies to reduce methane emissions from landfills.

3.3. Scenario analysis of methane emissions from landfills in China

Based on the policy assumptions and investment pathways outlined in the IEA (IEA, 2022), we adopt the SSP2 (Middle of the road) scenario as the baseline for our analysis. This scenario assumes moderate economic growth and technological progress, making it a reasonable reference point for assessing the impact of mitigation strategies on methane emissions from landfills in China by 2050. We assess five key mitigation strategies: (1) Landfill renovation, (2) LFG utilization, (3) half waste, (4) organic waste treatment, and (5) integrated strategy combining all the measures. The selection and design of these strategies are informed by considerations of current technological maturity, economic viability, and policy relevance.

Under the integrated mitigation scenario, methane emissions from landfills in China could be reduced to 106 kt by 2050, representing an 88.4% decrease relative to the BAU scenario. When compared to the BAU scenario, the effectiveness of individual mitigation strategies ranges from 33% to 58%. Ranked in descending order of effectiveness, the strategies are: organic waste treatment (58%), half waste (50%), LFG utilization (44%), and landfill renovation (33%) (Fig. 5a-b).

The implementation of these mitigation strategies requires coordinated policy interventions and behavioral changes at the societal level. For instance, effective waste abatement and sorting depend heavily on public participation and strong institutional support. Although anaerobic digestion has technological advantages in reducing methane emissions, its large-scale deployment in developing regions is hindered by challenges related to infrastructure, costs, and operational expertise (Breitenmoser et al., 2019). Consequently, composting emerges as a more practical short-term solution in organic waste treatment, achieving approximately 80% methane abatement, compared to about 20% for anaerobic digestion (Fig. 5b).

Regarding LFG utilization scenario, combustion, electricity generation, and purification contribute 28%, 28%, and 44%, respectively, to the total mitigation potential. These options generally require targeted subsidies and technical assistance to ensure widespread adoption. For landfill renovation, functional soil covers and renewable landfill account for 45% and 55%, respectively. However, due to their limited impact and long implementation timelines, relying solely on landfill renovation is unlikely to be sufficient to meet the targets of the Paris Agreement.

The spatial heterogeneity in MSW composition and socio-economic development further influences the effectiveness of mitigation strategies. In high-income provinces, half waste mitigation strategy has a particularly pronounced impact due to higher consumption of packaging and non-biodegradable products, as well as stricter enforcement of waste management regulations (Kaza et al., 2018). In contrast, in low-income and middle-income provinces, biodegradable waste comprises a larger share of the waste stream, and landfilling remains a common practice. In these regions, organic waste treatment, particularly composting, offers greater potential for near-term abatement in methane emissions (Fig. 5c), mainly due to differences in waste composition and emission reduction mechanisms. The proportion of kitchen waste in urban solid waste in these provinces usually exceeds 55%, which is the main source of methane emissions from landfills. Anaerobic digestion and composting as source emission reduction strategies can significantly reduce methane generation. In contrast, the emission reduction effect of half waste is limited by insufficient infrastructure, public participation, and policy implementation in low-income provinces and middle-income provinces. The actual effectiveness of landfill renovation and LFG utilization is highly dependent on infrastructure and gas collection efficiency. In areas with weak management, there is a high risk of leakage and limited emission reduction potential (LFG).

Therefore, organic waste treatment from the source is currently the most reliable path for low-income provinces and middle-income provinces to achieve deep emissions reduction. Therefore, by mid-century, the implementation of a comprehensive and regionally differentiated mitigation portfolio would be essential to achieving substantial methane abatement and delivering short-term climate benefits.

3.4. Uncertainties and limitations

We compared landfill methane emission trends in China across different studies to assess the uncertainty. The NDRC inventory, based on a mass balance approach, assumes full methane release in the treatment year, which would overestimate emissions (NDRC, 2013, 2023). Our results, consistent with Ma et al. (Ma et al., 2024), show emissions peaking around 2019 and then declining, mainly due to increased incineration. Furthermore, both studies emphasize the significant influence of policies and regional variations on emission trends. While numerical differences exist across studies owing to variations in activity data and emission factors (R. Bian et al., 2022; Ma et al., 2024; Kang et al., 2022; Xiao et al., 2021), most studies agree on a four-phase pattern: rapid growth, slower growth, peak, and sharp decline.

In this study, we apply the FOD model to estimate methane emissions from landfilled MSW in China for the year 2021. Using the error propagation method, we systematically assess how uncertainties in key input parameters influence overall emission estimates. According to the model structure, emissions in 2021 result primarily from MSW landfilled between 2002 and 2021. Each year's contribution is governed by multiple parameters, including landfilled MSW volume, MCF, DOC, DOC\(_f\), F, and OX.

Firstly, within each year, we apply Rule A to combine the relative uncertainties of multiplicative parameters. Then, treating emissions from different years as independent, we apply Rule B to aggregate their effects over time. This hybrid approach allows for a more accurate representation of both parameter interaction and time-accumulated uncertainty. Based on this methodology, the estimated uncertainty in methane emissions from Chinese MSW landfills in 2021 is approximately \(\pm 39\%\). This level of uncertainty is consistent with expectations for greenhouse gas inventories in developing countries, especially in the context of limited empirical data for key parameters.

It is important to note that the reliability of uncertainty estimates is constrained by the quality of input data, particularly the reconstruction of historical landfilling activity, shifts in waste composition, and the representativeness of default emission parameters. Moreover, the error propagation method assumes independence among parameters. In reality, variables such as DOC and MCF may be correlated due to shared influencing factors (e.g., landfill technology, moisture content, compaction), which could result in underestimation of overall uncertainty.

Despite these limitations, the error propagation method offers a transparent and computationally efficient approach suitable for contexts with limited data availability. Future research should aim to improve the spatial and temporal resolution of key parameters and explore more robust methods, such as Monte Carlo simulations and Bayesian inference, to capture complex parameter dependencies and better characterize uncertainty structures in emission modeling.

4. Conclusions and implications

4.1. Conclusions

This study developed a provincial-level inventory of methane from landfills in China from 2003 to 2021 using a bottom-up approach. The results showed that national methane increased from 1.0 Mt in 2003 to 1.8 Mt in 2019, before declining to 1.6 Mt in 2021, primarily due to the widespread adoption of waste incineration technologies. Spatially, only the eastern China exhibited a consistent decline in methane emissions,

## Page 10

while methane emissions in other regions continued to rise. To project future emission trajectories, panel data regression model was employed, incorporating population and GDP per capita forecasts under five SSPs. The results suggested that cumulative methane from landfills in China could reach 29.10 to 30.00 Mt between 2022 and 2050, posing a significant challenge to achieving both national and global climate targets.

Based on the BAU scenario, the effectiveness of individual mitigation strategies by mid-century was ranked as follows: organic waste treatment (58%), half waste (50%), LFG utilization (44%), and landfill renovation (33%). Integrated mitigation strategy integrating technological interventions, behavioral changes, and policy innovations was projected to reduce methane by up to 88.4%. Spatial heterogeneity analysis reveals that half waste policies are most effective in high-income provinces, while organic waste treatment offers the greatest mitigation potential in low-income regions. These findings underscore the urgent need for coordinated, forward-looking strategies to curb methane from the waste sector.

4.2. Implications

Methane mitigation strategies should align with China's social, economic, and technological conditions. Reducing waste at the source, such as minimizing food waste and limiting the use of disposable plastic products, offers substantial mitigation potential but depends on long-term shifts in consumer behavior and public awareness to foster sustainable consumption patterns. Regionally differentiated policies are essential for maximizing mitigation effectiveness. In high-income provinces, strong regulatory enforcement of waste management policies enables half waste strategies to yield significant short-term benefits. This approach aligns with China's recent policy direction of promoting zero-waste cities and could achieve source reduction through mandatory classification and disposal restrictions. These measures could be integrated into regulations and supported by incentive policies to promote sustainable waste management.

Conversely, in low-income and middle-income provinces, where organic waste comprises a larger share of MSW and landfilling remains prevalent, promoting composting and anaerobic digestion technologies could unlock considerable mitigation potential. Such technologies are well suited to regional conditions, while also generating rural employment opportunities and renewable energy benefits, thereby advancing both waste management and sustainable development.

Improving waste sorting and treatment practices also plays a critical role in reducing methane emissions from already generated MSW. For end-of-pipe solutions, LFG combustion, power generation, and purification offer dual benefits, that is, climate mitigation through reduced GHG emissions and economic returns through resource recovery. Moreover, promoting LFG energy projects through policy instruments such as electricity price subsidies, combined with broader policy support and market mechanisms, can effectively accelerate the implementation and application expansion of technology. Finally, advancing collaborative efforts to reduce both methane and co-emitted pollutants such as hydrogen sulfide can deliver significant environmental benefits for local communities and contribute to global climate goals. These co-benefits help increase public and policymaker acceptance, ultimately facilitating broader implementation of methane mitigation strategies.

CRediT authorship contribution statement

Weijie Liu: Writing – original draft, Visualization, Methodology, Investigation, Data curation, Conceptualization. Nan Li: Visualization, Methodology, Investigation, Data curation. Liying Liu: Writing – review & editing, Validation, Supervision, Funding acquisition. Peng Gao: Investigation, Formal analysis. Xiaojing Di: Methodology, Data curation. Gang Kevin Li: Writing – review & editing, Methodology, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing for financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This work was supported by the National Natural Science Foundation of China (Grant No. 22078054), and the GuangDong Basic and Applied Basic Research Foundation (Grant No.2022A1515140087).

Supplementary materials

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2025.108625.

Data availability

Data will be made available on request.

References

Abushammala, M.F.M., Basri, N.E.A., Irwan, D., Younes, M.K., 2014. Methane oxidation in landfill cover soils: a review. Asian J. Atmos. Environ. 8 (1), 1-14. https://doi.org/10.5572/ajae.2014.8.1.001. 
Adelodun, B., Kim, S.H., Choi, K.S., 2021. Assessment of food waste generation and composition among Korean households using novel sampling and statistical approaches. Waste Manag 122, 71-80. https://doi.org/10.1016/j.wasman.2021.01.003. 
Barra, C., Falcone, P.M., 2023. Cross country comparisons of environmental efficiency under institutional quality: evidence from European economies. J. Econ. Stud. 51 (9), 75-111. https://doi.org/10.1108/jes-05-2023-0264. 
Bertolino, A.M., et al., 2023. A matter of energy injustice? A comparative analysis of biogas development in Brazil and Italy. Energy Res. Soc. Sci. 105, 103278. https://doi.org/10.1016/j.erss.2023.103278. 
Bian, R., et al., 2022a. Greenhouse gas emissions from waste sectors in China during 2006-2019: implications for carbon mitigation. Process Saf. Environ. Prot. 161, 488-497. https://doi.org/10.1016/j.psep.2022.03.050. 
Bian, R., et al., 2022b. Influence of the classification of municipal solid wastes on the reduction of greenhouse gas emissions: a case study of Qingdao City. China. J. Clean. Prod. 376, 134275. https://doi.org/10.1016/j.jclepro.2022.134275. 
Bo-Feng, C., et al., 2014. Estimation of methane emissions from municipal solid waste landfills in China based on point emission sources. Adv. Clim. Chang. Res. 5 (2), 81-91. 
Breitenmoser, L., et al., 2019. Anaerobic digestion of biowastes in India: opportunities, challenges and research needs. J. Environ. Manage. 236, 396-412. https://doi.org/10.1016/j.jenvman.2018.12.014. 
Cai, B., et al., 2018. CH4 mitigation potentials from China landfills and related environmental co-benefits. Sci. Adv. 4 (7), eaar8400. https://doi.org/10.1126/sciadv.aar8400. 
Chen, C.-C., et al., 2012. Uncertainty analysis for evaluating methane emissions from municipal solid waste landfill in Beijing. J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Huazhong J. Hu

## Page 11

The document is a collection of references to various academic papers and articles related to the topic of "The European Parliament and the Council of 19 November 2008 on Waste and Repealing Certain Directives." The references are organized by the year 2018, and each reference includes the title, author(s), and a brief summary of the content.

