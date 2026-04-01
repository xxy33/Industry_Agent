## Page 1

Advancing circular economy benefit indicators and application on open-loop recycling of mixed and contaminated plastic waste fractions

Sophie Huysveld a,*, Sara Hubo b, Kim Ragaert b, Jo Dewulf a

a Department of Green Chemistry and Technology, Research Group STEN, Ghent University, Coupure Links 653, 9000 Ghent, Belgium
b Department of Materials, Textiles and Chemical Engineering, Research Group CPMT, Ghent University, Technologiepark 915, 9052 Ghent, Belgium

ARTICLE INFO

Article history:
Received 23 May 2018
Received in revised form
4 September 2018
Accepted 11 November 2018
Available online 16 November 2018

Keywords:
Circular economy
Recycling
Open-loop
Benefit indicators
Plastic waste
Material cascading

ABSTRACT

Increasing the recycling of plastic waste is a key priority within Europe and its circular economy initiatives. The benefits of recycling however decrease until a cut-off point is reached where recycling becomes environmentally and economically too expensive to achieve a net benefit compared to disposal. To identify this point, suitable indicators with a life cycle perspective are needed. In this study, we analysed the existing Recyclability Benefit Rate and the Recycled Content Benefit Rate indicators, which express the potential environmental benefits from recycling compared to disposal (e.g. incineration) taking into account life cycle thinking. However, improvements of these indicators are still needed. The aim of this research was to advance the existing indicators by introducing improved equations. More specifically, we further developed these indicators in four aspects, i.e. (i) by including the final step (e.g. incineration) in the cascaded use of the material, (ii) by accounting for the same basket of products in the denominator as the one in the nominator of the indicator, (iii) by eliminating confusion about the calculated result when the denominator is negative, and (iv) by introducing a new parameter ‘d’ to account for the lifetime of the product made from recycled material compared to the product made from virgin material. These adjustments clarify and advance the monitoring of the environmental benefits of material cascading. The indicators were applied to a case of mixed and contaminated plastic waste, which showed that recycling is more environmentally beneficial than incineration in this case. The impact of injection moulding of the new product was significant due to its energy consumption, and higher for the recycled material. Future research could focus on an economic cost-benefit analysis to complement this environmental analysis. Additionally, the practical implementation of accounting for the lifetime difference between the recycled and the virgin material needs further research.

© 2018 Elsevier Ltd. All rights reserved.

1. Introduction

Managing plastic waste is a top priority in order to protect our environment from further plastic pollution (Xanthos and Walker, 2017). Besides protecting natural ecosystems from pollution, the proper management of plastic waste is crucial to conserve its resource potential as long as possible. In a circular economy, plastic waste is considered as a resource capable of substituting virgin material. The European Commission identifies plastic waste as a key priority in its ‘Action Plan for the Circular Economy’ (European Commission, 2015).

Several plastic waste treatment options are feasible depending on the quality of the waste. The quality of plastic streams can be reduced, for example, when several types of plastics get mixed and/or contaminated, e.g. during manufacturing of packaging, during waste collection at households. Separating these plastic waste streams can be technically very hard and therefore too expensive (Ghisellini et al., 2016). In case of plastic waste with a reduced quality, open-loop recycling and incineration are generally the only two feasible options (Huysman et al., 2017), besides disposal in a landfill as the last resort. Open-loop recycling is the recycling of a material from one product system into a different product system (ISO, 2006b), usually a low-value application. Quality loss in the recycled material compared to the virgin material is called downcycling. On the contrary, in closed-loop recycling the quality of the

## Page 2

To foster the transition to a circular economy, the European Commission published in the past decade several policy documents, such as 'Roadmap to a Resource Efficient Europe' (European Commission, 2011), 'Closing the loop - An EU Action Plan for the Circular Economy' (European Commission, 2015), 'European Strategy for Plastics in a Circular Economy' (European Commission, 2018a,b) and 'Monitoring framework for the circular economy' (European Commission, 2018b). Because the absence of adequate metrics for performance measurements was seen as a barrier to this transition, several institutions, in particular the European Commission itself, have been developing a wide range of quantitative indicators (Huysman et al., 2015b). Indicators that were developed from the product's end-of-life or waste perspective can be distinguished from indicators that focus on the new product designer's perspective. An example of the first group is the Recyclability Benefit Rate (RBR) (Ardente and Mathieux, 2014b), which is defined as the ratio of the net environmental savings that can be obtained from recycling a product, over the environmental burdens related to the linear life cycle of the product (virgin material production, manufacturing, use phase and disposal such as landfill or incineration). These savings and burdens are calculated as environmental impacts through Life Cycle Assessment (LCA). In the second group, the Recycled Content Benefit Rate (RCBR) (Ardente and Mathieux, 2014b) is a similar indicator, which can be used to evaluate the environmental benefits of introducing recycled materials in the manufacturing of a new product, compared to producing the product entirely from virgin material. This is an important indicator to boost the demand for recycled materials, which is the main necessity when the recycled materials have a low market value (European Commission, 2010). This is true for recycled plastics, of which the use in new products is low and often remains limited to low-value or niche applications. Current demand for recycled plastics accounts for only about 6% of plastics demand in Europe (European Commission, 2018a). In its vision for Europe's new plastics economy, the European Commission (2018a) sees by 2030 a four-fold increased demand for recycled plastics in Europe since 2015.

Although the mentioned indicators are developed in such a way that they can be broadly applied, adaptations to specific cases or general improvements are still needed. For example, Huysman et al. (2015a) further developed the original RBR indicator (Ardente and Mathieux, 2014b) in two aspects. First, the indicator was adapted for application on open-loop recycling, because the original indicator assumed that the recycled material will be used to replace the identical material as in the original product, which is only the case in closed-loop recycling. Second, the possibility of accounting for the multiple successive (cascaded) use of the material was introduced, which is a general improvement applicable to both closed-loop and open-loop recycling. However, the proposed indicator did not yet consider the final step in the cascaded use, i.e. incineration (or landfilling as the last resort). Considering the material's life cycle until the grave is essential to have a fair comparison between (i) recycling the material as long as possible until finally the material can still be incinerated for energy recovery and (ii) immediate incineration of the material for energy recovery. Additionally, Huysman et al. (2015a) did not account in the denominator of the RBR indicator for the same basket of products as the one in the nominator, which is not a fair comparison. By recycling the material for a certain number of cascades, a certain number of products is considered in the nominator, while similar products (made from virgin material) should be taken into account in the denominator. Further investigation in the equation of the RBR indicator is also needed when the net impact (burdens minus avoided burdens or benefits) in the denominator becomes negative (if benefits are larger than burdens), which causes the opposite sign for the calculated RBR result and thus confusion about whether recycling is more beneficial than disposal or not. It is possible that the net impact in the denominator is negative for a certain impact category, for example, when the product is incinerated with energy recovery, the avoided burden of virgin electricity (and heat) production is taken into account. In a similar way, the original RCBR indicator (Ardente and Mathieux, 2014b) could be improved by including the abovementioned aspects.

The lifetime of products is another important aspect in a circular economy, which is not considered in both of the abovementioned circular economy benefit indicators. In a circular economy, the resource potential of materials is preserved as long as possible, either by extending the lifetime of the products manufactured from them or by looping them back in the economic system (den Hollander et al., 2017). Den Hollander (2017) defined product lifetime as the duration of the period that starts at the moment a product is released for use after manufacture and ends when the product is no longer considered useful or significant by its user. Ardente and Mathieux (2014a) developed an indicator to assess the environmental benefits of the potential lifetime extension of a product. Lifetime extension is generally considered as favourable, although in the case of energy-using products it is not necessarily the optimal strategy because their substitution by more energy-efficient products could be more environmentally beneficial (Ardente and Mathieux, 2014a). When recycling materials into new products, the lifetime of the product made from recycled material compared to the product made from virgin material will affect the environmental benefits. A product with a shorter lifetime will generally be replaced earlier by a new product. Accounting for the product lifetime in the RBR indicator was already suggested by Huysman et al. (2015a) as a challenge for future development. In a similar way, the original RCBR indicator (Ardente and Mathieux, 2014b) could be improved by inclusion of the lifetime effect.

The objective of this paper is to advance the existing RBR and RCBR indicators by introducing improved equations. More specifically, we further developed these indicators in four aspects, i.e. (i) by including the final step (incineration) in the cascaded use of the material, (ii) by accounting for the same basket of products in the denominator as the one in the nominator, (iii) by eliminating confusion about the calculated result when the denominator is negative, and (iv) by introducing a new parameter 'd' to account for the lifetime of the product made from recycled material compared to the product made from virgin material. These adjustments should clarify and advance the monitoring of the environmental benefits of material cascading. The existing and improved indicators will be applied to a case of mixed and contaminated plastic waste, which is very challenging to recycle. In current practice, this waste is typically incinerated (Bonifazi et al., 2016; Ragaert et al., 2017). Our choice for such case can be explained by the fact that the benefits of recycling tend to decrease until a cut-off point is reached where recycling becomes environmentally and

## Page 3

economically too expensive to achieve a net benefit (Ghisellini et al., 2016).

2. Materials and methods

2.1. Further development of the indicators

2.1.1. Recyclability Benefit Rate (RBR)

The equation to calculate the RBR indicator for application on 1 cascade of open-loop recycling according to Huysman et al. (2015a) is presented in Eq. (1). The question what to do with product \(a_0\) at its end-of-life is under study: it can either be disposed (e.g. incineration) or it can be recycled into product \(a_1\). Because landfilling is seen as the last resort, we will assume incineration as the disposal option further on in this paper. The benefit of produced electricity (and heat) by incinerating waste is taken into account by calculating the impact of incineration as the net impact, i.e. the burdens of incineration minus the avoided burdens of virgin electricity (and heat) production. The indicator in Eq. (1) equals the ratio of the net environmental savings that can be obtained from recycling a product, over the net environmental burdens related to virgin material production and disposal. Eq. (2) shows how to calculate the RBR indicator for application on n cascades of open-loop recycling according to Huysman et al. (2015a).

\[
RBR_{OL,1,2015} = \frac{RCR\left(\frac{m_{v,a_1}}{m_{r,a_1}} V_a^* - R_a^* - a_1 + D_a^* \right)}{V_a^* + D_a^*} \times 100
\]

(1)

\[
RBR_{OL,1,2015} : \text{Recyclability Benefit Rate for 1 cascade [\%], version of Huysman et al. (2015a).}
\]

\[
RCR : \text{recycling rate [\%], defined as the ratio of the amount of recycled material produced over the amount of input waste material.}
\]

\[
m_{v,a_1} : \text{mass of virgin material used to produce product } a_1 \text{ [kg]}
\]

\[
m_{r,a_1} : \text{mass of recycled material used to produce the product } a_1 \text{ [kg]}
\]

\[
V_a^* : \text{impact of production of virgin material for the product } a_1 \text{ [impact unit/kg virgin material]}
\]

\[
R_a^* - a_1 : \text{impact of recycling the product } a_0 \text{ into the recycled material for product } a_1 \text{ [impact unit/kg recycled material]}
\]

\[
V_a^* - D_a^* : \text{impacts due to production of virgin material and disposal of the product } a_0 \text{ made from virgin material [impact unit/kg of product } a_0]
\]

\[
RBR_{OL,n,2015} = \frac{\sum_{i=1}^{n} \left( RCR_i \left(\frac{m_{v,a_i}}{m_{r,a_i}} V_a^* - R_a^* - a_{i-1} \right) + RCR^n D_a^* \right)}{V_a^* + D_a^*} \times 100
\]

(2)

with symbols previously not introduced:

\(n\): number of cascades [-]
\(RBR_{OL,n,2015}\): Recyclability Benefit Rate for n cascades [\%], version of Huysman et al. (2015a).
\(RCR\): recycling rate, assumed to be similar in each cascade [\%]
\(m_{v,a_i}\): mass of virgin material required to produce product \(a_i\) [kg]
\(m_{r,a_i}\): mass of recycled material required to produce product \(a_i\) [kg]
\(V_a^*\): impact of production of virgin material for the product \(a_i\) [impact unit/kg virgin material]
\(R_a^*\): impact of recycling the product \(a_{i-1}\) into the recycled material for product \(a_i\) [impact unit/kg recycled material]

2.1.2. Recycled Content Benefit Rate (RCBR)

The equation to calculate the RCBR indicator for 1 cascade according to Ardente and Mathieux (2014b) is presented in Eq. (3). For simplification we consider a product consisting of only one part. The question whether to introduce recycled material in a new to be designed product \(a_1\) is under study: it can either be produced entirely from virgin material or it can be produced (partially or entirely) from recycled material. The indicator in Eq. (3) equals the ratio of the net environmental savings that can be obtained from introducing recycled material in a product, over the net environmental burdens related to virgin material production, manufacturing, use and disposal.

\[
RCBR_{1,2014} = \frac{m_{r,a_1} \left( V_a^* - R_a^* - a_1 \right)}{V_a^* + M_{a_1,v} + D_{a_1,v} + D_{a_1,v}} \times 100
\]

(3)

with symbols previously not introduced:

\(RCBR_{1,2014}\): Recycled Content Benefit Rate for 1 cascade [\%], version of Ardente and Mathieux (2014b).
\(V_a^*\), \(M_{a_1,v}\), \(D_{a_1,v}\): impacts due to production of virgin material, manufacturing, use and disposal of the product \(a_1\) made from virgin material [impact unit/product]

2.2. Illustration with a case study

This section consists of four parts. First, the case study on plastic waste is described. Subsequently, the first three phases of the LCA study, i.e. goal and scope definition, inventory analysis and impact assessment, are described according to ISO 14040/14044 (2006a, b). The fourth and final phase, i.e. interpretation, is presented in the results and discussion section.

2.2.1. Description of the case study

An overview of the case study is presented in Fig. 1. The chosen case is open-loop recycling of plastics from household waste performed by the Belgian company ECO-oh!. This specific waste excludes PET and HDPE bottles, as in Belgium these are collected in the so-called PMD system, for which a separate non-profit organisation (Fost Plus) is responsible for the collection and recycling. The recycling process of ECO-oh! consists mainly of shredding, depollution, float-sink separation, drying, wind sifting and milling into granules or extrusion into pellets ('open-loop recycling part I' in Fig. 1). After the float-sink separation, two main recycled plastic outputs are distinguished: about 80% is the float fraction (PE and PP) and 20% is the sink fraction (mainly PET, PP, PVC and PS). The sink fraction also contains non-plastic contaminants such as aluminium. The PE-PP pellets are used to produce new products such as plant trays, compost bins, street or garden benches, etc. Because of its composition and low quality, today the company can only use the sink fraction as filling material in thick-walled products. The share of the sink fraction shows an increasing trend and is expected to increase further in the future, due to a changing composition of the input, due to a new collection scheme which will take effect from 2019 onwards (Coberec-GO4CIRCLE, 2018). When the quantity of the sink fraction becomes higher than what can be used as filling material, the surplus sink fraction would be incinerated unless its quality can be increased through additional separation processes. These additional processes can only be justified when a net benefit exists compared to incineration. Although economic benefits are the most determining factor for a feasible implementation in practice, we focus in this paper on environmental benefits. In this case study a modular tile for a green roof was designed and produced based on the sink fraction. The

## Page 4

additional processing steps that were necessary to bring the material to the required minimum quality are PVC removal (Near Infra Red (NIR) sorting), aluminium removal (eddy current sorting), and further (thermal) drying to decrease the moisture content from 0.5 to 0.02% ('open-loop recycling part II' in Fig. 1). The PVC removal is absolutely necessary to be able to process the mix with a reasonable quality and without corrosion affecting the equipment (Ragaert et al., 2017). Finally, the green roof tile is produced by injection moulding.

2.2.2. LCA

2.2.2.1. Goal and scope definition. The goal of the LCA is to quantify the environmental impacts (burdens and benefits) of the scenarios recycling and incineration, presented in Fig. 1, to feed the circular economy benefit indicators. The scope of the study is described by the system boundary (Fig. 1). The foreground system boundary starts when the plastic waste is delivered at the company ECO-oh!. The plastic waste is considered as burden-free, i.e. the environmental impacts associated with the production of the virgin

## Page 5

plastics and the manufacture of the product \(a_0\) are fully attributed to the first product \(a_0\) (cut-off approach (Allacker et al., 2014)). Because the question about what to do with the surplus sink fraction arises only after the ECO-oh! recycling process took place ('open-loop recycling part I' in Fig. 1), the impact of the ECO-oh! recycling process is included in both scenarios. In case of the scenario recycling, the additional processing steps ('open-loop recycling part II' in Fig. 1) to increase the quality of the surplus sink fraction (PVC and aluminium removal, and drying) are taken into account. The recovered PVC and aluminium are assumed to be recycled and, therefore, the avoided burdens from the virgin production of PVC and aluminium are taken into account. After that, injection moulding of the green roof tile is considered. The avoided burdens from the production of the green roof tile based on virgin material (PP) are taken into account. The use phase of the green roof tile is assumed to be negligible as it is not an energy-using product. After the use phase, the green roof tile is incinerated when considering 1 cascade, or it is again recycled when considering 2 cascades. In case of 2 cascades, we assume that, in Belgium, the green roof tile is collected with other household plastics (no individual collection) and becomes input of ECO-oh! again, and that the recycled material is used to produce again a green roof tile. After the second use phase the foreground system boundary also ends after the incineration of the green roof tile. More than 2 cascades were not considered in this case study. In case of the scenario incineration, incineration of the surplus sink fraction produced by ECO-oh! followed by the complete life cycle of the green roof tile made from virgin PP are taken into account (Fig. 1). The avoided burdens from the virgin production of electricity (and heat) in case of incineration (of the surplus sink fraction itself or of the end-of-life green roof tile or of the spruce) are considered.

When calculating the RBR indicator, the incineration scenario is compared to the recycling scenario. The functional unit is 1 kg of plastics from household waste (excluding non-plastic waste and moisture). When calculating the RCBR indicator, the production of the green roof tile based on recycled material is compared to the production based on virgin PP. The functional unit is 1 production unit of the green roof tile made from the recycled sink fraction or from virgin PP. Because of a different density, the weight of the green roof tile based on recycled material is 3.39 kg, while the weight of the virgin alternative is 2.33 kg.

2.2.2.2. Inventory analysis. Attention was paid to the quality of data used in this study by collecting data as representative as possible in terms of time, geography and technology. Primary data were collected for the ECO-oh! recycling process and the additional processes to improve the quality of the sink fraction. Data on the recycling process were received from the company ECO-oh! for the year 2016. ECO-oh! data include the detailed mass balance, the consumption of electricity, diesel, water and chemicals. The recycling rate was 97% when considering only the plastic mass balance (excluding non-plastic waste and moisture) (Fig. 1). The company purchased a green electricity mix, mainly produced from 85% hydropower (imported) and 12% wind energy. Infrastructure was not included due to unavailable data. Data on the electricity and heat consumption of the additional processes (PVC and aluminium removal, thermal drying) were gathered in close collaboration with industrial partners (Vanheede, BULK.ID and TOMRA) in order to obtain a good estimate for these processes at industrial scale. The recovered amounts of PVC and aluminium from the sink fraction were 80 and 7 kg per ton, respectively. For these processes, average electricity and heat produced in Belgium was assumed. Tables with the data inventory of the ECO-oh! recycling process and the additional processes to improve the quality of the sink fraction can be found in the supporting information. Also the used datasets from the ecoinvent v3.3 database to model incineration of the sink fraction and data about the production of electricity and heat per type of polymer are included in the supporting information.

Data for the background system (e.g. life cycle inventory data on diesel, tap water, electricity, heat, etc.), for the process of injection moulding, and for the avoided processes and products were retrieved from the ecoinvent v3.3 database. For injection moulding only data about electricity and heat consumption were included because they were considered as relevant for this case. When retrieving data from ecoinvent, we chose the data type 'Cut-off', which means that waste streams in the background system were modelled as burden-free. Information about the used datasets from ecoinvent can be found in the supporting information. Regarding data quality, the ecoinvent database is transparent about the quality of its datasets.

The green roof tile was produced entirely from recycled material, thus parameter p in Eqs. (4)–(7) equals 100%. Based on communication with the designers/manufacturers of the green roof tile, we considered a similar lifetime of the green roof tile made from recycled material compared to the green roof tile made from virgin PP, thus d in Eqs. (4)–(7) equals 1. To illustrate the effect of parameters p and d on the potential environmental savings, a sensitivity analysis is performed.

2.2.2.3. Impact assessment. Two impact assessment methods were chosen to obtain a broad coverage of environmental impacts, i.e. (i) Cumulative Exergy Extraction from the Natural Environment (CEENE) version 2013 (Alvarenga et al., 2013; Dewulf et al., 2007) and (ii) ReCiPe 2016 (H) Midpoint and Endpoint (Huijbregts et al., 2017). The CEENE method quantifies and adds up a very broad range of extracted natural resources (fossil + nuclear + renewable (wind and hydro energy) + water + mineral + metal + land = total) in terms of megajoule exergy (MJex). The RECIPE Midpoint method includes the impact categories Global Warming (kg CO₂-eq.), Stratospheric Ozone Depletion (kg CFC11-eq.), Ionizing Radiation (kBq Co-60 e.g.), Ozone Formation (kg NOₓ-eq.), Fine Particulate Matter Formation (kg PM2.5-eq.), Terrestrial Acidification (kg SO₂-eq.) and Freshwater Eutrophication (kg P-eq.), Terrestrial Ecotoxicity (kg 1,4-DCB e.g.), Freshwater Ecotoxicity (kg 1,4-DCB e.g.), Marine Ecotoxicity (kg 1,4-DCB e.g.), Human carcinogenic toxicity (kg 1,4-DCB e.g.), Human non-carcinogenic toxicity (kg 1,4-DCB e.g.), Land Use (m²a crop e.g.), Mineral Resource Scarcity (kg Cu-eq.), Fossil Resource Scarcity (kg oil e.g.) and Water Consumption (m³). The RECIPE Endpoint method includes the damage categories of Areas of Protection (AoPs) Human Health (DALY), Ecosystem Quality (species.yr) and Natural Resources (USD2013). In contrast to the total CEENE, the ReCiPe AoP Natural Resources only accounts for fossil, mineral and metal resources, but the latter quantifies the future surplus extraction costs of these non-renewable resources. The results of the CEENE method and the ReCiPe Endpoint method will be presented in the next section, whereas the ReCiPe Midpoint results are provided in the supporting information.

3. Results and discussion

3.1. Further development of the indicators

Fig. 2 represents the considered foreground processes in the calculation of the developed indicators for 1 cascade and for 2 cascades. Avoided burdens (e.g. the virgin production of electricity (and heat) in case of incineration) and background processes (e.g. tap water production) are taken into account but not shown in Fig. 2.

## Page 6

3.1.1. Recyclability Benefit Rate

We further developed Eq. (1) according to the comments mentioned in the introduction of this paper, resulting in the new indicator in Eq. (4). While the impacts of manufacturing and use were left out in Eq. (1) according to Huysman et al. (2015a), they were included in Eq. (4) for the sake of completeness. Whereas the denominator in Eq. (1) includes the production of virgin material in product \(a_0\), the denominator in Eq. (4) considers only the disposal of product \(a_0\), but followed by the impacts for the product \(a_1\) due to virgin material production, manufacturing, use and disposal. The reasoning behind this change is that we should only account for the future impacts caused by the decision about what to do with product \(a_0\) at its end-of-life. When product \(a_0\) is incinerated and thus no longer available to be recycled in product \(a_1\), we account for the life cycle impact of product \(a_1\) produced from virgin material in order to account for the same basket of products in the denominator as the one in the nominator.

Comparing the nominator between Eq. (1) and Eq. (4), we can see that the final step (incineration) in the cascaded use of the material \(D^*_{a_1,r}\) is now included in Eq. (4). By introducing parameter

## Page 7

d<sub>α1</sub> in Eq. (4), we can now account for the potential difference in lifetime between the product α<sub>1</sub> made from recycled material and the product α<sub>1</sub> made from virgin material. Additionally, by introducing parameter p<sub>α1</sub> in Eq. (4), we offer the possibility of substituting the virgin material in product α<sub>1</sub> only partially with cling and the larger the value the more beneficial is disposal compared to recycling. Eq. (5) shows how to calculate the new version of the RBR indicator for application on n cascades of open-loop recycling.

\[
RCR_{\alpha_0 \rightarrow \alpha_1} \left( \frac{m_{v, \alpha_1}}{m_{r, \alpha_1}} \left( (p_{\alpha_1} - (d_{\alpha_1} - 1)(1 - p_{\alpha_1})) V_{\alpha_1}^* + M_{\alpha_1, r}^* + U_{\alpha_1, r}^* + D_{\alpha_1, r}^* \right) \right) \\
- d_{\alpha_1} \left( R_{\alpha_0 \rightarrow \alpha_1}^* + M_{\alpha_1, r}^* + U_{\alpha_1, r}^* + D_{\alpha_1, r}^* \right) \\
+ D_{\alpha_0}^* (1 - d_{\alpha_1} (1 - RCR_{\alpha_0 \rightarrow \alpha_1})) \\
D_{\alpha_0}^* + RCR_{\alpha_0 \rightarrow \alpha_1} \frac{m_{v, \alpha_1}}{m_{r, \alpha_1}} \left( V_{\alpha_1}^* + M_{\alpha_1, v}^* + U_{\alpha_1, v}^* + D_{\alpha_1, v}^* \right) \times 100
\]

(4)

\[
RBR_{OL, 1.2018} = \frac{RCR_{\alpha_0 \rightarrow \alpha_1} \left( \frac{m_{v, \alpha_1}}{m_{r, \alpha_1}} \left( (p_{\alpha_1} - (d_{\alpha_1} - 1)(1 - p_{\alpha_1})) V_{\alpha_1}^* + M_{\alpha_1, r}^* + U_{\alpha_1, r}^* + D_{\alpha_1, r}^* \right) \right) \\
- d_{\alpha_1} \left( R_{\alpha_0 \rightarrow \alpha_1}^* + M_{\alpha_1, r}^* + U_{\alpha_1, r}^* + D_{\alpha_1, r}^* \right) \\
+ D_{\alpha_0}^* (1 - d_{\alpha_1} (1 - RCR_{\alpha_0 \rightarrow \alpha_1})) \\
D_{\alpha_0}^* + RCR_{\alpha_0 \rightarrow \alpha_1} \frac{m_{v, \alpha_1}}{m_{r, \alpha_1}} \left( V_{\alpha_1}^* + M_{\alpha_1, v}^* + U_{\alpha_1, v}^* + D_{\alpha_1, v}^* \right) \times 100
\]

(5)

If the denominator <0, \(RBR_{OL, 1.2018} = \frac{nominator}{denominator}\)

When \(RBR_{OL, 1.2018} > 0\), recycling the product α<sub>0</sub> for 1 cascade is environmentally more beneficial than disposal (e.g. incineration) of the product α<sub>0</sub>.

With symbols previously not introduced:

\(RBR_{OL, 1.2018}\): Recyclability Benefit Rate for 1 cascade [%], version of this study
\(RCR_{\alpha_0 \rightarrow \alpha_1}\): recycling rate from the product α<sub>0</sub> to the product α<sub>1</sub> [%]
\(p_{\alpha_1}\): proportion of the virgin material in the product α<sub>1</sub> substituted with recycled material [%]
\(d_{\alpha_1}\): the inverse of the lifetime of the product α<sub>1</sub> made from recycled material compared to the lifetime of the product made from virgin material [-], e.g. d = 2 when the product made from recycled material has half the lifetime of the product made from virgin material
\(M_{\alpha_1, v}^*\), \(U_{\alpha_1, v}^*\), \(D_{\alpha_1, v}^*\): avoided impact of manufacture, use and disposal of the product α<sub>1</sub> made from virgin material [impact unit/kg virgin material]
\(M_{\alpha_1, r}^*\), \(U_{\alpha_1, r}^*\), \(D_{\alpha_1, r}^*\): impacts due to manufacturing, use and disposal of the product α<sub>1</sub> made from recycled material [impact unit/kg recycled material]
\(M_{\alpha_0}^*\), \(U_{\alpha_0}^*\): impacts due to manufacturing and use of the product α<sub>0</sub> made from virgin material [impact unit/kg of product α<sub>0</sub>]

If the denominator <0, \(RBR_{OL, 1.2018} = \frac{nominator}{denominator}\)

When \(RBR_{OL, 1.2018} > 0\), recycling the product α<sub>0</sub> for 1 cascade is environmentally more beneficial than disposal (e.g. incineration) of the product α<sub>0</sub>.

## Page 8

If the denominator <0, \(RBR_{0L, n, 2018} = \frac{nonimator}{denominator}\) When \(RBR_{0L, n, 2018} > 0\), recycling the product \(\alpha_0\) for n cascades is environmentally more beneficial than disposal (e.g. incineration) of the product \(\alpha_0\). With symbols previously not introduced:

\(RBR_{0L, n, 2018}\): Recyclability Benefit Rate for n cascades [\%], version of this study
\(RCR_{\alpha_0 \rightarrow \alpha_i}\): (cumulative if \(i > 1\)) recycling rate from the product \(\alpha_0\) to the product \(\alpha_i\) [\%]
\(RCR_{\alpha_{i-1} \rightarrow \alpha_i}\): recycling rate from the product \(\alpha_{i-1}\) to the product \(\alpha_i\) [\%]
\(p_{\alpha_i}\): proportion of the virgin material in the product \(\alpha_i\) substituted with recycled material [\%]
\(d_{\alpha_i}\): the inverse of the lifetime of the product \(\alpha_i\) made from recycled material compared to the lifetime of the product made from virgin material [-], e.g. \(d = 2\) when the product made from recycled material has half the lifetime of the product made from virgin material

\[
RCR_{R1, 2018} = \frac{m_{v, \alpha_i} \left( (p_{\alpha_i} - (d_{\alpha_i} - 1)(1 - p_{\alpha_i})) V_{\alpha_i}^* + M_{\alpha_{1, r}}^* + U_{\alpha_{1, r}}^* + D_{\alpha_{1, r}}^* \right)}{-d_{\alpha_i} m_{r, \alpha_i} \left( R_{\alpha_0 \rightarrow \alpha_i}^* + M_{\alpha_{1, r}}^* + U_{\alpha_{1, r}}^* + D_{\alpha_{1, r}}^* \right)}
\]

(6)

\(M_{\alpha_{i, r}}^*, U_{\alpha_{i, r}}^*, D_{\alpha_{i, r}}^*\): impact of manufacture, use and disposal of the product \(\alpha_i\) made from virgin material [impact unit/kg virgin material]
\(M_{\alpha_{i, r}}^*, U_{\alpha_{i, r}}^*, D_{\alpha_{i, r}}^*\): impacts due to manufacturing, use and disposal of the product \(\alpha_i\) made from recycled material [impact unit/kg recycled material]
\(D_{\alpha_{i, r}}^*\): impact due to disposal of the product \(\alpha_i\) made from recycled material [impact unit/kg recycled material]

If the denominator <0, \(RCR_{R1, 2018} = \frac{nonimator}{denominator}\) When \(RCR_{R1, 2018} > 0\), introducing of recycled material in product \(\alpha_1\) for 1 cascade is environmentally more beneficial than producing product \(\alpha_1\) entirely based on virgin material. With symbols previously not introduced:

\(RCR_{R1, 2018}\): Recycled Content Benefit Rate for 1 cascade [\%], version of this study

\[
RCR_{R1, 2018} = \frac{m_{v, \alpha_i} \left( (p_{\alpha_i} - (d_{\alpha_i} - 1)(1 - p_{\alpha_i})) V_{\alpha_i}^* + M_{\alpha_{1, r}}^* + U_{\alpha_{1, r}}^* + D_{\alpha_{1, r}}^* \right)}{-d_{\alpha_i} m_{r, \alpha_i} \left( R_{\alpha_0 \rightarrow \alpha_i}^* + M_{\alpha_{1, r}}^* + U_{\alpha_{1, r}}^* + D_{\alpha_{1, r}}^* \right)}
\]

(7)

3.1.2. Recycled Content Benefit Rate

We further developed Eq. (3) according to the comments mentioned in the introduction of this paper, resulting in the new indicator in Eq. (6). While the denominator remains the same, the nominator is different. First, for the nominator in Eq. (3) it was assumed that 1 kg virgin material is substituted with 1 kg recycled material, therefore, it does not account for a potential density difference between virgin (for example virgin PP) and recycled material (recycled plastic mix) in the product \(\alpha_1\). Second, the impacts of manufacturing, use and disposal of product \(\alpha_1\) were left out in the nominator of Eq. (3), while a difference in these impacts may exist between the product \(\alpha_1\) made from virgin material and recycled material. The impact of manufacturing product \(\alpha_1\) based on recycled material, for example by injection moulding of recycled plastic material with a higher density than virgin plastic, may be higher than the impact of manufacturing product \(\alpha_1\) based on virgin plastic. Third, similar as for the RBR indicator, parameters \(p_{\alpha_i}\) and \(d_{\alpha_i}\) were introduced in Eqs. (6), (7) shows how to calculate the new version of the RCRB indicator for n cascades.

## Page 9

With symbols previously not introduced:

\[
\text{RCBR}_{n,2018}: \text{Recycled Content Benefit Rate for n cascades [\%], introduced in this study}
\]

3.2. Illustration with a case study

3.2.1. Indicator results

Fig. 3 presents the case study results of the former indicators and the new indicators proposed in this paper for 1 cascade and for 2 cascades (cfr. Fig. 2). A positive indicator result means that recycling of the surplus sink fraction followed by the life cycle of the green roof tile made from this recycled material (scenario recycling) is more environmentally beneficial than incineration of the surplus sink fraction followed by the life cycle of the green roof tile made from virgin PP (scenario incineration). A table with results, including the results for the ReCiPe Midpoint impact categories that are not presented in Fig. 3, can be found in the supporting information. Also the absolute values of the nominator and the denominator can be found in the supporting information.

Focusing first on the RBR indicators for 1 cascade (Fig. 3-A), the \( \text{RBRO}_{L,1,2018} \) is positive and higher than the \( \text{RBRO}_{L,1,2015} \) for the aggregated impact category \( \text{CEENE Total} \), the separate impact subcategories \( \text{CEENE Fossil, CEENE Metal and CEENE Mineral} \), and all three \( \text{ReCiPe Endpoints Human Health, Natural Ecosystems and Natural Resources} \). These higher results are mainly caused by a lower value for the denominator in case of \( \text{RBRO}_{L,1,2018} \). This lower denominator value is due to the fact that the virgin material production in product \( \alpha_0 \) (\( V_{\alpha_0}^* \)) is no longer considered as was explained in section 3.1.1, but replaced by the life cycle impacts for product \( \alpha_1 \). The latter are for these mentioned impact categories/endpoints lower than \( V_{\alpha_0}^* \) because less virgin PP is required to produce \( \alpha_1 \). The negative results for \( \text{RBRO}_{L,1,2018} \) for the impact subcategories \( \text{CEENE Renewable, CEENE Nuclear, CEENE Water and CEENE Land} \) mean that the scenario recycling is less beneficial compared to the scenario incineration. This is because we

Fig. 3. Results (selected; for more impact categories see supporting information) of the case study, with parameter \( p = 100\% \) and \( d = 1 \). HH: Human Health; NE: Natural Ecosystems; NR: Natural Resources. Impact categories with a false positive or false negative result are indicated with a red cross. (For interpretation of the references to color in this figure legend, the reader is referred to the Web version of this article.)

## Page 10

accounted for the benefits of incineration, i.e. the avoided burdens of average virgin electricity and heat produced in Belgium. The discrepancy between \(\text{RBR}_{0\text{L},1,2015}\) and \(\text{RBR}_{0\text{L},1,2018}\) is largest for the impact categories CEENE Nuclear and CEENE Land, which is caused by an error in the calculation of \(\text{RBR}_{0\text{L},1,2015}\) as was explained in section 3.1.1: the negative nominator and denominator for these impact categories cause a 'false positive' indicator result in case of \(\text{RBR}_{0\text{L},1,2015}\). When applying the instruction proposed in this paper "if the denominator <0, the nominator should be divided by the value of the denominator with a positive sign", \(\text{RBR}_{0\text{L},1,2015}\) would also be negative for the impact categories CEENE Nuclear and CEENE Land, which largely reduces the discrepancy between \(\text{RBR}_{0\text{L},1,2015}\) and \(\text{RBR}_{0\text{L},1,2018}\).

When including 2 cascades, \(\text{RBR}_{0\text{L},2,2018}\) is still positive for the same impact categories/endpoints compared to \(\text{RBR}_{0\text{L},1,2018}\). \(\text{RBR}_{0\text{L},2,2018}\), however, is lower than \(\text{RBR}_{0\text{L},1,2018}\) for all presented impact categories/endpoints except CEENE Mineral (Fig. 3-B). These lower results are mainly caused by a smaller increase in the nominator of \(\text{RBR}_{0\text{L},2,2018}\) compared to \(\text{RBR}_{0\text{L},1,2018}\). The smaller increase in the nominator of \(\text{RBR}_{0\text{L},2,2018}\) means that the environmental savings in the scenario recycling have decreased compared to the scenario incineration. First, this is again because we accounted for the benefits of incineration: in case of 2 cascades (cfr. Fig. 2) these benefits increase in the scenario incineration. Second, the impact of injection moulding of the green roof tile made from the recycled material with a 46% higher density than virgin PP (see section 2.2.2) is accordingly 46% higher than the impact of injection moulding based on virgin PP, because the reference flow of the ecoinvent dataset for injection moulding is 1 kg plastics as input for injection moulding. The contribution of injection moulding to the life cycle impact of a green roof tile is significant: for example, 37% of CEENE total of the life cycle starting from virgin PP production, over injection moulding of the green roof tile, until incineration is due to injection moulding. Fig. 3-B also shows that the \(\text{RBR}_{0\text{L},2,2018}\) is lower than the \(\text{RBR}_{0\text{L},2,2015}\) for all presented impact categories/endpoints except the impact subcategories CEENE Metal and CEENE Mineral, and the ReCiPe Endpoint Human Health. Two reasons explain these results. First, as abovementioned, \(\text{RBR}_{0\text{L},2,2018}\) is lower than \(\text{RBR}_{0\text{L},1,2018}\) (except for CEENE Mineral). Second, \(\text{RBR}_{0\text{L},2,2015}\) is higher than \(\text{RBR}_{0\text{L},1,2015}\) for all presented impact categories/endpoints except the impact subcategories CEENE Renewable, CEENE Nuclear and and CEENE Land. Because the denominator of \(\text{RBR}_{0\text{L},2,2015}\) and \(\text{RBR}_{0\text{L},1,2015}\) is completely the same (cfr. Eq. (2) and Eq. (1)), this can only be explained by a higher nominator in case of \(\text{RBR}_{0\text{L},2,2015}\), which is mainly due to the increased avoided burden of virgin PP production in case of 2 cascades. In the calculation of the \(\text{RBR}_{0\text{L},2,2015}\) an error was made for the impact subcategories CEENE Nuclear and CEENE Land. In case of CEENE Nuclear, the negative nominator and denominator cause a 'false positive' indicator result. In case of CEENE Nuclear, the positive nominator and the negative denominator cause a 'false negative' indicator result. Taking these errors into account, a large discrepancy between \(\text{RBR}_{0\text{L},2,2015}\) and \(\text{RBR}_{0\text{L},2,2018}\) remains for the impact categories CEENE Nuclear and CEENE Water. \(\text{RBR}_{0\text{L},2,2018}\) results in much lower values for these impact categories compared to \(\text{RBR}_{0\text{L},2,2015}\) because \(\text{RBR}_{0\text{L},2,2018}\) accounts for (i) the lower impacts of injection moulding in case of virgin material and (ii) the increased benefits due to incineration in case of 2 cascades.

Focusing on the RCRB indicators for 1 cascade (Fig. 3-C), the \(\text{RCRB}_{1,2018}\) is positive but lower than the \(\text{RCRB}_{1,2014}\) for all presented impact categories/endpoints, except the impact subcategories CEENE Renewable and CEENE Land for which \(\text{RCRB}_{1,2018}\) is negative (and lower than \(\text{RCRB}_{1,2014}\)). Because the denominator of \(\text{RCRB}_{1,2014}\) and \(\text{RCRB}_{1,2018}\) is completely the same (cfr. Eq. (3) and Eq. (6)), these results are explained by the difference in their nominator. The nominator of \(\text{RCRB}_{1,2018}\) is lower because, in contrast to \(\text{RCRB}_{1,2014}\), \(\text{RCRB}_{1,2018}\) accounts for (i) the lower impacts of injection moulding in case of virgin material and (ii) the density difference between virgin PP and the recycled material, leading to a lower avoided impact from virgin material production. In the calculation of the \(\text{RCRB}_{1,2014}\) an error was made for the impact subcategory CEENE Land: the negative nominator and denominator cause a 'false positive' indicator result. The large negative result for CEENE Renewable for both \(\text{RCRB}_{1,2014}\) and \(\text{RCRB}_{1,2018}\) is due to the green electricity mix used by the recycling company ECO-oh!. When the abiotic renewable energy resources are considered as freely available and their use not as an environmental burden (cfr. Huysman et al. (2015a)), the benefits of using recycled material in the green roof tile increase.

When including 2 cascades, Fig. 3-D only shows the results for the new indicator \(\text{RCRB}_{2,2018}\), because Ardente and Mathieux (2014b) did not consider more than 1 cascade. Compared to \(\text{RCRB}_{1,2018}\), \(\text{RCRB}_{2,2018}\) is lower for all presented impact categories/endpoints except the impact subcategory CEENE Mineral and the ReCiPe Endpoints Human Health and Natural Ecosystems. Whether \(\text{RCRB}_{2,2018}\) is lower than \(\text{RCRB}_{1,2018}\) or not, the reason behind the difference is similar, i.e. incineration at the product's end-of-life. When \(\text{RCRB}_{2,2018}\) is lower than \(\text{RCRB}_{1,2018}\), this means that the increased benefits of avoided virgin electricity and heat production due to incinerating 2 products \(x_1\) and \(x_2\) made from virgin material instead of 1 product \(x_2\) made from recycled material compensate for the increased burdens due to the incineration processes. On the other hand, when \(\text{RCRB}_{2,2018}\) is higher than \(\text{RCRB}_{1,2018}\), this means that the increased benefits of avoided virgin electricity and heat production due to incinerating 2 products \(x_1\) and \(x_2\) made from virgin material instead of 1 product \(x_2\) made from recycled material are not large enough to compensate for the increased burdens due to the incineration processes.

3.2.2. Discussion and sensitivity analysis for parameters \(p\) and \(d\)

The main conceptual difference between the new version of the RBR and the RCRB indicator proposed in this paper is that the RCRB indicator does not account for the incineration of the first product \(x_0\) in the reference situation in which it is not recycled. This is because the focus of the RCRB indicator is on the new product designer's perspective instead of the previous product's end-of-life or waste perspective. However, from a life cycle perspective we can conclude that the RBR indicator is more comprehensive than the RCRB indicator. Because we accounted (in both indicators), in addition to the burdens of incineration, for the benefits of incineration, i.e. the avoided burdens of average virgin electricity and heat produced in Belgium, the LCI dataset for the avoided electricity and heat production has an important influence on the RBR result. A sensitivity analysis for the electricity

## Page 11

product. Should the source material be injection grade (like ELV or WEEE polymers) or should the chosen new product be an extrusion product (like plastic boards for a picnic bench), energy consumption would be reduced drastically. The virgin PP from the comparison is an injection-grade. As such, we risk a skewed perception that the material being recycled would be a cause for higher energy consumption, while in fact it is the viscosity of the sourced polymers.

In this case study, we have assumed that the collection efficiency for the green roof tile is 100%, going either to incineration or recycling. It is, however, important to note that the building's end of life is complex and that the material's recovery largely depends on the functioning of the local collection scheme. For cases where the collection efficiency is lower than 100%, future adjustments of the equations should account for additional material losses.

Fig. 4 presents a sensitivity analysis for parameters p and d in Eqs. (4)–(7). A table with results, including the results for the ReCiPe Midpoint impact categories that are not presented in Fig. 4, can be found in the supporting information.

In the presented results of the case study (section 3.2.1) parameters p and d were both equal to 1 in both the first and the second cascade. Fig. 4 compares the latter results with three other scenarios, i.e. (i) \( p = 0.8 \); \( d = 1 \) to show the effect of parameter \( p \), (ii) \( p = 1 \); \( d = 2 \) to show the effect of parameter \( d \), and (iii) \( p = 0.8 \); \( d = 2 \) to show the combined effect of parameters \( p \) and \( d \). Decreasing parameter \( p \) from 1 to 0.8 means a 20% reduction in the proportion of recycled material in the green roof tile. Reducing parameter \( p \) and keeping parameter \( d \) equal to 1 shows always a reduction in the environmental benefits of the recycling scenario compared to the incineration scenario for all impact categories/endpoints and for all indicators (Fig. 4A–D). Increasing parameter \( d \) from 1 to 2 stands for a 50% reduction in the lifetime of the green roof tile made from recycled material compared to the green roof tile made from virgin material. Raising parameter \( d \) and keeping parameter \( p \) equal to 1, however, shows a reduction or an increase in the environmental benefits of the recycling scenario compared to the incineration scenario depending on the impact category/endpoint. The ReCiPe Endpoints Human Health and Natural Ecosystems show a decrease when raising parameter \( d \) and keeping parameter \( p \) equal to 1 for all indicators (Fig. 4A–D). On the other hand the CEENE total impact category and the ReCiPe Endpoint Natural Resources increase. An increase in the environmental benefits of the recycling scenario compared to the incineration scenario means that the increased benefits of avoided virgin electricity and heat production due to incinerating 2 recycled products (instead of 1 recycled product) for each cascade compensate for the increased burdens due to the additional incineration process and due to the additional recycling and manufacturing processes.

The practical implementation of accounting for the lifetime difference between the product made from recycled material and the one made from virgin material needs further research. For example, how to predict the lifetime of a new product? Lifetime can

## Page 12

be interpreted in different ways, e.g. the economic lifetime (determined by the opportunity cost) and the technical lifetime (Ardente and Mathieux, 2014a). If lifetime would be determined based on the quality of the material, how to measure this quality? As pointed out by Huysman et al. (2017), the measurement of quality is a major challenge, which can be based also on physical or economic parameters.

4. Conclusions and perspectives

By further developing the existing Recyclability Benefit Rate (RBR) and the Recycled Content Benefit Rate (RCBR) indicators, this paper clarifies and advances the monitoring of the environmental benefits of material cascading. Application of the existing and new indicators to a case of mixed and contaminated plastic waste shows that the adjustments have clear and not to be underestimated effects on the results.

Overall, the case study showed that the scenario recycling is more environmentally beneficial than the scenario incineration. By presenting a broad and detailed range of impacts, this paper showed that for some impact categories recycling could be less beneficial than incineration (e.g. land use). However, these cases are limited, and the results for the broad endpoints (Human Health, Natural Ecosystems and Natural Resources) and the aggregated impact category CEENE total representing overall natural resource consumption were favourable for recycling. However, some attention points can be concluded from this case study. First, the impact of injection moulding is large due to its energy consumption. Research into the reduction of the energy consumption or using more renewable energy are recommended, either by sourcing other secondary materials for injection moulding or applying the current waste fraction in an extrusion process.

Second, each case of waste is different and it depends on several case-specific aspects whether recycling becomes environmentally and economically too expensive to achieve a net benefit compared to incineration. Examples of case-specific aspects are the origin of the avoided electricity and heat in case of incineration, and the additional efforts needed to increase the quality of the recycled material to a minimum required level. However, certain material preparation steps could become unnecessary, thus further reducing the overall impact. It is not beyond imagination that PVC will be banned as a packaging material in the near future, as its presence in mixed plastic waste is a known bottleneck for effective recycling and the recently published EU Plastics Strategy (European Commission, 2018a) literally mentions that 'substances hampering recycling processes (will) have been replaced or phased out.'

Future research could focus on an economic cost-benefit analysis to complement the environmental analysis of this study. Additionally, the practical implementation of accounting for the lifetime difference between the product made from recycled material and the one made from virgin material needs further research. Also, future adjustments of the equations could account for additional material losses due to inefficient collection. Finally, it would be interesting to apply the indicators in a broader circular economy context, e.g. for bio-based products.

Acknowledgements

The authors wish to thank Bart Van Gorp from Eco-oh!, and Peter Segers and Harry Westerbeek from Suez for their support and the provided data. We are grateful towards Jeroen Blancke from Vanheede, Bart Vanpoucke from BULK.ID and Sylvain Merhand from TOMRA for their help in estimating the electricity and heat consumption of the additional processes. The authors acknowledge Els Dubois and Lore Veelaert from the University of Antwerp for their contribution in designing the green roof tile, and MSc student Gianni Vyncke from Ghent University for his contribution in the design, production and testing of the green roof tile. The authors were financially supported by Flanders Innovation and Entrepreneurship within the TETRA-IWT project "Design from Recycling" (150151).

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2018.11.110.

References

Allacker, K., Mathieux, F., Manfredi, S., Pelletier, N., De Camillis, C., Ardente, F., Pant, R., 2014. Allocation solutions for secondary material production and end of life recovery: proposals for product policy initiatives. Resour. Conserv. Recycl. 88, 1–12. Alvarenga, R.A.F., Dewulf, J., Van Langenhove, H., Huijbregts, M.A.J., 2013. Energy-based accounting for land as a natural resource in life cycle assessment. Int. J. Life Cycle Assess. 18, 939–947. Ardente, F., Mathieux, F., 2014a. Environmental assessment of the durability of energy-using products: method and application. J. Clean. Prod. 74, 62–73. Ardente, F., Mathieux, F., 2014b. Identification and assessment of product's measures to improve resource efficiency: the case-study of an Energy using Product. J. Clean. Prod. 83, 126–141. Bonifazi, G., Di Maio, F., Potenza, F., Serranti, S., 2016. FT-IR analysis and hyperspectral imaging applied to postconsumer plastics packaging characterization and sorting. IEEE Sensor. J. 16, 3428–3434. Coberec-GO4CIRCLE, 2018. Technische, technologische en economische belemmeringen voor de terugwinning van onderdelen en de recyclage van producten in België. Taakomschrijving DG5/PP/NDS/17012. Ontwerp-eindverslag over de belangrijkste afvalstroom: PMD. Finale versie – 09.04.2018. den Hollander, M.C., Bakker, C.A., Hultink, E.J., 2017. Product design in a circular economy. Development of a typology of key concepts and terms. J. Ind. Ecol. 21, 517–525. Dewulf, J., Bosch, M.E., De Meester, B., Van der Vorst, G., Van Langenhove, H., Hellweg, S., Huijbregts, M.A.J., 2007. Cumulative exergy extraction from the natural environment (CEENE): a comprehensive life cycle impact assessment method for resource accounting. Environ. Sci. Technol. 41, 8477–8483. European Commission, 2010. ILCD Handbook: General Guide for Life Cycle Assessment - Detailed Guidance. Joint Research Centre. European Commission, 2011. COM(2011) 571 Final. European Commission - Communication: Roadmap to a Resource Efficient Europe. European Commission, 2015. COM(2015) 614 Final. Communication from the Commission to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions. Closing the Loop – An EU Action Plan for the Circular Economy. European Commission, 2018a. COM(2018) 28 Final. Communication from the Commission to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions. A European Strategy for Plastics in a Circular Economy. European Commission, 2018b. COM(2018) 29 Final. Communication from the Commission to the European Parliament, the Council, the European Economic and Social Committee and the Committee of the Regions on a monitoring framework for the circular economy. European Union, 2008. Directive 2008/98/EC of European Parliament and of the Council of 19 November 2008 on Waste and Repealing Certain Directives. Ghisellini, P., Cialani, C., Ulgiati, S., 2016. A review on circular economy: the expected transition to a balanced interplay of environmental and economic systems. J. Clean. Prod. 114, 11–32. Huijbregts, M.A.J., Steinmann, Z.J.N., Elshout, P.M.F., Stam, G., Verones, F., Vieira, M., Zijp, M., Hollander, A., van Zelm, R., 2017. ReCiPe 2016: a harmonised life cycle impact assessment method at midpoint and endpoint level. Int. J. Life Cycle Assess. 22, 138–147. Huysman, S., De Schaepmeester, J., Ragaert, K., Dewulf, J., De Meester, S., 2017. Performance indicators for a circular economy: a case study on post-industrial plastic waste. Resour. Conserv. Recycl. 120, 46–54. Huysman, S., De巴aveye, S., Schaubroeck, T., Meester, S.D., Ardente, F., Mathieux, F., Dewulf, J., 2015a. The recyclability benefit rate of closed-loop and open-loop systems: a case study on plastic recycling in Flanders. Resour. Conserv. Recycl. 101, 53–60. Huysman, S., Sala, S., Mancini, L., Ardente, F., Alvarenga, R.A.F., De Meester, S., Mathieux, F., Dewulf, J., 2015b. Toward a systematized framework for resource efficiency indicators. Resour. Conserv. Recycl. 95, 68–76. ISO, 2006a. ISO International Standard 14040: Environmental Management – Life Cycle Assessment – Principles and Framework. International Organization for Standardization, Geneva, Switzerland, p. 20. ISO, 2006b. ISO International Standard 14044: Environmental Management – Life

## Page 13

<table>S. Huysveld et al. / Journal of Cleaner Production 211 (2019) 1–1313Cycle Assessment – Requirements and Guidelines. International Organization for Standardization, Geneva, Switzerland, p. 46.Ribeiro, I., Peças, P., Henriques, E., 2015. Modelling the energy consumption in the injection moulding process. Int. J. Sustain. Manuf. 3, 289–309.Plastics Europe, 2016. Plastics – the Facts 2016. An Analysis of European Plastics Production, Demand and Waste Data. Plastics Europe, Brussels.Xanthos, D., Walker, T.R., 2017. International policies to reduce plastic marine pollution from single-use plastics (plastic bags and microbeads): a review. Mar. Pollut. Bull. 118, 17–26.Ragaert, K., Delva, L., Van Geem, K., 2017. Mechanical and chemical recycling of solid plastic waste. Waste Manag. 69, 24–58.</table>

