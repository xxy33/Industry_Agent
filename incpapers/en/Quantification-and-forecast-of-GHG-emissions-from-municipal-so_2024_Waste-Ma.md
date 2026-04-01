## Page 1

Quantification and forecast of GHG emissions from municipal solid wastes by multi-expression programming method

Yuan-Yuan Luo, Yi-Xin Yang, Sheng Zhou, Long-Long Meng, Bate Bate

Institute of Geotechnical Engineering, Zhejiang University, Hangzhou, China

ABSTRACT

The municipal solid waste (MSW) management is significantly contributing to global greenhouse gas (GHG) emissions. Analyzing the emission pattern of GHGs from MSW is essential for formulating appropriate carbon mitigation policies. Based on IPCC Models, GHG emissions from MSW were calculated in Chinese provinces from 2004 to 2021 by landfilling and incineration operations, separately. Landfilling and incineration generated approximately 1271 MtCO₂-eq and 198 MtCO₂-eq from 2004 to 2021, respectively. GHG emissions from landfilling increased from 2004 to 2020 and declined in 2021, while GHG emissions from incineration demonstrated an increasing trend with three distinct growth stages. A panel regression model was then employed to identify the key factors influencing GHG emissions. GDP and population are positively related to GHG emissions from landfills, while PCCE is negatively related to GHG emissions from landfills. GDP and PCCE have a positive impact on GHG emissions from incineration, while population showed no significant impact. Multi-expression programming was used to develop an explicit model, forecasting GHG emissions from MSW by 2030. From 2022 to 2024, GHG emissions from landfills will quickly decrease, while GHG emissions from incineration will rapidly increase. Subsequently, the GHG emission rate of incineration will slow down, and GHGs from landfilling will slowly decrease due to no MSW for landfill disposal. The methods and results provide insightful information for policy-makers and waste management sector.

1. Introduction

The increasing intensity of greenhouse effect is one of the key global concerns. In 2022, global greenhouse gas (GHG) emissions reached a record high of 57.4 gigatons of CO₂ equivalent (GtCO₂-eq), growing by 37.3 % percent (15.6 GtCO₂-eq) from 2000 (UNEP, 2023). Energy, industry, and agricultural sectors are recognized as the primary contributors to GHG emissions, accounting for more than half of the global GHG emissions (Ritchie, 2020). In recent years, municipal solid waste (MSW) management have also emerged as one of the major sources of GHG emissions. In 2016, an estimated 1.6 GtCO₂-eq GHG emissions were generated from MSW management, accounting for about 5 percent of global emissions (Kaza et al., 2018). Moreover, MSW management alone could potentially contribute to 18 % of the 2012 Kyoto GHG reduction target set for the original 15 member states of the EU (ISWA, 2009). Therefore, MSW management is one of the focus areas for the mitigation of GHG emissions to achieve the temperature goal of the Paris Agreement (Bian et al., 2022; Xiao et al., 2021).

Landfilling and incineration dispose of over 90 % of MSW in China (NBS, 2021). Since the “zero waste city” policy issued by Chinese government in 2020, incineration has become the primary method for MSW disposition in China. Given the featuring composition of MSW, incineration produces only 30 %-40 % of GHGs as compared with landfill (Liu et al., 2021; Wang & Geng, 2015). Historically, however, MSW was primarily landfilled or even stored in unregulated dump piles without proper liners or environmental protection methods, which decomposes over time and releases GHGs up to 100 years (Kaufman et al., 2008). Therefore, it is necessary to learn about the emission pattern of GHGs of MSW in China in order to make appropriate carbon mitigation policies of MSW management.

IPCC (Intergovernmental Panel on Climate Change) recommended method has been widely used to calculate GHG emissions of MSW (Babel & Vilaysouk, 2016; Chandra, Ganguly, & Parmar, 2023; Kwon, Choi, & Jang, 2023; Otero Meza et al., 2023; Zhou & Zhang, 2022). Devadoss et al. (2021) used IPCC method (2006) to calculate GHG emissions from MSW management, and found that 0.69 MtCO₂-eq of GHG emissions were released in 2016 from solid waste disposal sites. Kang et al. (2022) used the IPCC method to calculate the GHG emissions from MSW treatment in 294 prefecture-level cities in China from 2006 to 2019 and found that the GHG emissions of MSW increased from 39.24 Mt to 128.81 MtCO₂-eq. Qu et al. (2019) simulates the trends of methane emissions in Chinese Cities from 2015 to 2050 by coupling the IPCC method with the system dynamics (SD) model. Maria, Göis, & Leitao (2020) evaluate the carbon footprint related to MSW in Luanda based on the guidelines of the IPCC and the GHG Protocol. The IPCC method for estimating CH₄ emissions from landfills is the First Order Decay (FOD)

## Page 2

method based on the physicochemical properties of MSW, such as waste composition, water content, reaction constant and degradable organic carbon content. Similarly, the IPCC method for estimating \(CO_2\) emissions from MSW incineration is based on an estimate of the fossil carbon content in the combusted MSW, multiplied by the oxidation factor, and the conversion of the product to \(CO_2\). However, the parameters used in IPCC Models requires a large number of on-site samples, time-consuming laboratory tests and expensive cost for experimental apparatus, thus it is significant to develop a mathematical model between easily obtainable parameters and GHG emissions of MSW.

Urban growth, changing lifestyles, and improved living standards have increased Chinese MSW volumes at an average annual rate of 5.4% since the 1980 s (Wang & Geng, 2015). The rise in MSW volumes directly contributes to increased GHG emissions from MSW management sector. Additionally, due to uneven economic development across regions in China, the eastern China are more economically developed compared to the western China, leading to an “east high, west low” geographical pattern of GHG emissions from MSW management (Chen et al., 2023; Zhao et al., 2023). The analysis of the influence of socioeconomic indicators on GHG emissions from MSW management is of significant importance in improving existing methods and accurately predicting GHG emissions.

Multi-expression programming (MEP) is a branch of genetic programming (GP), first proposed by Romanian scholar Mihai Oltean in 2003 (Oltean & Grosan, 2003), and has been successfully applied to the fields of energy (Fallahpour et al., 2021; Nazir et al., 2023), economics (Abraham et al., 2005; Divsalar et al., 2012; Fallahpour, Olugu, & Musa, 2017), civil engineering (Alaskar et al., 2023; Alavi et al., 2010; Chu et al., 2021; Gandomi et al., 2015; Zhang & Xue, 2022), and medicine (Diosan & Andreica, 2015; Yaghouby et al., 2012) in recent years. MEP can use simple coding techniques to represent a variety of complex structures, and then establish accurate mathematical models that reflect the relationship among the input and output variables. Using the MEP to establish a mathematical model between socio-economic indicators and GHG emissions of MSW effectively solves the difficulty in obtaining physicochemical parameters of MSW and allows for estimating the future trend of GHG emissions based on socio-economic development.

In this paper, we will 1) calculate the historical GHG emissions from landfilling and incineration in China; 2) analyze the influence of socioeconomic indicators on GHG emissions of MSW; and 3) use MEP to develop a mathematical model of the MSW GHG emissions with the population, GDP, and resident consumption level, and utilize the model to make a forecast of the MSW's GHG emissions by 2030.

2. Data sources and research methods

2.1. Data sources

This paper collected panel data from 2004 to 2021 on China and its provinces, as well as physicochemical parameters of MSW. The Taiwan, Hong Kong and Macao are excluded from the study owing to data availability. All data are from the National Bureau of Statistics of China (NBS, 2021) and literature research. An overview of the data used in this paper is shown in Table 1.

2.2. Calculation methodology of GHG emissions

2.2.1. Landfill

The method used to calculate GHG emissions from landfills is the First Order Decay (FOD) method, as recommended by the IPCC 2006. This method assumes that \(CH_4\) is generated from the decomposition of degradable organic components (degradable organic carbon, DOC) in the MSW. The decay of DOC is a slow process that continues for several decades, resulting in the ongoing generation of \(CH_4\) long after MSW are landfilled. If conditions are constant, the rate of \(CH_4\) production depends solely on the amount of carbon remaining in the MSW. The equations of the method are shown in (1)-(2):

\[
CH_4 \text{ Emissions} = \left[ \sum_{i}^{T} \sum_{x} MSW_{1i} \cdot WF_{x,i} \cdot DOC_{x} \cdot DOC_{f,x} \cdot e^{-k_{x} \cdot (T-i)} \right] \cdot (1 - e^{-k_{x}}) \cdot MCF \cdot F \cdot 16/12 \cdot (1 - R) \cdot (1 - OX)
\]

(1)

\[
CO_2 \text{ Emissions} = CH_4 \text{ Emissions} \cdot GWP_{CH_4}
\]

(2)

Where: \(T\) = inventory year; \(i\) = the first year MSW deposited in sanitary landfill; \(x\) = MSW category or type/material. The values of each parameter in Eq. (1)-Eq. (2) are shown in Table S1 - Table S3 in the text.

## Page 3

Supplementary 1.  

### 2.2.2. Incineration

The IPCC2006 recommended method was used to calculate the GHGs from MSW incineration. Generally, there are three GHGs produced from incineration: carbon dioxide (CO₂), CH₄ and nitrous oxide (N₂O), and the CO₂ emissions from MSW incineration far exceed CH₄ and N₂O emissions. According to the IPCC guidelines, the rate of CO₂ production depends solely on the amount of fossil carbon in the MSW. The equations of the method are shown in (3)-(6):

\[
\begin{align*}
CO_2 \text{ Emissions} &= MSW_2 \cdot \sum_x (WF_x \cdot dm_x \cdot CF_x \cdot FCF_x \cdot OF_x) \cdot 44/12 \\
& \quad \text{(3)}
\end{align*}
\]

\[
\begin{align*}
CH_4 \text{ Emissions} &= (MSW_2 \cdot EF_1) \cdot 10^{-6} \\
& \quad \text{(4)}
\end{align*}
\]

\[
\begin{align*}
N_2O \text{ Emissions} &= (MSW_2 \cdot EF_2) \cdot 10^{-6} \\
& \quad \text{(5)}
\end{align*}
\]

\[
\begin{align*}
N_2O \text{ Emissions} &= N_2O \text{ Emissions} \cdot GWP_{N_2O} \\
& \quad \text{(6)}
\end{align*}
\]

Where: \(x = \text{MSW category or type/material}; 10^{-6} = \text{conversion factor from kilogram to gigagram. The values of each parameter in Eq. (3)-Eq. (6) are shown in Table S5 - Table S7 in Supplementary 1.} \)

### 2.3. Panel regression model

A regression analysis between GHG emissions from MSW and GDP, population and PCCE in 31 provinces from 2004 to 2021 was conducted to investigate the impact of demographic and economic factors on the GHG emissions from MSW (panel data worksheet in Supplementary 2).

#### 2.3.1. Variables selection

GHG emissions from landfills and incineration are selected as explained variables, respectively. MSW landfilling and incineration accounted for over 90% of GHG emissions in MSW disposal sector. Specifically, MSW landfilling constituted the primary source of GHG emissions, with the emission from landfills decreasing from a peak of 93.5% in 2002 to 65.8% in 2017, while MSW incineration witnessed a rapid increase from less than 3.0% in 2002 to 32.8% in 2017 (Zhao et al., 2020).

Population, GDP, and PCCE are selected as explanatory variable. GHG emissions from MSW are positively correlated with the MSW generation, which is a byproduct of human activities. Worldwide, MSW generated per person per day averages 0.74 kg, with a wide range from 0.11 to 4.54 kg (Kaza et al., 2018). Expect to population, GDP and PCCE are also the two compelling factors affecting MSW generation (Masebinu et al., 2017). Despite high-income countries only account for 16 percent of the world's population, about 34 percent of the world's waste generated by them (Kaza et al., 2018).

The descriptive statistics of variables are shown in Table S8 in Supplementary 1.

#### 2.3.2. Model specifications

Considering the potential presence of heteroskedasticity and autocorrelation among the disturbance terms, this study employed long panel regression to construct models depicting the influence of GDP, population and PCCE on the GHG emissions of MSW landfilling (Model 1) and incineration (Model 2), represented by Eqs. (7) and (8):

\[
\begin{align*}
Y_{lit} &= \beta_0 + \beta_1 GDP + \beta_2 Population + \beta_3 PCCE + \epsilon_{lit} \\
& \quad \text{(7)}
\end{align*}
\]

\[
\begin{align*}
Y_{lit} &= \alpha_0 + \alpha_1 GDP + \alpha_2 Population + \alpha_3 PCCE + \epsilon_{lit} \\
& \quad \text{(8)}
\end{align*}
\]

where: \(\beta_0\) and \(\alpha_0\) are intercept, \(\beta_1 / \alpha_1\) represents the influence degree of GDP on GHG emissions of landfill/incineration, \(\beta_2 / \alpha_2\) represents the influence degree of population on GHG emissions of landfill/incineration, \(\beta_3 / \alpha_3\) represents the influence degree of PCCE on GHG emissions of landfill/incineration, and \(\epsilon_{lit}\) is random error term. \(Y_{lit}\) and \(Y_{lit}\) represent GHG emissions from landfilling and incineration, respectively.

#### 2.3.3. Regression analysis

Stata 17.0 is used for regression analysis, and the process involves unit root test, cointegration test (unnecessary for stationary time series), tests for autocorrelation, heteroscedasticity and cross-sectional correlation, followed by the regression. The unit root test examines the stationarity of time series, where the existence of a unit root indicates that the time series is non-stationary, which can lead to spurious regression. Unit root test methods include LLC, HT, IPS, Breitung, Fisher-type, and Hadri LM, in which LLC, Breitung, Fisher-type, and Hadri LM are suitable for long panels and IPS is suitable for unbalanced panels. The HT test, proposed by Harris and Tzavalis (1999), is a unit root test that extends the traditional Dickey-Fuller test, designed to be applied to relatively short data sets in T (short panel) and balanced panel. The panel data used in the paper belongs to short and balanced panels, HT is selected for the test. Non-stationary time series, through differencing, can eradicate unit roots, ultimately attaining a stationary time series, and through the same number of times of differencing to obtain stationary time series referred to as the same order of integration, a prerequisite for cointegration test. Cointegration test, including Kao, Pedroni and Westerlund, is a statistical method to analyze the quantity relationship between non-stationary variables, determining whether a long-term equilibrium relationship exists among variables. Regression analysis is practically significant only if a set of variables passes the cointegration test. Tests for heteroscedasticity, autocorrelation, and cross-sectional correlation are conducted before regression to determine the methods of regression, such as OLS, PCSE, AR1. In the presence of heteroskedasticity, autocorrelation, and cross-sectional correlation, the regression result of PCSE is the most robust.

### 2.4. Multi-Expression programming method

GDP, population, resident consumption level (RCL) and policy (the ratio of the number of landfills to the number of incineration plants represents the "zero waste city" policy) are selected as input variables, and the GHG emissions from landfills and incineration are selected as output variables. RCL, similar to per capita consumption expenditure (PCCE), which both serve as important indicators for reflecting the overall consumption level of a specific area, has been confirmed to have a higher \(R^2\) when replacing PCCE in the models during the preliminary tests. Therefore, RCL replaced PCCE as the input parameter for the prediction models to improve the reliability of the models. MEP is employed to establish the mathematical model between the inputs and outputs for the prediction of GHG emissions of MSW. It is worth noting that the GHG emissions from landfills are the sum of the GHG emissions calculated in Section 3.1.1 and the GHG emissions generated by uncomposed MSW over the past 100 years within the period studied in this paper (Lou et al., 2017). The data spans from 2004 to 2021 in China (Time series data worksheet in Supplementary 2), and the descriptive statistics of variables are shown in Table S9 in Supplementary 1.

80% of the data are randomly selected as the training data and 20% as the test data. The parameter settings of MEP are shown in Table S10 and Table S11 in Supplementary 1, which have been continuously tested and adjusted to minimize the mean absolute error (MAE) in predictions.

Four statistical indexes, mean absolute error (MAE), root means square error (RMSE), mean absolute percentage error (MAPE) and coefficient of determination (R), are selected for evaluating the performance of models, as in Eqs. (8) – (11). The lower the values of MAE, RMSE, and MAPE, and the closer R is to 1, the higher the accuracy of the model. In general, R should be higher than 0.8 (Leon et al., 2023).

\[
MAE = \frac{\sum_{i=1}^{n} |t_i - o_i|}{n}
\]

## Page 4

\[
R \text{ MSE} = \sqrt{\frac{\sum_{i=1}^{n} (t_i - \bar{o}_i)^2}{n}} \quad (10)
\]

\[
R = \frac{\sum_{i=1}^{n} (t_i - \bar{t}_i)(o_i - \bar{o}_i)}{\sqrt{\sum_{i=1}^{n} (t_i - \bar{t}_i)^2(o_i - \bar{o}_i)^2}} \quad (12)
\]

where \( t_i \) is real value, \( o_i \) is predicted value based on MEP method; \( n \) is the number of samples.

3. Discussion

3.1. Historical GHG emissions from MSW

3.1.1. Annual GHG emissions

From 2004 to 2021, the annual GHG emissions from landfills exhibited an increasing trend, reaching a peak in 2020 and then declining in 2021 (Fig. 1a). Specifically, around 9 MtCO\(_2\)-eq of GHGs were emitted in 2005, while in 2020, GHG emissions exceeded 130 MtCO\(_2\)-eq, approximately 14 times the amount emitted in 2005. The emission pattern of GHGs from landfills is closely related to the volume of MSW deposited in landfills in the current year and the undecomposed legacy MSW in landfills from previous years. Before 2017, the volume of MSW showed an increasing trend and began to decrease after 2018 (Fig. 1a). However, there is a time-lag in the GHG emissions from landfills due to the undecomposed legacy MSW, indicating that the cumulative undecomposed MSW in landfills increased annually from 2004 to 2020, leading to a year-on-year increase in GHG emissions, but by 2021, the cumulative undecomposed MSW was relatively lower compared to that in 2020, resulting in a decrease in GHG emissions.

MSW landfilling generated a total of approximately 1271 MtCO\(_2\)-eq from 2004 to 2021, among which the majority of GHGs was generated by the decomposition of organic fraction, accounting for more than 75% (Fig. 1a). Waste paper follows as the second largest contributor. Furthermore, the proportion of GHG emissions from organic fraction decreases annually, while the proportion of GHGs generated by waste paper showed an increasing trend. This emission pattern is closely associated with the composition of MSW in China. Kitchen waste still occupies a significant proportion of MSW, accounting for 40%–60% (Wang et al., 2023; Zhang, Tan, & Gersberg, 2010). Additionally, the prevalence of “food waste” phenomenon in densely distributed restaurants and hotels also contributes to the large proportion of organic fractions in MSW (Cheng et al., 2012; Cheng, Liu, & Liu, 2018; Wu & Teng, 2023). However, there was a clear downward trend in proportion of organic fraction in MSW in recent years due to a shift in lifestyle and consumption patterns (Li et al., 2022). In addition, with the rapid growth of e-commerce industry, a substantial number of cardboard boxes are used for product packaging and express transportation, generating a large amount of waste paper (Kim, Kang, & Chun, 2022; Pinos, Hahladakis, & Chen, 2022; Yu et al., 2023), and consequently resulting in an increase in the proportion of waste paper in MSW. Thus, composting MSW with high proportion of organic fraction and waste paper is an effective way to reduce GHGs from MSW.

From 2004 to 2021, GHG emissions from incineration show an increasing trend, with three distinct growth stages: a slow increase from 2004 to 2011 (0.61 MtCO\(_2\)-eq per year), a moderate increase from 2012 to 2017 (1.94 MtCO\(_2\)-eq per year), and a rapid increase from 2018 to 2021 (5.12 MtCO\(_2\)-eq per year) (Fig. 1b). MSW incineration primarily produces three types of GHGs: CO\(_2\), CH\(_4\), and N\(_2\)O. Only four categories including waste paper, textile, plastics and rubber, as well as others can produce CO\(_2\) through incineration, while CH\(_4\) and N\(_2\)O are assumed to be generated by each category and are distributed according to the proportion of each component in MSW. It is noteworthy that all types of GHGs converted to CO\(_2\) equivalents. MSW incineration generated 0.64 MtCO\(_2\)-eq in 2004, and in 2021, GHG emissions reached approximately 35 MtCO\(_2\)-eq, roughly 54 times the amount in 2005. The emission pattern of GHG emissions is consistent with the trend of the volume of MSW incineration. The increase in GHGs of MSW incineration is related to the implementation of the “zero waste city” policy in China, under which an increasing proportion of MSW is treated by incineration nationwide (Meng et al., 2021).

MSW incineration generated approximately 198 MtCO\(_2\)-eq during this period (Fig. 1b). More than 85% of GHGs emitted from incineration of plastics and rubber, and the proportion is gradually increasing. This is attributed to the emergence of the express delivery industry, resulting in a large amount of one-off plastic being extensively used, such as plastic food boxes and plastic packing bags, leading to a significant amount of plastic waste. Online purchases shipped 20 billion packages in 2015, and this number continues to increase, as evidenced by the rose in online purchases from 32% in 2015 to 43% in 2018 (Escursell, Llorach-Massana, & Blanca Roncero, 2021; Monnot et al., 2019; Zhou et al., 2016). Additionally, technological advancements and economic progress have made private cars more prevalent and accessible in daily life, consequently contributing to a rise in waste rubber tires (Huang, Cao, & Li, 2012). The number of private cars in China reached 170 million in

## Page 5

2017, marking a 16.4 % increase from 2016, with an additional 24 million private cars (Huang et al., 2020). Therefore, it is evident that the use of environmentally friendly boxes in express delivery industry and the recycling of waste rubber can effectively mitigate emissions.

The specific GHG emissions of each type of MSW of each province in each year were provided in GHG emissions in 31 province worksheet in Supplementary 2.

3.1.2. Spatiotemporal characteristics of GHG emissions

The GHG emissions from landfills in 31 provinces during 2005–2021 are illustrated in Fig. 2a. From a temporal perspective, the GHG emissions of each province have increased significantly from 2005 to 2021. In 2005, the GHG emissions of 31 provinces were less than 3 MtCO₂-eq, with Tibet, Xinjiang, Qinghai, Gansu, Ningxia, and Inner Mongolia emitting less than 0.1 MtCO₂-eq each. However, in 2021, the GHG emissions of more than 20 provinces have already exceeded 3 MtCO₂-eq. Notably, Guangdong province recorded an emission of over 20 MtCO₂-eq in that year, which is more than twice the total GHG emissions from 31 provinces in 2005. From a spatial perspective, the southeastern provinces emitted much more GHGs compared to northwestern provinces. The 31 provinces are categorized into two parts, the northwest group and the southeast group, as shown in Table S12 in Supplementary 1. In the four years depicted in Fig. 3, the total GHG emissions of the northwest group are 1.6 MtCO₂-eq, 10.0 MtCO₂-eq, 21.5 MtCO₂-eq, and 33.3 MtCO₂-eq, while those of the southeast group are 7.4 MtCO₂-eq, 39.4 MtCO₂-eq, 71.6 MtCO₂-eq, and 97.1 MtCO₂-eq. During the same time frame, the GHG emissions of the southeast group were about 3–5 times more than those of the northwest group.

The GHG emissions from incineration in 31 provinces during 2004 to 2021 are shown in Fig. 2b. From a temporal perspective, the GHG emissions of 31 provinces also show an increasing trend from 2005 to 2021. In 2005, GHG emissions of each province were below 0.4 MtCO₂-eq. However, by 2021, GHG emissions in approximately 4/5 of the provinces have surpassed 0.4 MtCO₂-eq, and especially, Guangdong, Shandong, Jiangsu, Zhejiang, and Sichuan have emitted over 2 MtCO₂-eq. From a spatial perspective, GHG emissions of coastal provinces were significantly more than that of the other provinces. The GHG emissions of six coastal provinces, including Shandong, Jiangsu, Zhejiang,

## Page 6

Shanghai, Fujian, and Guangdong, accounted for approximately half of the total emissions. In recent years, the government has issued provincial-scale “zero waste city” construction programs in eight provinces: Tianjin, Shanghai, Jiangsu, Zhejiang, Shandong, Hainan, Chongqing and Hubei. Moreover, Sichuan and Chongqing have jointly promoted “zero waste city” pilot construction in the cheng-yu region’s Twin Cities Economic Circle. These policies have driven the transition of MSW treatment methods from landfill to incineration. It can be observed that the GHG emissions growth rates from incineration in the aforementioned provinces have been relatively rapid compared to other provinces.

3.2. Impact of demographic and economic factors

3.2.1. Unit root test

The unit root test results show that \(CO_2\) landfill, \(CO_2\) incinerate, GDP, population and PCCE are integrated of order one (Table S13 in Supplementary 1). In the HT unit root test, the original sequences of five variables cannot reject the null hypothesis, indicating the presence of unit roots, rendering the five variables as non-stationary sequences. However, the first-order differential sequences of the five variables reject the null hypothesis at the significance level of 0.01, suggesting that the first-order differential sequences of the five variables are stationary, thus indicating that the five variables are integrated of order one.

3.2.2. Cointegration test

Model 1 and Model 2 both passed cointegration test (Table S14 in Supplementary 1). Model 1, including variables of \(CO_2\) landfill, GDP, population, and PCCE, passed the Kao, Pedroni, and Westerlund cointegration tests at the 0.05 significance level, indicating a long-term equilibrium relationship between GHG emissions from landfills and population, GDP, and PCCE. Likewise, Model 2, including variables of \(CO_2\) landfill, GDP, population, and PCCE, exhibits the similar results, which suggests a long-term equilibrium relationship between GHG emissions from incineration and the aforementioned factors.

3.2.3. Regression

The results of the tested for autocorrelation, heteroscedasticity and cross-sectional correlation revealed the presence of autocorrelation and heteroscedasticity in Model 1, as well as autocorrelation, heteroscedasticity and cross-sectional correlation in Model 2. Therefore, the use of PCSE method for regression ensures the most robust results.

To specifically discuss the impact of GDP, population, and per capita consumption expenditure on GHG emissions generated by MSW, this paper categorizes the most impacted provinces into six zones: A (orange), B (blue), C (red), D (green), E (yellow), and F (purple), as shown in Fig. 2a and b. A: Hunan, Hubei, Henan, Shandong, Sichuan, and Guangdong; B: Zhejiang and Jiangsu; C: Beijing, Shanghai; D: Xinjiang, Tibet, Qinghai, Inner Mongolia, Gansu, Ningxia, E: Jiangsu, Zhejiang, Guangdong, Shandong, Zone F: Beijing, Shanghai, Hunan, Hubei.

According to the PCSE regression results of Model 1 in Table 2, GDP and population are positively related to GHG emissions from landfills, while PCCE is negatively related to GHG emissions from landfills. The increasing GDP and population stimulate increasing volume of MSW, thereby the GHGs from landfilling increase. However, high PCCE usually represents developed economic region, where the disposal method of MSW is beginning to shift from landfilling to incineration, causing the GHGs from landfilling decrease. The spatiotemporal characteristics of GHG emissions from landfills in 31 provinces, as depicted in Fig. 2a, validate the influence of these factors. The population and GDP of provinces in A rank within the top 10 across China, thus the GHG emissions of provinces in A significantly surpass those of other provinces (Fig. 2a). Although provinces in B also ranking within the top 10 in terms of population and GDP, the high PCCE prevents GHG emissions of provinces in B from exceeding those of provinces in A. In C provinces, despite a high GDP, the relatively low population leads to comparatively lower GHG emissions from landfills compared to A provinces. Provinces in D exhibit relatively lower population and GDP compared to those in Zones A, B, and C, resulting in the lowest carbon emission.

Table 2
Regression results of Model 1.

| GDP (β₁) | OSL | PCSE |
|----------|-----|------|
| Population (β₂) | 7.261** | 7.261** |
| | (3.183) | (0.612) |
| | 24.609** | 24.609** |
| | (10.268) | (1.261) |
| Per capita consumption expenditure (β₃) | -9.594* | -9.594** |
| | (5.117) | (0.839) |
| t | 176.696** | 176.696** |
| | (65.893) | (12.743) |
| _cons (β₀) | -3.0e+03* | -3.0e+03** |
| | (1598.067) | (215.666) |
| N | 558.000 | 558.000 |
| r² | 0.933 | 0.933 |
| ar² | 0.929 | 0.929 |
| year | yes | yes |
| provin | yes | yes |

Standard errors in parentheses. * \(p < 0.1\), ** \(p < 0.05\), *** \(p < 0.01\).

## Page 7

Based on the PCSE regression results of Model 2 in Table 3, it can be observed that GDP and PCCE have a positive effect on GHG emissions from incineration, while the effect of population on GHG emissions from incineration is insignificant. The GHGs from incineration are associated with the proportion of the MSW sent to incineration plants. With the increase in GDP and PCCE, the proportion of MSW incineration surges, leading to an increase in GHG emissions from incineration (Fig. S1). However, in populous provinces, despite of large volume of MSW produced by residents, small proportion of MSW incineration limited the GHG emissions from incineration. The spatiotemporal characteristics of GHG emissions from incineration in 31 provinces, as depicted in Fig. 2b, validate the influence of these factors. The provinces in E, with high GDP and PCCE, exhibit high GHG emissions from incineration. On the contrary, the provinces in D have low GDP and PCCE, and their GHG emissions from incineration are the lowest. Additionally, in Zone F, GHG emissions of Beijing and Shanghai are essentially at the same level as those of Hunan and Hubei. However, the population of Hunan and Hubei is about three times that of Beijing and Shanghai, so it is clear that population has no impact on GHG emissions from incineration.

3.3. Prediction of GHG emissions

3.3.1. The mathematical models generated by MEP

The best structured MEP is selected for decoding to obtain the optimal mathematical models, as shown in Eqs. (13)-(14), where (13) is the model for prediction GHG emissions from landfills (Mt) (Model A) and (14) is the model for prediction GHG emissions from incineration (Mt) (Model B). The models contain four independent variables, \(x_0\) is the GDP (trillion RMB), \(x_1\) is the population (hundred million people), \(x_2\) is the RCL (one thousand RMB), and \(x_3\) is the ratio of the number of landfills to the number of incineration plants, which represents the “zero waste city” policy.

\[
\text{Landfill} = x_0 + x_1 + x_2 - x_3 + \frac{x_0}{x_2} - \frac{x_2^2}{x_1 \cdot e^{x_3}} \quad (13)
\]

\[
\text{Incineration} = \frac{x_0 - x_1 + 1}{\sqrt[4]{x_1} + x_3} - \frac{x_2}{(x_2 - e^{\sqrt{x_1} + x_3}) \cdot (2x_1 - \sqrt[4]{x_1})} \quad (14)
\]

3.3.2. Model evaluation

Four statistical indexes showed in Eqs. (9)-(12) were calculated to evaluate the accuracy of the predicted models. As shown in Fig. 5, for Model A, the R, MAE, RMSE, and MAPE for training set are 0.9998, 1.0513, 1.4879 and 0.0120, respectively, and those for testing set are 0.9999, 0.4397, 0.5253 and 0.0057. Regarding Model B, the R, MAE, RMSE and MAPE for the training set are 0.9997, 0.2644, 0.3391 and 0.0779, and those for the test set are 0.9994, 0.2311, 0.2502 and 0.0453.

Table 3
Regression results of Model 2.

| GDP (\(a_1\)) | OSL | PCSE |
|--------------|-----|------|
| Population (\(a_2\)) | 3.405*** | 3.405*** |
|              | (0.533) | (0.178) |
| Per capita consumption expenditure (\(a_3\)) | 0.080 | 0.080 |
|              | (1.011) | (0.780) |
|              | 2.007** | 2.007** |
|              | (1.010) | (0.542) |
|              | -27.399** | -27.399** |
|              | (10.519) | (6.484) |
|              | -664.059** | -664.059** |
|              | (258.777) | (141.077) |
|              | 558.000 | 558.000 |
|              | 0.912 | 0.912 |
|              |       |      |
|              | Yes | yes |
|              | Yes | yes |
|              |       |      |

Standard errors in parentheses.  
\(*p < 0.1\), \(**p < 0.05\), \(***p < 0.01\).

The values of R for both the training and test sets are close to 1 in the two models, indicating a high correlation between predicted values and true values. The values of MAE, RMSE and MAPE are low and are similar for both the training and test sets, indicating that the proposed model has a very good predictive ability (low values) and generalization ability (similar values) (Bagheri et al., 2013).

3.3.3. Sensitivity analysis

A sensitivity analysis, shown in Eq. (16), was conducted to better understand the contribution of the four input variables to the model prediction (Wang & Yin, 2020). The closer the sensitivity is to 1, the greater the influence of the variable on GHG emissions prediction. As depicted in Fig. 4, for Model A, the contribution of GDP, RCL, population, and policy decreases in order, while for Model B, the contribution of RCL, GDP, population, and policy decreases in order. For both two prediction models, GDP, population, and RCL have a significant impact on MSW GHG emissions, while the impact of policy on MSW GHG emissions is relatively smaller compared to the other three factors.

\[
\text{Sensitivity} = \frac{\sum_{i=1}^{n} (x_i a_i)}{\sqrt{\sum_{i=1}^{n} x_i^2 \sum_{i=1}^{n} a_i^2}}
\quad (16)
\]

Where \(x_i\) is a specific input variable, \(a_i\) is the predicted output values using the proposed prediction models; \(n\) is the number of the group of input data (\(n = 18\)).

3.3.4. Forecast

The performance of the two models has been evaluated previously, demonstrating their precise prediction ability of GHG emissions from MSW. The MSW GHG emissions by 2030 are predicted under two scenarios based on Model A and Model B (Figs. S2-S5 in Supplementary 1). In Scenario 1, the input parameters are presumed to exhibit linear changes, drawing from the growth rates observed between 2017 and 2022. Notably, the average annual growth rates of population, GDP, RCL, and policy (the ratio of landfills to incineration plants) in China are 0.0233 hundred million people per year, 7.4538 trillion RMB per year, 1.7862 thousand RMB per year, and -0.3203 per year, respectively. In Scenario 2, the prediction of input parameters employs the autoregressive integrated moving average (ARIMA) model, capturing nonlinear changes. In two scenarios, GHG emissions from landfills will dramatically decrease and GHG emissions from incineration will rapidly increase from 2022 to 2024 (Fig. 5). This change is attributed to the implementation of the “zero waste city” policy, resulting in a decreased proportion of MSW sent to landfills and a continued rise in the

Fig. 4. Sensitivity analysis of input variables on prediction of GHG emissions.

## Page 8

proportion of MSW incineration. From 2025 to 2030, GHG emissions from incineration continue to rise, while emissions from landfills continue to decrease, albeit at a slower rate compared to the period from 2022 to 2024. By 2025, the landfill-to-incineration ratio reaches 0, signifying a complete cessation of MSW landfill disposal, while the proportion of MSW undergoing incineration gradually stabilizes. Consequently, GHG emissions from landfills will be solely generated by legacy MSW, continuing to emit CH₄ over the next few decades due to the slow decay of DOC. However, as the degradable carbon in MSW is consumed by the bacteria responsible for decay, CH₄ emissions will gradually decline. Meanwhile, GHG emissions from incineration will increase at a relatively stable rate in the absence of emerging MSW disposal technologies.

The difference between the two scenarios is evident in GHG emissions from landfills, with Scenario 2 exhibiting a reduction in 2024 that is 1.75 times greater than that of Scenario 1, and in 2030, GHGs from landfilling being lower than those from incineration in Scenario 2, while they are higher than incineration in Scenario 1. The variation arises from the predicted input parameters, where the trends of GDP, population, and policy are consistent in two scenarios, except for the population trend, which is opposite (Figs. S2-S5 in Supplementary 1). Population has a positive impact on GHGs from landfilling and an insignificant effect on GHGs from incineration. Therefore, the trends in GHG emissions from incineration is comparable in two scenarios. However, the declining population trend accelerates the reduction of GHGs from landfilling in Scenario 2, while in Scenario 1, the increasing population trend slows down the decrease of GHGs from landfilling.

Technologies advance and innovation in MSW disposal is a potential factor that can significantly change the future trends of GHG emissions from MSW. For illustration the GHGs reduction effects by new technologies, GHGs generated from 1 g MSW by plasma gasification was compared to that by incineration. Plasma gasification is an innovative method for disposing of many biomass and various types of harmful wastes, successfully converting various industrial, medical, low-grade coals, various biomass types into syngas that mainly comprise carbon dioxide, hydrogen, and low carbon monoxide levels (Chai et al., 2020; Mukherjee et al., 2021). Chai et al. (2020) found that the gaseous products produced from a mix of pure low-density polyethylene and pine sawdust with the new catalyst Ni-CaO-C under optimal operating conditions exhibited high H₂ production (86.74 mol% and 115.33 mmol/g) and low CO₂ concentration (7.31 mol%), indicating that 1 g of the mixture generated 0.43 mg CO₂. It is worth noting that the incineration of 1 g MSW produces 0.14 g CO₂, which is over thirty thousand times that produced during plasma gasification. However, due to the complexity, high costs, and limited operational feasibility, widespread adoption of this technology in China in the near future will be challenging. Yet, as the technology matures and costs decrease, its nationwide implementation promises a substantial reduction in future GHG emissions.

4. Conclusion

To assess potential of MSW management sector for carbon mitigation, this paper calculated the historical GHG emissions of MSW from 2004 to 2021, analyzed the influence of GDP, population and PCCE on GHG emissions of MSW, and developed a mathematical model to forecast of future emissions. The main findings include:

(1) From 2004 to 2021, the annual GHG emissions from landfills exhibited an increasing trend, peaking in 2020 and declining in 2021. Landfills generated approximately 1271 MtCO₂-eq during this period, with over 75% of GHGs emitted from the organic fraction. GHG emissions from incineration demonstrated an increasing trend with three distinct growth stages. MSW incineration generated about 198 MtCO₂-eq from 2004 to 2021, with over 85% of GHGs emitted from plastics and rubber, and its proportion gradually increased over time. GHG emissions of MSW in China show an increasing trend and exhibit an “east high, west low” geographical pattern, which means provinces in the southeast emitted more GHG emissions than those in the northwest.

(2) GDP and population are positively related to GHG emissions from landfills, while PCCE is negatively related to GHG emissions from landfills. GDP and PCCE have a positive impact on GHG emissions from incineration, while the impact of population on GHG emissions from incineration is insignificant.

(3) A mathematical model was developed to predict GHG emissions of MSW. Under two scenarios, GHG emissions from landfills will dramatically decrease, and GHG emissions from incineration will rapidly increase from 2022 to 2024. From 2025 to 2030, GHG emissions from incineration continue to rise, while emissions from landfills continue to decrease, albeit at a slower rate compared to the period from 2022 to 2024.

(4) This study initially found that MSW classification, recycling of waste such as paper, plastic and rubber, composting organic waste, and the use of environmentally friendly packaging boxes can effectively mitigate emissions.

**CRediT authorship contribution statement**

Yuan-Yuan Luo: Conceptualization, Original idea, Software, Methodology, Writing – original draft. Yi-Xin Yang: Literature reviewing, Draft revising. Sheng Zhou: Literature reviewing, Draft revising. Long-Long Meng: Software. Bate Bate: Original idea, Funding acquisition, Advising, Draft revising.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence

## Page 9

the work reported in this paper.  
Data availability  
Data will be made available on request.  
Acknowledgement  
This research was financially supported by the National Natural Science Foundation of China (Award No.: 42177118). The authors would like to acknowledge the MOE Key Laboratory of Soft Soils and Geoenvironmental Engineering. The authors also thank the reviewers for the positive and constructive comments regarding our paper.  
Appendix A. Supplementary material  
Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2024.07.027.  
References  
Abraham, A., Grosan, C., Han, S. Y., & Gelbukh, A. (2005). Evolutionary multiobjective optimization approach for evolving ensemble of intelligent paradigms for stock market modeling. In A. Gelbukh, A. DeAlbornoz, & H. TerashimaMarin (Eds.), *Micai 2005: Advances in Artificial Intelligence* (Vol. 3789, pp. 673-681).  
Alaskar, A., Alfalah, G., Althoey, F., Abuhussain, M.A., Javed, M.F., Deifalla, A.F., Ghamry, N.A., 2023. Comparative study of genetic programming-based algorithms for predicting the compressive strength of concrete at elevated temperature. Case Stud. Constr. Mater. 18 https://doi.org/10.1016/j.cscm.2023.e02199.  
Alavi, A.H., Gandomi, A.H., Sahab, M.G., Gandomi, M., 2010. Multi expression programming: a new approach to formulation of soil classification. Eng. Comput. 26 (2), 111-118. https://doi.org/10.1007/s00366-009-0140-7.  
Babel, S., Vilaysouk, X., 2016. Greenhouse gas emissions from municipal solid waste management in Vientiane. Lao PDR. *Waste Management & Research* 34 (1), 30-37. https://doi.org/10.1177/0734242x15615425.  
Bagheri, M., Gandomi, A.H., Bagheri, M., Shahbaznezhad, M., 2013. Multi-expression programming based model for prediction of formation enthalpies of nitro-energetic materials. Expert. Syst. 30 (1), 66-78. https://doi.org/10.1111/j.1468-0394.2012.00623.x.  
Bian, R.X., Chen, J.H., Zhang, T.X., Gao, C.Q., Niu, Y.T., Sun, Y.J., Zhang, G.D., 2022. Influence of the classification of municipal solid wastes on the reduction of greenhouse gas emissions: A case study of Qingdao City. *China. Journal of Cleaner Production* 376. https://doi.org/10.1016/j.jclepro.2022.134275.  
Chai, Y., Gao, N., Wang, M., Wu, C., 2020. H<sub>2</sub> sub>2<sub>2</sub> sub> production from copyrolysis/gasification of waste plastics and biomass under novel catalyst Ni-CaO-C. Chem. Eng. J. 382 https://doi.org/10.1016/j.cej.2019.122947.  
Chandra, S., Ganguly, R., Parmar, D., 2023. Assessment of gas generation and energy recovery from municipal solid waste in Kanpur city, India. Environ. Monit. Assess. 195 (9) https://doi.org/10.1007/s10661-023-11727-3.  
Chen, F.Y., Gu, X., Yu, H.M., Zhang, X.L., Wang, Y.J., 2023. The temporal and spatial characteristics and influencing factors of CO<sub>2</sub> sub>2<sub>2</sub> sub> emissions from municipal solid waste in China. Environ. Sci. Pollut. Res. 30 (21), 59540-59553. https://doi.org/10.1007/s11356-023-26658-2.  
Cheng, S., Gao, L., Xu, Z., Tang, C., Wang, L., Dhruba, B.J.C.S.S., 2012. Food Waste in Catering Industry and Its Impacts on Resources and Environment in China. 7, 106-114.  
Cheng, S., Liu, G., Liu, X.J.C.E., 2018. Report on Food Waste in Chinese Cities. 4, 63.  
Chu, H.-H., Khan, M.A., Javed, M., Zafar, A., Khan, M.I., Alabduljabbar, H., Qayyum, S., 2021. Sustainable use of fly-ash: Use of gene-expression programming (GEP) and multi-expression programming (MEP) for forecasting the compressive strength geopolymer concrete. Ain Shams Eng. J. 12 (4), 3603-3617. https://doi.org/10.1016/j.asej.2021.03.018.  
Devadoss, P.S.M., Agamuthu, P., Mehran, S.B., Santha, C., Fauziah, S.H., 2021. Implications of municipal solid waste management on greenhouse gas emissions in Malaysia and the way forward. Waste Manag. 119, 135-144. https://doi.org/10.1016/j.wasman.2020.09.038.  
Diosan, L., Andreica, A., 2015. Multi-objective breast cancer classification by using multi-expression programming. Appl. Intell. 43 (3), 499-511. https://doi.org/10.1007/s10489-015-0668-8.  
Divsalar, M., Roodsaz, H., Vahdatinia, F., Norouzzadeh, G., Behrooz, A.H., 2012. A Robust Data-Mining Approach to Bankruptcy Prediction. J. Forecast. 31 (6), 504-523. https://doi.org/10.1002/for.1232.  
Escursell, S., Llorach-Massana, P., Blanca Roncero, M., 2021. Sustainability in e-commerce packaging: A review. J. Clean. Prod. 280 https://doi.org/10.1016/j.jclepro.2020.124314.  
Fallahpour, A., Olugu, E.U., Musa, S.N., 2017. A hybrid model for supplier selection: integration of AHP and multi expression programming (MEP). Neural Comput. & Applic. 28 (3), 499-504. https://doi.org/10.1007/s00521-015-2078-6.  
Fallahpour, A., Wong, K.Y., Rajoo, S., Tian, G., 2021. An evolutionary-based predictive soft computing model for the prediction of electricity consumption using multi-expression programming. J. Clean. Prod. 283 https://doi.org/10.1016/j.jclepro.2020.125287.  
Gandomi, A.H., Faramarzifar, A., Ghanad Rezaee, P., Asghari, A., Talatahari, S., 2015. New design equations for elastic modulus of concrete usingmulti expression programming. J. Civ. Eng. Manag. 21 (6), 761-774. https://doi.org/10.3846/13923730.2014.893910.  
Harris, R.D.F., Tzavalis, E., 1999. Inference for unit roots in dynamic panels where the time dimension is fixed. J. Econometr. 91 (2), 201-226.  
Huang, X., Cao, X., Li, T., 2012. The Spatio-temporal Variations of Urban Private Car Ownership in China and Their Influencing Factors. [中国城市私人汽车发展的时空特征及影响因素]. Acta Geograph. Sin. 67 (6), 745-757.  
Huang, Y.R., Xiao, Z., Wang, D., Jiang, H.B., Wu, D., 2020. Exploring Individual Travel Patterns Across Private Car Trajectory Data. IEEE Trans. Intell. Transp. Syst. 21 (12), 5036-5050. https://doi.org/10.1109/tits.2019.2948188.  
International Solid Waste Association (ISWA), 2009. Waste and Climate Change: International Solid Waste Association White Paper. accessed 2023.10.15. https://www.ewag.ch/fileadmin/Domain1/Abteilungen/sandec/E-Learning/Moocs/Solid_Waste/W5/Waste_Climate_Change_ISWA_2009.pdf.  
IPCC (2007). Contribution of Working Group I to the Fourth Assessment Report of the Intergovernmental Panel on Climate Change, 2007. [Solomon, S., D. Qin, M. Manning, Z. Chen, M. Marquis, K.B. Averyt, M. Tignor and H.L. Miller (eds.)]. Cambridge University Press, Cambridge, United Kingdom and New York, NY, USA, 1535 pp.  
IPCC 2019, 2019 Refinement to the 2006 IPCC

## Page 10

Table 1: Summary of the study's findings.

