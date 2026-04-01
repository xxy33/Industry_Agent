## Page 1

High-resolution decarbonization pathways for the plastics industry: Based on the circular linkage of production, living, and ecological systems

Ming Yang \(^{a,b,1}\), Mingxuan Tuo \(^{a,b,1}\), Yu Gong \(^{a,b}\), Yifan Gu \(^{a,b,*}\),
Yufeng Wu \(^{a,b,*}\), Qingbin Yuan \(^{a,b}\)

\(^{a}\) State Key Laboratory of Materials Low-Carbon Recycling, Beijing University of Technology, 100 Ping Le Yuan, Chaoyang District, Beijing, China
\(^{b}\) Institute of Circular Economy, Beijing University of Technology, Beijing, China

H I G H L I G H T S

- Developed a high-resolution dynamic material flow model for primary and secondary plastics.
- Primary plastic production and incineration stages are the main sources of GHG emissions.
- Under the BAU scenario, China’s plastics industry GHG emissions are expected to reach 1296.8 Mt by 2060.
- Replacing fossil-based plastics with bio-based plastics can achieve carbon neutrality in the plastics industry.

G R A P H I C A L A B S T R A C T

A R T I C L E I N F O

Keywords:
Plastics
Material flow analysis
Life cycle assessment
Decarbonization pathways
China

A B S T R A C T

The rapid development of the plastic industry has led to substantial greenhouse gas (GHG) emissions. In this study, we developed a high-resolution dynamic material flow analysis model for plastics, integrating life cycle assessment and scenario analysis methods to quantify the GHG emissions associated with five decarbonization pathways in the plastics industry. The results indicate that China’s plastics industry GHG emissions will reach 1296.8 million tonnes (Mt) by 2060. Increasing plastic recycling rates within the living system can reduce emissions by 15.7%. Utilizing \(CO_2\) from the production system as a feedstock results in higher cumulative GHG emissions, while substituting biomass from the ecological system can achieve carbon neutrality by 2059, with negative GHG emissions of 39.6 Mt by 2060. Moreover, decarbonization pathways vary across different plastic types. Therefore, a comprehensive approach that integrates multiple decarbonization strategies across the production, living, and ecological systems is essential to evaluate emission reduction potential in the plastics industry.

\(*\) Corresponding author. State Key Laboratory of Materials Low-Carbon Recycling, Beijing University of Technology, 100 Ping Le Yuan, Chaoyang District, Beijing, China.
\(**\) Corresponding author. State Key Laboratory of Materials Low-Carbon Recycling, Beijing University of Technology, 100 Ping Le Yuan, Chaoyang District, Beijing, China.
E-mail addresses: guyifan@bjut.edu.cn (Y. Gu), wuyufeng3r@126.com (Y. Wu).
\(^1\) These authors contributed equally: Ming Yang, Mingxuan Tuo.

https://doi.org/10.1016/j.jclepro.2025.146780
Received 17 July 2025; Received in revised form 23 September 2025; Accepted 2 October 2025
Available online 10 October 2025
0959-6526/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

1. Introduction

With technological advancements, global plastic production has increased from 2 million tonnes (Mt) in 1950 to 367 Mt in 2020 (PlasticsEurope, 2021), As the largest producer of plastics, China contributes nearly one-third of the global production (Geyer et al., 2017). However, from life cycle perspective, plastics generate various environmental impacts during their production, manufacturing, use and end-of-life management (Meys et al., 2021). The plastics industry currently accounts for 4.5% of global greenhouse gas (GHG) emissions (Cabernard et al., 2022), with projections suggesting this figure could rise to 15% by 2050 (Ellen MacArthur Foundation, 2016). As global concern over climate change intensifies, the United Nations Climate Change Conference has reaffirmed the carbon neutrality goal set forth in the Paris Agreement (Hoehne et al., 2021), and China has committed to achieving carbon neutrality by 2060 (The State Council, 2021). Therefore, decarbonizing the plastics industry plays a crucial role in achieving carbon neutrality and limiting the global temperature rise to within 2°C above pre-industrial levels.

The use of biomass from ecological systems and carbon dioxide from production systems as feedstocks, combined with the acceleration of recycling in consumer systems, is a key decarbonization strategy for the plastics industry. (Meys et al., 2021; Stegmann et al., 2022; Zheng and Suh, 2019). The production system provides CO₂ feedstocks for plastic production, the ecological system supplies biomass feedstocks for plastic production, and the living system involves plastic recycling rates. Moreover, reducing plastic demand is also an important approach for achieving emissions reduction. These approaches can significantly reduce reliance on fossil-based feedstocks and lower GHG emissions in the plastics industrial, while also transforming the plastic circular system. This system links production, living, and ecological dimensions. Plastic material flow analysis forms the basis for quantifying GHG emissions in the plastics industry (Laner and Rechberger, 2016). Many studies have established global and national-scale plastic flow frameworks and quantified GHG emissions in the plastics industry using Life cycle Assessment (LCA) methods (Liang et al., 2023). Pathways for achieving net-zero emissions in the global plastics industry by 2050 and 2100 have been forecasted by some studies (Stegmann et al., 2022; Zheng and Suh, 2019). The results indicate that a single GHG reduction measure is insufficient to achieve net-zero emissions, and that multiple GHG reduction measures need to be implemented simultaneously. Furthermore, several studies have quantified GHG emissions at regional and national scales, including in the European Union (Bassi et al., 2022; Tenhunen-Lunkka et al., 2023), China (An et al., 2022; Chu et al., 2022; Liang et al., 2023; Luan et al., 2023), the United States (Posen et al., 2017), and Brazil (de Oliveira et al., 2021), and have explored the GHG reduction potential of recycling and feedstock substitution. The results show that replacing fossil feedstocks with biomass-based materials or captured CO₂ in plastic production significantly reduces GHG emissions. The scope of research has expanded from a single type of plastic to multiple types, and studies on decarbonization pathways have become more complex and systematic to improve modeling accuracy and better reflect real-world situations.

In the living system, increasing the recycling rate of plastics to raise the proportion of secondary plastics has proven to be an effective decarbonization strategy, reducing GHG emissions over the entire life cycle of plastics by 73%, meaning compared with primary plastics over the full life cycle. (Schwarz et al., 2021). Ideally, secondary plastics should match the quality and performance of their primary counterparts, enabling their use in equivalent applications. However, current plastic recycling primarily relies on physical recycling methods, which degrade the quality of secondary plastics, resulting in a significant performance gap between primary and secondary plastics in the consumer stage (Callewaert and Raadal, 2024). At present, few studies have combined the different material flow patterns of primary and secondary plastics. In both ecological system and production system, using bio-based plastics and CO₂-based plastics for feedstock substitution is also an effective way to reduce plastic GHG emissions. Biomass takes up CO₂ and thereby offsets CO₂ emitted from waste incineration and production processes. CO₂-based plastics are produced by utilizing CO₂ captured from industrial production systems, producing renewable methanol from captured CO₂ offsets the greenhouse gas emissions caused by incineration in the recycling process. This process falls under Carbon Capture, Utilization, and Storage (CCUS), offering an alternative to fossil-fuel-based plastics. Therefore, bio-based plastics and carbon dioxide-based plastics are generally regarded as important ways to achieve net zero plastic emissions, which means achieving carbon neutrality in plastics. Studies show that bio-based and CO₂-based plastics can reduce GHG emissions by up to 95% (Meys et al., 2021). However, like secondary plastics, bio-based plastics such as PLA are relatively new materials, and due to performance differences, they cannot fully replace conventional fossil-based plastics. Moreover, their end-of-life treatment methods differ substantially from those of traditional plastics (Rosenboom et al., 2022). Currently, few studies have examined the use of bio-based plastic substitutes across various consumer sectors. While CO₂-based plastics are molecularly identical to fossil-based plastics and can fully replace them, the production of plastics from CO₂ requires substantial amounts of electricity (Leppakoski et al., 2023). Under the current high GHG emissions electricity structure, the GHG reduction effect of CO₂-based plastics is still under research.

To address these challenges, we develop a high-resolution dynamic material flow model for the first time, distinguishes primary and secondary plastics across sectors and end-of-life pathways, the research objects include 9 types of fossil-based primary plastics such as HDPE, LDPE, LLDPE, PP, PVC, PS, ABS, PC, and POM, as well as the corresponding secondary plastics (r-HDPE, r-LDPE, r-LLDPE, r-PP, r-PVC, r-PS, r-ABS, r-PC, and r-POM). These plastics are widely used in Packaging, Building and construction (B&C), Transportation, Electrical and electronic equipment (EEE), Agriculture, Consumer goods, Medical and Others sectors. The performance of secondary plastics declines after mechanical recycling. For example, after PP are used in the food packaging sector, the waste PP produced into recycled PP (r-PP) usually cannot enter the food packaging sector again. This leads to a difference in the proportion of primary plastics and secondary plastics in each department during the usage stage, making it impossible to achieve the original level of recycling. In addition, the secondary plastics recovered through mechanical means can usually only be recycled once at present. After being scrapped, they cannot be recycled and processed. They are usually disposed of by incineration or landfill (Sun, 2022). Therefore, there are differences in the treatment methods between primary plastics and secondary plastics. From life cycle perspective, we quantify the GHG emissions associated with different decarbonization pathways in the plastics industry, including the decarbonization pathway of increasing the proportion of secondary plastics through recycling, the bio-based plastic substitution pathway, the CO₂-based plastic substitution pathway, the bio-based plastic substitution coupled with recycling pathway, and the CO₂-based plastic substitution coupled with recycling pathway. The decarbonization potential was studied respectively from five decarbonization pathways. The findings aim to provide a comprehensive reference for GHG reduction strategies within the plastics industry.

2. Methods

2.1. Scope and overview

Fig. 1 shows the system boundaries of the high-resolution material flow analysis and GHG emission model presented in this paper. Based on the high-resolution dynamic plastic material flow model, we study the material flow patterns of both primary and secondary plastics. By combining LCA, it quantifies the GHG emissions throughout the entire

## Page 3

life cycle of various plastics, from production to end-of-life treatment, and evaluates the GHG reduction potential of multiple decarbonization pathways. The time frame of the study spans from 2000 to 2060. The analysis focuses on 9 types of fossil-based primary plastics (HDPE, LDPE, LLDPE, PP, PVC, PS, ABS, PC, POM), 10 types of bio-based plastics (PLA, PHA, Bio-HDPE, Bio-LDPE, Bio-LLDPE, Bio-PP, Bio-PVC, Bio-PS, Starch-based, Cellulose-based), 9 types of CO₂-based plastics (CO₂-HDPE, CO₂-LDPE, CO₂-LLDPE, CO₂-PP, CO₂-PVC, CO₂-PS, CO₂-ABS, CO₂-PC, CO₂-POM), and 9 types of secondary plastics (r-HDPE, r-LDPE, r-LLDPE, r-PP, r-PVC, r-PS, r-ABS, r-PC, r-POM). Manufacturing stage includes eight products: films, sheets, pipes, profiles, silk, rope, woven, cables, synthetic leather, packing cases, containers, flooring material and others. Use stage includes eight sectors: Packaging, Building and construction (B&C), Transportation, Electrical and electronic equipment (EEE), Agriculture, Consumer goods, Medical and Others. End-of-life stage includes four treatments: Incinerated, Landfill, Mismanaged and Recycled.

2.2. High-resolution dynamic material flow analysis model

Compared with conventional dynamic material flow analysis models for plastics, the high-resolution dynamic material flow analysis model developed in this study offers a significant advantage by distinguishing between primary and secondary plastics in terms of their allocation across use sectors and end-of-life treatment pathways. This differentiation enables more accurate and detailed tracking of plastic flows throughout the system. Specifically, the mechanical properties of secondary plastics typically deteriorate after mechanical recycling. For instance, polypropylene (PP) used in food packaging generally cannot be recycled back into the same application due to contamination and quality concerns. As a result, the sectoral distribution of secondary plastics at the use stage differs from that of primary plastics, and closed-loop recycling (i.e., recycling back into the same product or sector) is often unachievable. To capture this, the model assigns allocation coefficients to describe the mass distribution of plastics from one system stage to the next. The mass in each compartment is multiplied by the relevant allocation coefficient to determine the mass flow into the subsequent compartment. Furthermore, secondary plastics obtained via mechanical recycling are typically recycled only once; after their second use, they are no longer recyclable and are predominantly disposed of through incineration or landfill. This introduces additional differences in end-of-life treatment between primary and secondary plastics. Previous dynamic material flow analysis studies have largely overlooked these distinctions, assuming uniform behavior across plastic types regardless of origin. By incorporating these differences, the high-resolution plastic dynamic material flow analysis model developed here enables a more realistic and granular analysis of plastic flows, thereby improving the accuracy of life cycle assessments and policy evaluation. Despite the aforementioned differences, the same computational approach is applied to both primary and secondary plastics. In other words, identical formulas are used to calculate the material flows at each stage of the system; however, the allocation coefficients differ between primary and secondary plastics to reflect their distinct behaviors and characteristics.

Production and Manufacturing Stage:

\[
M_p = P_p + IM_p - EX_p \tag{1}
\]

where, \( M_p, P_p, IM_p \) and \( EX_p \) represent the domestic manufacturing volume, domestic production volume, and the import and export volumes during the production stage of plastic \( p \). The unit of \( M_p, P_p, IM_p \) and \( EX_p \) are mass.

Detailed data sources and values are in the Supporting Information Section S1 and Table S1.

Use stage:

\[
C_p = M_p + IM_p - EX_p \tag{2}
\]

where, \( C_p, IM_p \) and \( EX_p \) represent the consumption volume, import

## Page 4

volume, and export volume of plastic \( p \) during the use stage. The unit of \( C_p \), \( IM_p \) and \( EX_p \) are mass.

The production volume of various plastic products during the manufacturing stage:

\[
M_{ps} = M_p \times \alpha_{ps1} \tag{3}
\]

where, \( M_{ps} \) and \( \alpha_{ps1} \) represent the production volume of plastic \( p \) in plastic product \( s \) and the allocation coefficient of plastic \( p \) in product \( s \). The unit of \( M_{ps} \) is mass, \( \alpha_{ps1} \) is a dimensionless value.

In Equation (1), \( M_p \) represents the total manufacturing amount of plastic \( p \) at the manufacturing stage. Plastic \( p \) is processed into various types of plastic products (e.g., films, Sheets, Pipes, Profiles etc.) during manufacturing. The total amount \( M_{ps} \) is therefore calculated as the sum of the manufacturing quantities of all product types derived from plastic \( p \). In Equation (3), \( M_{ps} \) denotes the manufacturing quantity of plastic product \( s \). Thus, we can derive the following equation:

\[
M_p = \sum_{s=1}^{s=n} M_{ps} \tag{4}
\]

The consumption volume in each application sector during the use stage:

\[
C_{ps} = M_{ps} \times \alpha_{ps2} \tag{5}
\]

where, \( C_{ps} \) and \( \alpha_{ps2} \) represent the consumption volume of plastic \( p \) in use sector \( s \) and the allocation coefficient of plastic \( p \) in sector \( s \). The unit of \( C_{ps} \) is mass, \( \alpha_{ps2} \) is a dimensionless value.

Detailed data sources and values are in the Supporting Information Section S1 and Table S2.

End-of-life Stage:

\[
D_p = R_p + L_p + I_p + U_p \tag{6}
\]

where, \( D_p \), \( R_p \), \( L_p \), \( I_p \) and \( U_p \) represent the end-of-life treatment volume, recycling volume, landfill volume, incineration volume, and untreated volume of plastic \( p \). The unit of \( D_p \), \( R_p \), \( L_p \), \( I_p \) and \( U_p \) are mass.

We assume that the amount of secondary plastics used is equal to the amount of primary plastics recovered. However, due to the degradation in material properties, secondary plastics cannot fully return to the same end-use sectors, making closed-loop recycling difficult to achieve. Previous studies have shown that secondary plastics follow specific allocation ratios during the use phase. These ratios indicate the proportion of secondary plastics recovered from a given sector \( s \) that are redistributed to various sectors in the subsequent use stage. The quantity of secondary plastics used in each sector is therefore calculated as follows:

\[
C_{ps}^{REC} = R_{ps} \times \alpha_{ps3} \tag{7}
\]

where, \( C_{ps}^{REC} \), \( R_{ps} \) and \( \alpha_{ps3} \) represent the consumption volume of secondary plastic \( p \) in use sector \( s \), recycling volume of plastic \( p \) in sector \( s \) and the distribution proportions of plastic \( p \) in sector \( s \). The unit of \( C_{ps}^{REC} \) and \( R_{ps} \) are mass, \( \alpha_{ps3} \) is a dimensionless value.

The lifetime of plastic products in different sectors are in the Supporting Information Table S3. The end-of-life treatment ratios of plastic products in different sectors are in the Supporting Information Table S4. The distribution proportions of secondary plastics from manufacturing to consumption are in the Supporting Information Table S5.

2.3. Projection of plastic flows

Various methods are employed to predict future plastic consumption, including linear regression (Liang et al., 2023; Liu et al., 2020), polynomial regression (Geyer et al., 2017), and stock-driven models (Luan et al., 2021). In existing studies, Liang et al. (2023) found that plastic consumption in China has been steadily increasing since 2000, showing a rapid linear trend. Accordingly, within the timeframe of this study, the total consumption of 9 types of plastics follows a growth pattern consistent with the trends observed in other studies. We establish a linear model for the period from 2000 to 2019, with an \( R^2 = 0.98 \). The plastic consumption from 2000 to 2019 was obtained using the high-resolution dynamic material flow model described in Section 2.2. Using this model, total plastic consumption from 2020 to 2060 under the BAU scenario was forecasted. The total consumption includes both primary and secondary plastics. In all scenarios, the total consumption remains consistent with the BAU scenario. Given that plastic consumption is closely linked to population growth and socio-economic development (Xia et al., 2024), the predicted results were compared with per capita plastic consumption and plastic consumption per unit GDP in the EU and globally, revealing similar trends and consumption levels. Detailed data sources and values are in the Supporting Information Section S2 and Figs. S1-2.

2.4. GHG emissions in plastics industry

The greenhouse gas (GHG) emissions per unit mass of plastic production or treatment are not constant; rather, they are influenced by a range of factors at each stage of the plastic life cycle, with energy sources, particularly electricity, exerting a significant impact. In any given year, the electricity grid structure of a region or country undergoes continuous adjustments and optimizations. With the advancement of clean energy development strategies, more wind, solar, and other renewable energy sources are integrated into the grid, reducing the proportion of electricity generated by coal-fired power plants. Fossil fuel combustion in coal-fired power plants emits significant quantities of carbon dioxide and other greenhouse gases, while wind and solar power generation produce almost no GHG emissions during operation. Therefore, as the share of coal-fired power generation declines and the share of clean energy increases, the GHG emission intensity of electricity correspondingly decreases.

These changes in the GHG emissions of electricity directly impact the GHG emissions of various stages in the plastic life cycle, as these stages rely heavily on electricity supply. For instance, waste-to-energy incineration generates electricity, further influencing the sector's GHG emissions. In summary, the variation in electricity-related GHG emissions is a key driver of changes in plastic-related GHG emissions in this study. Here, the electricity mix is categorized into coal-fired power, wind power, hydropower, nuclear power, and solar power. Historical electricity structure data were obtained from the National Bureau of Statistics of China, while future projections (2020–2060, in five-year increments) were sourced from Zhu et al.'s research (Zhu, 2022 #47). Missing data points were interpolated linearly.

The calculation of GHG emissions per unit of electricity in year \( t \) is as follows:

\[
EF_{grid,t}^{GHG} = \sum_{i=1}^{5} \left( \lambda_{it} \times EF_{it}^{GHG} \right) \tag{8}
\]

where \( EF_{grid,t}^{GHG} \) is the GHG emission factor per unit of electricity in year \( t \), \( \lambda_{it} \) is the share of electricity source \( i \) in the total electricity mix in year \( t \), and \( EF_{it}^{GHG} \) is the GHG emission factor of electricity source \( i \) in year \( t \).

The GHG emission factor per unit mass of plastic \( p \) at stage \( j \) in year \( t \) is calculated as:

\[
EF_{p,j}^{GHG} = EF_{p,j}^{GHG} + EF_{grid,t}^{GHG} \times W_{p,j} \tag{9}
\]

where \( EF_{p,j}^{GHG} \) is the non-electricity-related GHG emissions of plastic \( p \) at stage \( j \), and \( W_{p,j} \) represents the electricity demand (or generation) at stage \( j \), which can be positive or negative.

The total GHG emissions of the plastic sector in year \( t \) are the sum of GHG emissions across all stages and plastic types, including production, incineration, and landfill phases. For secondary plastics, the recycling phase is treated as the production phase. The total emissions are

## Page 5

calculated as:

\[
E_{total,t}^{GHG} = \sum_{p=1}^{n} \sum_{j=1}^{n} \left( M_{p,j,t} \times EF_{p,j,t}^{GHG} \right)
\]

(10)

where \( E_{total,t}^{GHG} \) is the total GHG emissions of the plastic sector in year \( t \), \( M_{p,j,t} \) is the material flow of plastic \( p \) at stage \( j \) in year \( t \), and \( EF_{p,j,t}^{GHG} \) is the corresponding GHG emission factor.

The emission factor \( EF_{p,j,t}^{GHG} \) can be categorized into three types of plastics: fossil-based, bio-based, and \( CO_2 \)-based plastics. Existing studies have already estimated the GHG emissions of fossil-based and bio-based plastics. Due to the limited literature on \( CO_2 \)-based plastics, this study also includes specific calculations for this category. \( CO_2 \)-based plastics share structural similarities with fossil-based plastics, differing mainly in the source of olefin feedstocks. While fossil-based plastics derive these feedstocks from fossil, \( CO_2 \)-based plastics produce olefins through pathways such as \( CO_2 \)-to-methanol conversion and subsequent methanol-to-olefin processes.

The GHG emission factor for producing unit mass of fossil-based plastic \( f \) in year \( t \) is calculated as:

\[
EF_{f,t}^{GHG} = EF_{f}^{GHG} + EF_{f,q}^{GHG} \times \varepsilon_{f,q}
\]

(10)

where \( EF_{f,t}^{GHG} \) is the unit GHG emissions of fossil-based plastic \( f \) in year \( t \), \( EF_{f,q}^{GHG} \) is the unit GHG emissions of the olefin feedstock \( q \) in plastic \( f \), and \( \varepsilon_{f,q} \) is the proportion of olefin \( q \) in plastic \( f \). \( EF_{f}^{GHG} \) represents the GHG emissions of plastic \( f \) excluding the contributions from olefin feedstocks.

The unit GHG emissions of bio-based plastic \( b \) are calculated as:

\[
EF_{b,t}^{GHG} = EF_{b}^{GHG} + EF_{b,q}^{GHG} \times \varepsilon_{f,q}
\]

(11)

where \( EF_{b,t}^{GHG} \) is the unit GHG emissions of bio-based plastic \( b \) in year \( t \), and \( EF_{b,q}^{GHG} \) is the GHG emissions of the olefin feedstock in bio-based plastic \( b \).

Finally, for \( CO_2 \)-based plastics, the unit GHG emissions are calculated as:

\[
EF_{c,t}^{GHG} = EF_{c}^{GHG} + EF_{c,q}^{GHG} \times \varepsilon_{f,q}
\]

(12)

where \( EF_{c,t}^{GHG} \) is the unit GHG emissions of \( CO_2 \)-based plastic \( c \) in year \( t \), and \( EF_{c,q}^{GHG} \) is the GHG emissions of the olefin feedstock \( q \) in \( CO_2 \)-based plastic \( c \).

Detailed data sources and values are in the Supporting Information Section S3, Tables S6–15.

2.5. Scenario analysis of plastic GHG emissions

To predict the GHG emissions of plastics, this study defines the following 6 scenarios. The recycling rates, bio-based plastic proportions, and \( CO_2 \)-based plastic proportions were chosen based on recent literature and industry projections, aiming to reflect realistic future trends in plastic consumption and waste management. The parameters of the scenario analysis was listed in Table 1:

(1) Business As Usual (BAU). Under the BAU scenario, the consumption structure and end-of-life patterns of plastics remain consistent with historical trends. Plastic consumption is projected to increase linearly, while the unit GHG emissions of plastics are influenced by changes in the power grid structure. In this study, the reduction in unit GHG emissions due to the adoption of renewable energy is treated as an external factor affecting plastic GHG emissions, and is not treated as a separate scenario. The same parameters are applied across all 6 scenarios.

(2) Recycling Scenario (REC). Our analysis focuses on improvements in mechanical recycling and the introduction of bio/CCU feedstocks, and does not assume deployment of chemical recycling like pyrolysis or gasification. Previous research indicates that the recycling rate of plastics has increased by nearly 1% annually in recent years. Therefore, under the recycling scenario, the recycling rates for packaging, transportation, consumer, and other sectors are set to increase by 1% annually. In contrast, the historical recycling rates for plastics in the B&C, EEE, and agricultural sectors have already exceeded 60%, and it is assumed in this study that these rates will remain constant moving forward.

(3) Bio-based Substitution Scenario (BIO). Bio-based plastics include those derived from bio-based chemicals with the same molecular structure as fossil-based plastics, as well as new plastics with distinct molecular structures. The proportion of fossil-based plastics replaced by bio-based plastics varies, and it is assumed that the substitution rate increases linearly each year starting from 2020, ultimately achieving full substitution by 2060 (Brizga et al., 2020). Since many new bio-based plastics are biodegradable and non-recyclable, this study assumes that the portion of new bio-based plastics designated for recycling in the end-of-life stage will instead be directed to incineration and landfilling, with all other parameters consistent with the BAU scenario. The proportions of bio-based plastic substitution are in the Supporting Information Section S4 and Table S16.

(4) Bio-based Substitution + Recycling Scenario (BIO + REC). Based on the biobased substitution scenario, the parameters of the recycling scenario are incorporated, with plastic recycling rates increasing by 1% annually.

(5) \( CO_2 \)-Based Substitution Scenario (CCU). Since \( CO_2 \)-based plastics have the same molecular structure as fossil-based plastics, the production of plastics from \( CO_2 \)-derived chemicals can fully replace fossil-based plastics. The use of \( CO_2 \)-based plastics as a replacement is an application of Carbon Capture and Utilization (CCU). It is assumed that the substitution rate increases linearly each year starting from 2020, ultimately achieving full substitution by 2060. Other parameters are the same as in the BAU scenario.

| Table 1 | Parameters of scenario analysis. |
|---------|-------------------------------|
|         | Recycling rate | Proportion of bio-based plastics | Proportion of \( CO_2 \)-based plastics |
| BAU     | The same as in 2019 | 0 | 0 |
| REC     | Some sectors increase by 1% each year | 0 | 0 |
| BIO     | The same as in 2019 | Increase by a fixed percentage each year, reaching 100% replacement by 2060 | 0 |
| BIO + REC | Some sectors increase by 1% each year | Increase by a fixed percentage each year, reaching 100% replacement by 2060 | 0 |
| CCU     | The same as in 2019 | 0 | 0 |
| CCU + REC | Some sectors increase by 1% each year | Increase by a fixed percentage each year, reaching 100% replacement by 2060 | 0 |

## Page 6

(6) CO₂-Based + Recycling Scenario (CCU + REC). Based on the CO₂-based substitution scenario, the parameters from the recycling scenario are applied, with plastic recycling rates increasing by 1% annually.

2.6. Uncertainty analysis

To assess the potential impact of input parameter uncertainty on the model outcomes, we reduced key input parameter values by 10% and examined the resulting changes in estimated greenhouse gas emissions. This analysis supports the evaluation of model robustness and the relative importance of input assumptions in determining the final emissions estimates. In the scenarios we developed, there is uncertainty in the input parameters, including the recycling rates, the substitution rate of bio-based plastics, and the substitution rate of CO₂-based plastics. We reduced the 2060 recycling rates by 10% and quantified the greenhouse gas emissions associated with scenarios related to recycling rates. Similarly, we reduced the 2060 substitution rates of bio-based and CO₂-based plastics by 10% and quantified the greenhouse gas emissions in scenarios related to these substitution rates. Detailed data sources and values are in the Supporting Information Section S5, Figs. S3–S4.

3. Results

3.1. High-resolution dynamic material flow analysis

Fig. 2 shows the cumulative plastic flow in China from production to consumption and end-of-life management from 2000 to 2019. During this period, China consumed a total of 1118.4 Mt of plastic, with 942.1 Mt of primary plastic consumption, accounting for 84.2%. Among primary plastics, PP consumption was the highest at 28.1%, followed by PVC (21.4%), HDPE (13.1%), and LLDPE (12.3%). In the consumption of secondary plastics, PP remained the most consumed at 19.2%, followed by PVC (16.1%), LLDPE (14.4%), and ABS (14.2%). Unlike primary plastics, materials such as ABS and PS have higher recycling rates in their respective use sectors, which results in their higher consumption share in secondary plastics compared to primary plastics.

From the use stage, the packaging sector represents the largest share of primary plastic consumption at 40.3%, followed by the construction sector at 15.9% and the EEE sector at 15.6%. Due to the quality limitations of secondary plastics, the use stage for secondary plastics differ from those for primary plastics, often leading to downgraded applications. As a result, the EEE sector accounts for the largest share of secondary plastic consumption at 35.6%, followed by the packaging sector at 22.2% and the agriculture sector at 17.4%. Overall, plastic consumption across all sectors has grown at an average rate of approximately 10.0% per year, with the agriculture sector experiencing the highest growth rate of 12.6%. The combined consumption of primary and secondary plastics in the packaging, EEE, and B&C sectors accounts for 68.3% of total plastic consumption.

The packaging, agriculture, and consumer sectors predominantly consist of short-lived products, resulting in the rapid end-of-life treatment of large quantities of plastic. In contrast, sectors with longer product lifespans, such as B&C and transportation, account for a significant portion of plastic stock. Despite the B&C sector representing only 13.4% of total consumption, it holds nearly 50.0% of the accumulated plastic stock. Over the past two decades, a total of 733.4 Mt of plastic has been discarded, with 23.8% being recycled, 43.7% landfilled, 23.6% incinerated, and 8.9% left untreated. The recycling rate has increased from 15.0% in 2000 to 33.0% in 2019. The proportion of secondary plastic consumption in total consumption has increased from 5.7% in 2000 to 19.1% in 2019, surpassing 20.0 Mt. However, due to technological limitations in recycling, secondary plastics that are discarded typically cannot re-enter the recycling loop and must be disposed of through incineration or landfilling.

3.2. Projection of plastic material flow and GHG emissions

Under the BAU scenario, plastic consumption is projected to more than double by 2060 compared to 2020, reaching 347.2 Mt. Among the different types of plastic, PP consumption is projected to reach 102.7 Mt, followed by PVC (60.0 Mt) and HDPE (54.5 Mt), with these three plastics collectively accounting for 62.5% of total consumption (Fig. 3a). In terms of application sectors, the packaging sector will continue to dominate plastic consumption in the future, with consumption reaching 130.3 Mt by 2060. It will be followed by EEE (61.0 Mt) and B&C (46.0 Mt), with these three sectors accounting for 68.3% of total consumption (Fig. 3c). The proportion of secondary plastics in total consumption is projected to reach 25.8% by 2060, an increase of 6.7% compared to 2020. However, due to the reduced quality and performance of secondary plastics, they are not suitable for use in their original applications, resulting in a different consumption structure compared to primary plastics. By 2060, the main sectors for primary plastics will be packaging (113.4 Mt), B&C (38 Mt), and EEE (33.2 Mt), accounting for

## Page 7

44%, 14.8%, and 12.9% of total primary plastic consumption. For secondary plastics, the main sectors will be EEE (27.8 Mt), others (22.0 Mt), and packaging (16.9 Mt), accounting for 31.0%, 24.6%, and 18.9% of total secondary plastic consumption. Compared to the proportions in primary plastic sectors, the share of other sectors, EEE, and agriculture in secondary plastics is higher, increasing by 21.0%, 18.1%, and 2.5%. The share of other sectors is lower than that in the corresponding primary plastic sectors, with the packaging sector of secondary plastics decreasing by 25.1% compared to primary plastics (Fig. 3d).

Different types of plastics have different sectoral shares during the use stage, and there are variations in the plastic lifespan and recycling rates across sectors. This leads to differences in the proportion of secondary plastics after the recycling stage compared to primary plastics. Additionally, due to the performance degradation of secondary plastics, the sectoral distribution during the use stage of secondary plastics also differs from that of primary plastics. By 2060, PP (78.6 Mt), PVC (43.8 Mt), and HDPE (42.6 Mt) will dominate primary plastic consumption, accounting for 64% of total primary plastic consumption. For secondary plastics, PP (24.1 Mt), PVC (16.2 Mt), and LLDPE (12.3 Mt) will dominate, making up 58.7% of total secondary plastic consumption. However, the relative share of PP, HDPE, and LLDPE in secondary plastics will decrease by 3.6%, 3.3%, and 0.5%, respectively, compared to their proportions in primary plastics, while the share of other types of plastics will increase. Notably, the proportion of ABS in secondary plastics will increase by 4.6% compared to primary ABS (Fig. 3b). These differences in recycling rates across sectors lead to variations in the proportions of different secondary plastics compared to primary plastics. Additionally, the overall consumption structure of secondary plastics different from primary plastics. This further amplifies the discrepancies.

Over the historical period, the plastic industry has accumulated a total of 4739.9 Mt of GHG emissions, with emissions increasing more than fivefold, from 83.3 Mt in 2000 to 453.1 Mt in 2019 (Fig. 4a). Among the different types of plastics, PP has contributed the highest GHG emissions, amounting to 1452 Mt (30.6%), followed by PVC (1236.6 Mt) and HDPE (694.8 Mt), with these three types of plastics collectively contributing to 71.4% of total GHG emissions. In terms of GHG emissions generation stages, plastic production has consumed a large amount of energy. In the historical period, the plastic production process contributed 4224.3 Mt of GHG emissions (89.1%), with GHG emissions from primary plastic production accounting for 97.5% of the total GHG emissions from the plastic production process. Since GHG emissions per unit of secondary plastic production are significantly

## Page 8

lower than those of primary plastics, secondary plastics, which make up 15.8% of total production, have contributed only 4.2% of total GHG emissions (Fig. 4c). Under the BAU scenario, the cumulative GHG emissions for the short-to medium-term period will reach 15868.9 Mt, with the plastic production process contributing 12858.6 Mt of GHG emissions (81.0%), and GHG emissions from primary plastics accounting for 92.9% (Fig. 4d). In the long-term period, cumulative GHG emissions will reach 24555.0 Mt, with the plastic production process contributing 18808.7 Mt of GHG emissions (76.6%), and GHG emissions from primary plastics accounting for 91.5% (Fig. 4e). By 2060, total plastic GHG emissions are expected to reach 1296.8 Mt, more than 15 times the level in 2000. From the historical to the long-term period, the proportion of GHG emissions caused by plastic production in total emissions significantly decreases, while the proportion of GHG emissions from plastic incineration increases. Due to changes in the power structure, GHG emissions per unit of electricity have been decreasing year by year over time. As a result, the GHG emissions from plastic production, which consumes large amounts of electricity, have also decreased. However, the GHG offset benefits from waste-to-energy incineration have diminished, leading to a gradual increase in GHG emissions from the incineration stage.

3.3. Scenario analysis of plastic GHG emissions in plastics industry

Under the BAU scenario, GHG emissions from the plastic industry are projected to increase, reaching 1296.8 Mt by 2060. However, by improving the plastic recycling rate in the life cycle system, GHG emissions from plastics decrease to 1093.3 Mt by 2060, achieving a 15.7% reduction in emissions. The recycling rate across all sectors is anticipated to exceed 60%. Despite this, the production of secondary plastics still generates GHG emissions, and the degradation in the quality of secondary plastics limits their capacity for multiple recycling cycles. Plastics that cannot be recycled further are disposed of through high GHG emission methods such as incineration or landfilling. Under these conditions, the REC scenario remains far from achieving carbon neutrality.

Under the BIO scenario, GHG emissions from the plastics industry are lower than those in the BAU scenario, peaking at 607.7 Mt in 2028 before continuously decreasing. Carbon neutrality is achieved by 2059, with negative GHG emissions of -39.6 Mt by 2060. In the combined

## Page 9

context of the REC scenario in the life cycle system, under the BIO + REC scenario, the plastic industry reaches its GHG emission peak of 589.2 Mt two years earlier in 2026. Until 2046, the GHG emissions of the BIO + REC scenario remain lower than those of the BIO scenario. After that, the GHG emissions in the BIO + REC scenario continue to decline, reaching 62.1 Mt by 2060, but it does not achieve carbon neutrality. Whether increasing the recycling rate or using bio-based plastics, the goal is to reduce the consumption of fossil-based plastics to achieve GHG reduction. Compared with secondary plastics, bio-based plastics have lower GHG emissions, making the BIO scenario more advantageous than the REC scenario. In the BIO scenario, increasing plastic recycling rates results in a rise in secondary plastic quantities, which crowds out the space for bio-based plastics. The higher GHG emissions associated with secondary plastics also cause the BIO + REC scenario to lose its advantage over the BIO scenario once recycling rates reach a certain level.

In the CCU scenario, GHG emissions from the plastics industry peak at 1600.5 Mt in 2041, then continuously decline, reaching 384.9 Mt by 2060. In contrast, the CCU + REC scenario, which involves increasing plastic recycling rates, reaches its peak one year earlier, at 1458.6 Mt in 2040, and maintains emissions consistently lower than those of the CCU scenario throughout the time period, with GHG emissions at 327.8 Mt in 2060. Neither the CCU scenarios nor the CCU + REC achieves carbon neutrality by 2060. Compared to the BAU scenario, GHG emissions in the CCU scenario fall below those of the BAU scenario by 2052. Following the implementation of measures to increase plastic recycling rates, the CCU + REC scenario also shows lower emissions than the BIO scenario after 2052. Due to the high energy consumption in the production of CO₂-based plastics, and the high GHG intensity of electricity in the short-to medium-term, the GHG emissions of the plastic industry increase rapidly. Although emissions decrease quickly after peaking, GHG emissions is lower by 2060. From the perspective of cumulative GHG emissions, between 2020 and 2060, the CCU scenario emit 8389.3 Mt more GHG emissions than the BAU scenario, and the CCU + REC scenario emits 8049.8 Mt more than the REC scenario. However, this does not imply that CO₂-based plastics are disadvantageous. Different types of plastics have distinct properties, resulting in significant differences in GHG emissions during production and end-of-life treatment. Researching the carbon neutrality pathways for each type of plastic individually will provide more scientific support for achieving carbon neutrality in the plastics industry (Fig. 5).

Different types of plastics exhibit distinct consumption structures, which result in significant differences in their end-of-life treatment methods. By increasing the plastic recycling rate in the living system, GHG emissions can be effectively reduced for each type of plastic. The REC scenario for PP and HDPE shows greater GHG reduction potential compared to other plastics, reducing emissions by 20.1% and 19.4%. Since their primary consumption is in packaging, consumer, and other sectors with lower recycling rates, improving the recycling rate can replace more primary fossil-based plastics with secondary plastics. However, for ABS and PC, EEE and B&C sectors are the main sectors, already have higher plastic recycling rates. Therefore, the GHG reduction benefits of improving recycling rates in the REC scenario are quite limited.

Both BIO and BIO + REC scenario provide significant GHG emission reduction benefits for each plastic type. In the BIO scenario, LLDPE and LDPE achieve carbon neutrality earlier in 2049 and 2052, while HDPE and PS achieve carbon neutrality by 2057. In the BIO + REC scenario, which includes measures to improve plastic recycling rates, the time to reach carbon neutrality for these four plastic types is delayed. However, for PP, PVC, ABS, PC, and POM, neither the BIO nor BIO + REC scenario achieves carbon neutrality by 2060. Furthermore, for all 9 plastic types, the BIO + REC scenario loses its GHG reduction advantage over the BIO scenario in 2045.

In both the CCU and CCU + REC scenario, GHG emissions for each plastic type initially increase and then decrease, peaking around 2040, with emissions falling below the BAU scenario by around 2050. In these scenarios, LLDPE and LDPE achieved carbon neutrality by 2060, and ABS reached carbon neutrality in 2059. ABS reached negative emissions of -11.5 Mt and -10.1 Mt by 2060. Furthermore, the emissions of ABS are lower than those in the BIO and BIO + REC scenarios by 2055. In the CCU + REC scenario, which includes measures to increase plastic recycling rates are implemented, LLDPE and LDPE emissions are higher than in the CCU scenario. PS and POM, due to their lower CO₂-based raw material consumption compared to other plastics, have a distinct advantage with lower electricity consumption during the short-to medium-term emission increase period (Fig. 6).

4. Discussions

We combine a high-resolution dynamic material flow model and LCA to quantify the material flow and GHG emissions of 9 types of plastics in China. It also simulates six future scenarios for these plastics to explore scientifically grounded decarbonization pathways for the plastic industry, aiming to help achieve carbon neutrality by 2060. Several studies have already explored GHG emissions in China's plastic industry, such as An et al. (2022), who used the MFA and LCA methods to study the full life cycle GHG emissions of PVC, PP, and PE in China. Chu et al. (2022) investigated the GHG emissions and carbon peak strategies for PS, PVC, and ABS in China. Liang et al. (2023) also covered the GHG emissions of eight types of plastics in China and quantified various potential emission reduction scenarios by 2060. However, their researches still require further investigation into the differences between primary and secondary plastics in the plastic recycling system. This study improves the resolution of plastic flow analysis by distinguishing between primary and secondary plastics, offering more detailed insights into emission reduction strategies, which contrasts with previous studies that did not consider such granularity. Currently, secondary plastics in China, due to reduced quality and performance, cannot be secondary at the same grade, which leads to significant differences in their consumption structure and end-of-life treatment methods compared to primary plastics. This differentiation is one of the key methodological contributions of this study. This should be considered separately in material flow analysis. The high-resolution dynamic material flow model established in this paper takes into account nine types of plastics widely used in China, providing a more realistic description of plastic

## Page 10

material flows and directions. The scenario design in this study is based on the projected results of the material flow analysis, under the assumption that plastic consumption will continue to grow in the future. We believe that even by 2060, China's per capita plastic consumption will not reach the peak levels seen in developed countries. Therefore, we did not consider reducing plastic demand as one of the scenarios in this study. However, this scenario could be considered in future research. In addition, our scenario design only includes pairwise combinations of the decarbonization scenarios. The cross-impacts among the three types of decarbonization scenarios still require further investigation. The substitution of bio-based plastics relies on large amounts of biomass feedstock, which poses significant challenges for land use. If there is insufficient land available for producing these feedstocks, it will be difficult to implement the bio-based plastic substitution scenario.

The results of this study indicate that under the BAU scenario, GHG emissions from China's plastic industry will reach 1296.8 Mt by 2060, which is consistent with the findings of several recent studies. To reduce GHG emissions, increasing plastic recycling rates in the domestic system is an effective strategy. Plastics predominantly consumed in packaging, consumer, and other sector with low recycling rates have greater GHG reduction potential through improved recycling rates. Moreover, this study considers the physical recycling methods currently adopted in the living system, which due to the inability to achieve multiple cycles, and leads to relatively lower GHG reduction benefits in the REC scenario compared to other scenarios. Chemical recycling could effectively address the quality and performance issues of secondary plastics, but due to technological and economic limitations, plastic chemical recycling still faces significant challenges in the future.

Replacing fossil-based raw materials in plastics with biomass from ecological system and \( \text{CO}_2 \) from production system can significantly

## Page 11

reduce GHG emissions in the plastic industry. Bio-based plastic substitution can achieve carbon neutrality by 2060 for the plastics industry. The bio-based plastics studied in this paper include two categories: the first category, which primarily substitutes for single-use plastics, includes PLA, PHA, starch-based, and cellulose-based biodegradable plastics, and the second category, bio-based plastics produced from biomass-derived base chemicals. The difference between the two plastic is that the first category is currently almost non-recyclable. In the bio-based substitution process, this study prioritizes the substitution of the first category bio-based plastics for packaging, consumer, and other sectors, while the second category bio-based plastics are used for substitution in sectors such as EEE, transportation, and B&C sectors. This substitution is not simply done by a fixed proportion for each use sector. CO₂-based plastics is similar to the second category bio-based plastics, and not restricted during substitution, also have the same end-of-life treatment methods as their corresponding fossil-based plastics. When multiple scenarios from the production, living, and ecological systems are combined, the BIO + REC scenario lose its GHG reduction advantage compared to the BIO scenario in the long-term period, and the GHG reduction advantage of the CCU + REC scenario also decrease compared to the CCU scenario. In other words, improving plastic recycling rates result in reduced or even negative GHG reduction effects in the long-term period of bio-based and CO₂-based plastic substitution. One reason is that when the GHG emissions of secondary plastics exceed those of bio-based and CO₂-based plastics using low GHG electricity, secondary plastics lose their GHG reduction advantage as a substitute. The second reason is that the first category of bio-based plastics currently cannot be recycled, so they can only be incinerated or land-filled, which leads to higher GHG emissions compared to the original end-of-life treatment methods. CO₂-based plastics, due to the large amount of electricity consumed during production, can cause higher GHG emissions when the GHG emissions per unit of electricity are high. Future work should focus on adopting more appropriate decarbonization pathways for different types of plastics. To meet the decarbonization targets in the plastics industry, we recommend implementing policies that incentivize plastic recycling, provide subsidies for bio-based plastic production, and support research into CO₂-based plastic alternatives. Additionally, integrating multiple decarbonization strategies from production, living, and ecological systems will enhance the accuracy of research on plastic decarbonization pathways.

5. Conclusions

Based on a high-resolution dynamic material flow model of primary and secondary plastics and a LCA method, this paper analyzes the plastic material flow patterns in China's historical period and quantifies GHG emissions over the full life cycle, predicting GHG emissions under various decarbonization scenarios for 2060. The study reveals that cumulative GHG emissions in China's plastic industry during the historical period amounted to 4739.9 Mt, with 453.1 Mt in 2019. PP, PVC, and HDPE were the primary contributors to GHG emissions, with plastic production and incineration being the main sources. Under the BAU scenario, GHG emissions are projected to reach 1296.8 Mt by 2060. By improving plastic recycling rates in the life cycle, GHG emissions can be reduced by 15.7 %. PP and HDPE show higher potential for GHG reduction compared to other plastics. Replacing conventional plastics with bio-based plastics could help the industry achieve carbon neutrality by 2060, but enhancing recycling rates while replacing plastics with bio-based alternatives may reduce the long-term mitigation benefits due to limited recyclability of certain plastics. The scenario of CO₂-based plastic substitution initially increases GHG emissions before decreasing, reaching a peak around 2040. ABS, LLDPE, and LDPE can be carbon-neutral through CO₂-based plastic substitution, but this is not achievable for the entire industry. The combined scenario of using CO₂-based plastics while increasing recycling rates shows a trend of increasing and then decreasing GHG reduction benefits from the increased share of secondary plastics. Different plastic types have different characteristics, and their decarbonization pathways each hold distinct advantages. Successful decarbonization of the plastic industry requires integrating multiple decarbonization strategies from production, living, and ecological systems to achieve the industry's carbon neutrality goals.

CRediT authorship contribution statement

Ming Yang: Writing – original draft, Visualization, Methodology, Formal analysis, Data curation, Conceptualization. Mingxuan Tuo: Writing – original draft, Visualization, Software, Methodology, Formal analysis, Data curation, Conceptualization. Yu Gong: Writing – review & editing, Supervision, Conceptualization. Yifan Gu: Writing – review & editing, Visualization, Supervision, Methodology, Investigation, Funding acquisition, Formal analysis, Conceptualization. Yufeng Wu: Writing – review & editing, Supervision, Methodology, Investigation, Formal analysis, Data curation, Conceptualization. Qingbin Yuan: Writing – review & editing, Supervision, Conceptualization.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgments

This work was supported by the National Natural Science Foundation of China [grant number 52470205].

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2025.146780.

Data availability

Data will be made available on request.

References

An, J., Wu, F., Wang, D., You, J., 2022. Estimated material metabolism and life cycle greenhouse gas emission of major plastics in China: a commercial sector-scale perspective. Resour. Conserv. Recycl. 180. https://doi.org/10.1016/j.resconrec.2022.106161.
Bassi, S.A., Tonini, D., Saveny, H., Astrup, T.F., 2022. Environmental and socioeconomic impacts of poly(ethylene terephthalate) (PET) packaging management strategies in the EU. Environ. Sci. Technol. 56 (1), 501–511. https://doi.org/10.1021/acs.est.1c00761.
Brizga, J., Hubacek, K., Feng, K., 2020. The unintended side effects of bioplastics: carbon, land, and water footprints. One Earth 3 (1), 45–53. https://doi.org/10.1016/j.oneear.2020.06.016.
Cabernard, L., Pfister, S., Oberschelp, C., Hellweg, S., 2022. Growing environmental footprint of plastics driven by coal combustion. Nat. Sustain. 5 (2), 139–148. http://doi.org/10.1038/s41893-021-00807-2.
Callewaert, P., Raadal, H.L., 2024. How should we move towards plastic circularity? Resour. Conserv. Recycl. 209. https://doi.org/10.1016/j.resconrec.2024.107798.
Chu, J., Zhou, Y., Cai, Y., Wang, X., Li, C., Liu, Q., 2022. Life-cycle greenhouse gas emissions and the associated carbon-peak strategies for PS, PVC, and ABS plastics in China. Resour. Conserv. Recycl. 182. https://doi.org/10.1016/j.resconrec.2022.102695.
de Oliveira, C.C.N., Zotin, M.Z., Rochedo, P.R.R., Szklo, A., 2021. Achieving negative emissions in plastics life cycles through the conversion of biomass feedstock. Biofuels, Bioprod. Biorefin. 15 (2), 430–453. https://doi.org/10.1002/bbk.2165.
Ellen MacArthur Foundation, 2016. The new plastics economy: catalysing action. http://www.ellenmacarthurfoundation.org/the-new-plastics-economy-catalysing-action.
Geyer, R., Jambeck, J.R., Law, K.L., 2017. Production, use, and fate of all plastics ever made. Sci. Adv. 3 (7), 5. https://doi.org/10.1126/sciadv.1700782.
Hoehne, N., Gidden, M.J., den Elzen, M., Hans, F., Fyson, C., Geiges, A., Jeffery, M.L., Gonzales-Zuniga, S., Mooldijk, S., Hare, W., Rogelj, J., 2021. Wave of net zero emission targets opens window to meeting the Paris agreement. Nat. Clim. Chang. 11 (10), 820–+. https://doi.org/10.1038/s41558-021-01142-2.

## Page 12

Langer, D., Rechberger, H., 2016. Material flow analysis. Special Types of Life Cycle Assessment, pp. 293–332.Leppakoski, L., Lopez, G., Uusitalo, V., Nieminen, H., Jarvio, N., Kosonen, A., Koiranen, T., Laari, A., Breyer, C., Ahola, J., 2023. Climate and biodiversity impacts of low-density polyethylene production from CO₂ and electricity in comparison to bio-based polyethylene. Sci. Total Environ. 882. https://doi.org/10.1016/j.scitotenv.2023.163628. Liang, H.D., Dong, H.J., Zhang, C.Y., Geng, Y., Liu, X., Liu, G., Zhong, C., 2023. Combining LCA-MFA models to identify China's plastic value chain environmental impact mitigation pathways. iScience 26 (9), 22. https://doi.org/10.1016/j.isci.2023.107701. Liu, Y., Zhou, C., Li, F., Liu, H., Yang, J., 2020. Stocks and flows of polyvinyl chloride (PVC) in China: 1980-2050. Resour. Conserv. Recycl. 154. https://doi.org/10.1016/j.resconrec.2019.104584. Luan, X., Cui, X., Zhang, L., Chen, X., Li, X., Feng, X., Chen, L., Liu, W., Cui, Z., 2021. Dynamic material flow analysis of plastics in China from 1950 to 2050. J. Clean. Prod. 327, 129492. https://doi.org/10.1016/j.jclepro.2021.129492. Luan, X., Kou, X., Cui, X., Chen, L., Xue, W., Liu, W., Cui, Z., 2023. Greenhouse gas emissions associated with plastics in China from 1950 to 2060. Resour. Conserv. Recycl. 197. https://doi.org/10.1016/j.resconrec.2023.107089. Meys, R., Kätelhön, A., Bachmann, M., Winter, B., Zibunas, C., Suh, S., Bardow, A., 2021. Achieving net-zero greenhouse gas emission plastics by a circular carbon economy. Science 374 (6563), 71–76. https://doi.org/10.1126/science.abg9853. PlasticsEurope, 2021. An analysis of European plastics production, demand and waste data, plastics-the facts. https://plasticseurope.org/knowledge-hub/plastics-the-facts-2021/.Posen, I.D., Jaramillo, P., Landis, A.E., Griffin, W.M., 2017. Greenhouse gas mitigation for US plastics production: energy first, feedstocks later. Environ. Res. Lett. 12 (3). https://doi.org/10.1088/1748-9326/aa60a7. Rosenboom, J.-G., Langer, R., Traverso, G., 2022. Bioplastics for a circular economy. Nat. Rev. Mater. 7 (2), 117–137. https://doi.org/10.1038/s41578-021-00407-8. Schwarz, A.E., Ligthart, T.N., Bizarro, D.G., De Wild, P., Vreugdenhil, B., van Harmelen, T., 2021. Plastic recycling in a circular economy; determining environmental performance through an LCA matrix model approach. Waste Manag. 121, 331–342. https://doi.org/10.1016/j.wasman.2020.12.020. Stegmann, P., Daioglou, V., Londo, M., van Vuuren, D.P., Junginger, M., 2022. Plastic futures and their CO₂ emissions. Nature 612 (7939), 272–276. https://doi.org/10.1038/s41586-022-05422-5. Tenhunen-Lunkka, A., Rommens, T., Vanderreydt, I., Mortensen, L., 2023. Greenhouse gas emission reduction potential of European Union's circularity related targets for plastics. Circ. Econ. Sustain. 3 (1), 475–510. https://doi.org/10.1007/s43615-022-00192-8. The State Council, 2021. Opinions of the CPC central committee and the state council on completely, accurately and comprehensively implementing the new development concept and doing a good job in carbon peak and carbon neutralization. http://www.gov.cn/xinwen/2021-10/24/content_5644613. htm.Xia, L.L., Ke, Y.H., Wu, Z.H., Wang, J.B., Wang, R.W., Cai, Y.P., Yang, Z.F., 2024. Mapping Chinese plastic flows from 2001 to 2040 based on dynamic probabilistic material flow analysis and scenario projection. Resour. Conserv. Recycl. 203, 10. https://doi.org/10.1016/j.resconrec.2024.107429. Zheng, J., Suh, S., 2019. Strategies to reduce the global carbon footprint of plastics. Nat. Clim. Chang. 9 (5), 374–378. https://doi.org/10.1038/s41558-019-0459-z.

