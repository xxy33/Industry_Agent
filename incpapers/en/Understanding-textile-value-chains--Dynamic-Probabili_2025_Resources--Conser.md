## Page 1

Full length article

Understanding textile value chains: Dynamic Probabilistic Material Flow Analysis of textile in the European Union

Loredana Napolano\textsuperscript{a}, Jacopo Foschi\textsuperscript{b}, Carla Caldeira\textsuperscript{a}, Dries Huygens\textsuperscript{a}, Serenella Sala\textsuperscript{a,}\textsuperscript{*}

\textsuperscript{a} European Commission- Joint Research Center, Brussels, Belgium
\textsuperscript{b} Unisystems S.m.s.a., Belgium

A B S T R A C T

Keywords:
Textiles value-chain
Mass flow analysis
Apparent consumption
Separately collected textile
Textiles recycling
Textiles sorting

Textile production and consumption has been increasing over time, along with an increase in waste production. However, there is a substantial gap in knowledge about the textile flows. The European Union has set ambitious target in relation to circularity of the textile sector. Hence, it is essential to understand the complex system of textile production, consumption and disposal to identify the most effective pathways towards circularity. To the best of our knowledge, an overview of textiles flows throughout the whole EU textiles value chain, including both products manufacturing and end of life, remains elusive. To address this gap, this study presents a Dynamic Probabilistic Mass Flow Analysis (DPMFA) of textiles in the EU-27 in the year 2019 (reference year) and 2035 (baseline). It is estimated that annually 11 Mt of used and waste textiles are generated in the EU, of which approximately 80% are either incinerated or landfilled (8.5 Mt).

1. Introduction

Textile production and consumption has been increasing over time, along with an increase in waste production and associated impacts. This has been particularly relevant in developed countries, where consumption patterns evolved towards increased consumption, reduced durability of products, incidence of fast fashion in the market. On a global scale, it has been estimated that the textile sector consumed more than 79 billion m\textsuperscript{3} of water in 2015, emitted 1715 Mt of CO\textsubscript{2}eq emissions and generated over 92 Mt of waste in 2017 (Amicarelli and Bux, 2022). Considering its relevant social role and significant environmental impacts, the textile sector is addressed by the UN Sustainable Development Goals (UN, 2015) which aims at strengthening competitiveness and innovation in the textile sector through textile collection and reuse. Focusing on the European Union (EU) consumption of textiles, this has the fourth highest impact on the environment and climate change, after food, housing, and mobility, and the third highest impact on water consumption and land use (EEA, 2021; Sala and Sanye-Mengual 2022). The impacts occur along the entire textile value chain, including in waste management (Sandin, and Peters, 2018) in 2020, the European Commission identified textiles as a key value chain in the Circular Economy Action Plan (European Commission, 2020), addressing the entire value chain, namely how textiles are designed, consumed, and recycled and how to ensure that waste is minimised and resources used are kept in the EU economy for as long as possible. With respect to waste management, the EU strategy for sustainable textiles (European Commission, 2022) envisages instating a circular textiles ecosystem that has sufficient capacities for innovative fibre-to-fibre recycling, while incineration and landfilling of textiles would be reduced to the minimum. The 2023 proposal for revision of the European Waste Framework Directive (2008/98/EC, European Commission, 2018) imposes to all European Member States to set up separate collections for textiles by 2025 (European Commission, 2023). Whereas separate collection can leverage a more sustainable textile waste management system, information on mass textile flows in the EU is required to understand the magnitude of the textile waste management problems, and to design and implement on-the-ground actions that foster change. Studies focused on the textile industry have mostly considered i) textile waste and recycling practices and challenges (Juanga-Labayen et al. (2022); Leal Filho, et al. (2019); Athanasopoulos and Zabaniotou (2022); Circle Economy, Eigen Dreads, & Fashion for Good (2022)); ii) sustainable solutions for textile sectors and supply chain (Palacios-Mateo, et al. (2021); Kazancoglu et al. (2020); Abreu et al. (2021)); iii) environmental impacts of textiles (Wiedemann et al. (2020); Muthu (2020); la Rosa and Gramatikos (2019)). Nonetheless, few studies identified and estimated all textile material flows, along their entire life cycle under quantitative and

\textsuperscript{*} Corresponding author.
E-mail address: Serenella.SALA@ec.europa.eu (S. Sala).

https://doi.org/10.1016/j.resconrec.2024.107888
Received 25 March 2024; Received in revised form 12 July 2024; Accepted 26 August 2024
Available online 13 September 2024
0921-3449/© 2024 The Authors. Published by Elsevier B.V. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

qualitative perspective (Norup et al., (2019), Amicarelli and Bux (2022), Köhler et al. (2021), EEA (2019)), that could help to identify the main problems observed in textile waste management. Focusing on the circular economy perspectives in the EU textile sector, Köhler et al. (2021) identified data gaps in relation to textile flows within the EU, particularly for post-consumer textiles waste from apparel (e.g., separate collection, treatment of separately collected textiles). Eurostat (Eurostat, 2022a) also collects information on textile waste generation and treatment, based on the Regulation on waste statistics (EC) No. 2150/2002, amended by Commission Regulation (EU) No. 849/2010. However, two problems arise with these generated data: (i) there is no consistent and generally applicable definition of “textile waste” laid down in EU legislation, and (ii) Member States are free to decide on the data collection methods (e.g., surveys, administrative sources, statistical estimations, or some combination of methods). Hence, data reported for textiles production and waste are incomplete, both in terms of absolute textile waste flows in the EU and types of textiles (in terms of chemical composition, sorts of products). Therefore, nowadays, a current reliable and accurate overview of the textile’s flows, including textiles waste in Europe is missing.

This study presents a Dynamic Probabilistic Mass Flow Analysis (DPMFA) of the textiles flow in EU. The Mass Flow analysis (MFA) model is dynamic by considering the durability of textile goods and the storing by consumers. Besides, parameters of the model were described by probability distribution, to propagate their uncertainty and get probabilistic results. The DPMFA model starts from the recent studies (EEA, 2019; Köhler et al., 2021), but further expands the boundaries to textiles other than apparel and household textiles and includes also non-woven and technical textiles. In addition, it also focusses on textile waste management, including waste generated during the production and retail life stage of textiles. The DPMFA thus details the amounts of fibres, yarns, fabrics, and finished products flowing along the textiles value chain (post-industrial waste), as well as pre- and post-consumer waste. Imports and exports of textiles are likewise considered. Waste flows (separate collection and sorting, re-use, recycling, landfilling and energy recovery) are estimated, in order to highlight priority areas to improve in textile waste management system. Moreover, flows composition in terms of product type (clothing, household and technical textiles) and fibre type (e.g., acrylic, polyester, cotton, wool etc.) have been also added to the model. In addition, considering that uncertainty is associated to many flows and parameters (e.g. finished products life expectancy, share of separate collection,) an uncertainty analysis of results has been also conducted.

2. Materials and methods

This section presents an overview of the approach followed, including: (i) the definition of textile products, waste, and (ii) system boundaries (Section 2.1), (ii) the accounting methodology of the DPMFA (Section 2.2) from manufacturing to waste treatment nodes, including the assumptions and methods for projection of DPMFA results in a future baseline scenario (Section 2.2.6) (iii) and the uncertainty assessment (Section 2.3).

2.1. Scope of the study: definition of textile products, textile waste, and system boundaries

This study considered the supply chain and waste management and treatment operations of the textile sector in the EU in 2019. This year was chosen as most recent year with sufficient data availability before the Covid-19 pandemic, whose effects on the global economy and industry are out of this study scope. Raw, semi-finished and finished products made of at least 80% of textile fibres were considered as textiles products and included in the scope, following the definition of textiles as per EU regulation (Regulation (EU) No 1007/2011). Footwear products were included too, as an exception, despite their share of non-textile material is often higher than 20% (e.g., presence of rubber, leather, metal, plastics, etc.), because they still contain a relevant amount of textile material. In line with the recently launched Commission proposal of the amended Waste Framework Directive (2008/98/EC), used and waste textiles, textile-related and footwear products that are separately collected are defined as waste upon collection in this study. Two different textile waste fractions were considered:

- Post-industrial and pre-consumer waste, originated from losses of the manufacturing processes, as well as waste generated at retail stage (e.g. unsold textiles).
- Post-consumer waste, corresponding to all textile products discarded by private consumers and commercial activities

In addition, unsold textiles that are not re-used are budgeted in this study. Three main categories of post-consumer waste products can be discerned:

- Clothing and footwear (apparel): trousers, t-shirts, sweaters, coats, footwear<sup>1</sup>, dresses, apparel accessories such as scarves, handkerchiefs, etc.;
- Household (home) textiles: curtains, bed linen, carpets, etc.;
- Technical textiles: used textiles from professional textile applications: automotive applications, medical textile, agro textile, protective equipment, etc.

Note that technical textiles, meaning any textile product manufactured for non-aesthetic purpose where instead function is the primary design criterion (automotive applications, medical textile, agro-textile, protective equipment, etc.), are distributed amongst both household and professional applications.

As commonly reported in the literature, natural and synthetic fibres are considered as the starting point of the textile supply chain, leaving out extraction of raw materials, being agricultural cultivation of cotton and other relevant vegetables and production and processing of petrochemicals. Starting from the amount of fibres produced and imported in the EU, the scheme of nodes and flows of the DPMFA model describing the textile system is conceived as the sequence of three main stages, being (i) manufacturing, (ii) retail and use, (iii) waste collection and treatment<sup>2</sup>. The manufacturing is further divided into manufacturing of yarns, fabrics, and finished textile products. Yarn production corresponds to the process of spinning fibres into yarns, which are then transformed into fabrics mainly by weaving and knitting. Then fabrics are used to produce finished products to be placed on the market. Non-woven textiles products, namely textile products which are not produced by weaving or knitting, were also considered in the DPMFA scope. Production of non-woven textiles was considered as part of the finished textiles production step. Extra-EU import of yarns, fabrics, finished products and waste are included in the scope additional input to the DPMFA. Exported or reused yarns, fabrics, and finished products and incinerated, landfilled, or recycled waste are the sinks (outputs) of the DPMFA. The conceptual scheme of the DPMFA model nodes and flows is illustrated in Fig. 1. Detailed assumptions and accounting methodology for each flow of the DPMFA are reported in Section 2.2.

2.2. Dynamic Probabilistic Material Flow Analysis model

The accounting methodology followed a dynamic and probabilistic

## Page 3

approach. A dynamic perspective is necessary as most textiles reach their end-of-life at a moment posterior to their production year. After purchase, textiles were assumed to be discarded by the first user considering a product-specific average lifetime of the textile product ("in-use stock", see Section 2.2.3). Differently, no material is assumed to be stored during manufacturing stages (i.e., before placement on the market) and during waste management and treatment. Hence, textile production and purchase are assumed to occur within the same reference year, whereas impacts of textile waste management for a specific reference year are dependant upon the quantities and types of textiles purchased at an earlier point in time. The existence of an in-use stock of textiles, acting as a size and time buffer, thus affects the accounting methodology of the flow of textile products reaching the end of life (i.e., discarded after use), as detailed in Section 2.2.3. Besides, limited data availability and inconsistent scopes and results among past research studies represent significant sources of uncertainty, which is addressed by means of a probabilistic approach. Where possible, inputs and parameters of the DPMFA model were described by probability distributions based on available data, as detailed in corresponding sections, and their uncertainty was propagated on DPMFA estimated through Monte Carlo approach (Section 2.3).

2.2.1. Manufacturing

Flows of domestic production, import and export of fibres, yarns, fabrics and finished textiles were estimated using the Prodcom database (Eurostat, 2022b), which contains data on domestic production of manufactured goods and related external trade for the EU. A total of 342 products were considered in the scope of this study and mapped to the corresponding flow in the DPMF (see Table SM1). For each selected product, three indicators from the Prodcom database were used, being:

- **Production quantity**: this is result of manufacturing of products taking place in the EU and it was considered in the DPMFA model as the product mass flowing from one manufacturing stage to the next one. For example, production of "Cotton fabrics" represents a mass flowing from fabrics production to finished textiles production.
- **Import quantity**: it represents the mass of product imported from extra-EU countries. In this case the manufacturing stage generating the product takes place outside EU, so this data is considered in DPMFA as a mass flow input to the subsequent manufacturing stage. For example, import of "Cotton fabrics" will be a mass flow input to finished textiles production.
- **Export quantity**: it represents the mass of product exported to extra-EU countries and is considered in DPMFA as output mass flow from the manufacturing stage which is generating the product.

Production quantity of each product was reduced by an amount equal to export quantity, to avoid double counting. Data from 2000 to 2021 were considered in the analysis for both the calculation of the discarded textiles (Section 2.2.3) and the development of baseline DPMFA scenario (Section 2.2.6).

In case no data were available for import and export, data from Comext (Eurostat, 2022c) dataset were used, if available. In addition, in case of some products, quantities are originally expressed in pairs (e.g., footwear, gloves), number of items (many clothing products) or \( m^2 \) (fabrics). Clothing and footwear products mass expressed as pairs or number items was converted into kg applying conversion factors assumed in the Draft of the Product Environmental Footprint Category Rules (PEFCR for Apparel and Footwear (Quantis 2021) for sub-categories of products. Household products expressed as pieces were converted based on coefficients found on online sources (Carpets Closeouts, 2019; Sleep Foundation, 2023). Conversion factors assumed for all units are reported in Table SM2.

Losses during manufacturing processes were estimated by means of coefficients from (Sadowski et al. (2021)). Manufacturing losses equal to 8%, 13%, and 20% are attributed to yarns, fabrics and finished textiles production, respectively (see Table SM3). The estimated manufacturing losses are in line with the information reported in the EU textile strategy, which reports that in factories 25–40% of all fabric used is either leftover or becomes waste (Aus et al. (2021)).

Mass balance at yarns, fabrics and finished textiles production nodes can be then written as:

\[
\text{Input} = P_{ps} + I_{ps} \tag{1}
\]

\[
\text{Output} = P + E + L \tag{2}
\]

\[
\text{Input} = \text{Output} \tag{3}
\]

Where:

- Pps is the Production of the previous stage of the manufacturing supply chain
- Ips is the import of the previous stage of the manufacturing supply chain
- P is the production of the considered stage
- E is the export of the considered stage
- L is the losses of the considered stage

Errors in measurements or in definition of DPMFA scope can cause the mass balances described in \textit{Input} = \textit{Out} (Equation 3 not to be closed. Therefore, a step is added to rescale output flows to achieve closed mass balances. For each manufacturing node, flows were rescaled as follows:

\[
\alpha_i = \frac{\text{Output}_{i,obs}}{\sum \text{Output}_{i,obs}} \tag{4}
\]

## Page 4

Output<sub>mod</sub> = α<sub>i</sub>Input

where:

- output<sub>obs</sub> is the ith output flow of given node as it is calculated before rescaling (obs=observed).
- input<sub>mod</sub> is the sum of input flows to the node.

α<sub>i</sub> can be the in interpreted as the transfer coefficient to calculate output flow for the given node.

In order to properly quantify the import, export, and production quantities of each considered textile product, outlier identification and removal and data gap filling has been assessed.

Outlier removal was performed on data retrieved from Prodcom database (Eurostat 2022b) according to the following two-step procedure, which was applied to each import, export, and production time series of products:

- Time series decomposition: linear trend in time of import, export, and production data from 2000 to 2021 was calculated by linear regression and subtracted from raw data.
- Outlier identification and removal: outliers were identified according to the interquartile range rule. Any data point whose residual after time decomposition (previous step of the procedure) falls out of interquartile range of the whole time series (for a single product and indicator) is identified as outlier and removed.

No seasonality was assumed, since periodic behaviour was not expected in yearly import, export, and production of manufactured goods in such short time window.

Data gaps, both existing in Prodcom data (Eurostat 2022b) and originated by outlier removal procedure, were filled according to two methods:

- Data gaps in time series (of single product and indicator) with at least 3 observations available were filled by linear interpolation. In case data gaps fell out of the interpolation range, the available data point at the closest interpolation range extreme is used as extrapolation.
- Data gaps in time series with less than 3 observations available were filled with the mean value of available data points.

In case no data were available for import and export time series, data from Comtext dataset (Eurostat 2022c) were used and same outlier removal and data gap filling procedure was applied. In such case, mapping between Prodcom codes and Comtext codes (Combined Nomenclature, CN) was necessary. Since such mapping is a many-to-many correspondence, mass of Comtext codes was equally divided among corresponding Prodcom codes, in case of a many-to-one relationship between Prodcom and Comtext codes.

2.2.2. Retail and use

“Retail” includes activities selling finished textile products in EU. “Use” indicates the use of textile products by consumers. Input flow of the retail node was calculated as:

\[
\text{Retail}_n = \text{Import}_{\text{fin. prod.}} + \text{Production}_{\text{fin. prod.}} - \text{Export}_{\text{fin. prod.}} \quad (5)
\]

Where \(\text{Import}_{\text{fin. prod.}}\), \(\text{Production}_{\text{fin. prod.}}\) and \(\text{Export}_{\text{fin. prod.}}\) are import, domestic production and export of finished textiles products, respectively (Eurostat, 2022b). Output flows of the retail node are (i) the finished textiles put in the EU market, which corresponds to the input flow of the use node, and (ii) the export of unsold products. They are calculated as:

\[
\text{Export}_{\text{unsold}} = \alpha \text{Retail}_n \quad (6)
\]

\[
\text{Use}_n = \text{Retail}_n - \text{Export}_{\text{unsold}} \quad (7)
\]

where \(\text{Export}_{\text{unsold}}\) is the export of unsold products and \(\alpha\) is the share of products which remains unsold. \(\alpha\) was calculated assuming that 4% of \(\text{Retail}_n\) is unsold and 70% of unsold products are exported outside EU, with remaining 30% re-inputted into EU retail market (McKinsey, 2022).

2.2.3. Discarded textiles, microfibres release, and stock

Flow of discarded textiles (DT), i.e. of textiles product reaching the end of their lifespan after use, is estimated in the DPMFA as:

\[
DT = \sum_i \text{Use}_{in. i. y_w-y_r} \quad (8)
\]

\[
y_w = y_m + LE
\]

Where:

- \(y_w\) is the year when a given product becomes waste, i.e. it is discarded by user.
- \(y_m\) is the year when a given product is put on the EU market, either because imported or produced in the EU.
- \(LE\) is life expectancy of a given product.
- \(\text{Use}_{in. i. y_w}\) is the mass flow input to the use node (i.e. put on the EU market) of product \(i\) which is discarded in year \(y_w\).

Discarded textile in DPMFA reference year was then estimated as the sum of products reaching the end of their life expectancy in that year. This approach required to assign a probability distribution of life expectancy to each product, based on data from Laitala et al. (2018) and the International Fair Claims Guide for Consumer Textiles Products (Drycleaning Institute of Australia Ltd, 2015). Distributions of product life expectancies are summarized in table SM4. This approach is equivalent to methods based on convolution of input flow and lifetime distribution function, used by most authors for dynamic MFA (Muller et al. (2014)).

Synthetic and natural microfibres released (MF) by washing of textiles was calculated as:

\[
MF = \alpha_i \text{Use}_{in} \beta_i w \quad (9)
\]

Where:

- \(\alpha_i \left( \frac{mg}{kg \cdot \text{wash}} \right)\): Shedding fibre coefficient for fibre type \(i\) (Shedding fibre coefficients (\(\alpha_i\)) are reported in Table SM5 (Hann et al., 2018; Vassilenko et al., 2021).
- \(\beta_i\): content of fibre type \(i\) of input flow to Use node.
- \(w\): number of washes per year (Hann et al. (2018)) (in \(\frac{m}{y}\)).

Only washing of new textile products starting to be used in MFA reference year is considered in calculation of microfibres shedding, while washing of older products (starting to be used at least one year earlier than MFA reference year) is neglected, since data on the temporal release of microfibres over time and washing cycles are missing. Also, the fact that not all textile products in use in EU have the same usage rate is not considered. Since it is likely that newer products are the most used, being purchased for immediate needs and pushed by latest fashion trends, consumption of new products was anyway considered a good proxy of products undergoing washing in MFA reference year, in lack of more precise data.

Mass flow of textiles accumulating or removed from the in-use stock are estimated according to a top-down approach (Muller et al. (2014)) as:

\[
\text{Stock}_{in} = \text{Use}_{in} - \text{DT} - \text{MF} \quad (10)
\]

Where:

## Page 5

2.2.4. Separate collection and waste treatment

Part of discarded textile products reaching the end of their lifespan are separately collected and then either exported and or sorted within the EU or made ready for recycling or reuse (sorting). Main categories of textile separate collection include drop-off centres, curbside collection, door to door collections and newest in store collection and bring banks. Recycling of textile waste includes all the activities and processing steps aimed at converting waste into suitable input material. This includes open loop recycling applications such as fibres for insulation, filling or non-woven for automotive and other industries (i.e., non-fibre to fibre applications) as well as fibre-to-fibre recycling. Textiles which are not separately collected are landfilled or incinerated for energy recovery.

In the DPMFA model, probability distribution of parameters determining flows to separate collection and waste treatments were derived from literature (Dahlbom et al., 2023; McKinsey, 2022; Amicarelli and Bux, 2022; EEA, 2021; Euratex, 2020; Jørgensen and Werner, 2022; MaiaConsulting, 2023; Watson et al., 2020; Van Duijn et al., 2022), as summarized in Table SM6. While most of the latter flows are calculated by means of transfer coefficients, flows to recycling are set assuming a total recycling capacity ranging from 0.70 to 0.85 Mt, with one third of it devoted to recycling of combined post-industrial and pre-consumer waste and the remaining to recycling of post-consumer waste. The recycling capacity is based on data obtained from a mapping of recycling facilities in the EU and stakeholder consultations (unpublished data). Flows which are not separately collected textiles and not sorted for reuse nor recycling are sent to energy recovery and landfill with their shares based on Eurostat data on total municipal waste (Eurostat, 2023). This transfer coefficient is calculated as the ratio between mass of municipal waste sent to energy recovery, to the total mass of municipal waste sent to both energy recovery and landfill. Import of separately collected waste was considered as an additional input flow to sorting. Data on such flow were retrieved from Comtext dataset (Eurostat, 2022c), assuming that all textile waste imported from extra-EU countries comes from separate collection. The collection scheme includes used and waste textiles coming from the three considered textile categories, being apparel, household and technical textiles.

2.2.5. Composition of mass flows

Domestically produced, imported and exported finished products were classified in categories and subcategories, according to their function and context of use, as detailed in Section 2.2.5.1. Fibre composition of products and of the overall mass flows were estimated by means of representative compositions, as detailed in Section 2.2.5.2. The two described methodologies allow to break down flows of finished textiles product put on the market and starting to be used and, consequently, of textiles product which are discarded in the reference year.

2.2.5.1. Categories and subcategories. As often assumed in literature (EEA (2019); Euratex (2020); Kohler et al. (2021)), textiles products were categorized as clothing and footwear, household textiles, and technical textiles (see Tables SM7 and SM8 for: i) clothing and footwear and household textiles, and ii) technical textiles, respectively). The assignment of each product to categories was based on the description of NACE category and product code in Prodcom database (see Section 2.2.1). Each product was then assigned to a subcategory, as summarized in Table SM9. Clothing and footwear products subcategories defined in (Quantis, 2021) were assumed, which already classifies most of relevant Prodcom product codes, assigning 6-digits Prodcom codes to each sub-category. Since 6-digit Prodcom codes can include a group of several products identified by 8-digit code, same 6-digit code is sometimes assigned to multiple subcategories in (Quantis, 2021). In such cases, in this work 6-digit codes were assigned to subcategories representing most of single products within the group. Clothing and footwear products which were not classified in (Quantis, 2021), technical textiles and household textiles were assigned to subcategories based on description of Prodcom NACE codes and 8-digit codes. Subcategories “carpets”, “cleaning articles” and “non-woven articles” were assumed as including both household and technical articles. In such cases, mass was allocated to household and technical categories based on shares derived from literature data (AISE, 2023; Edana, 2023; The Huggard Consulting Group, 2016; Grand View Research, 2018).

2.2.5.2. Fibre composition. Composition by type of textile fibre was estimated by assigning a representative composition to each subcategory. Subcategory compositions from (Quantis, 2021) for clothing and footwear category were assumed. Compositions of household subcategories were estimated based on composition data on products from two selected representative manufacturing companies (Gabel, 2022; IKEA, 2022). Technical textile products composition reported in (Khalifa, 2013) was assumed for all products within the category. Compositions assumed for all subcategories are reported in Tables SM7 and SM8. Shares of non-textile materials are included in composition of a few subcategories, and they were removed from DPMFA flows (e.g., rubber in footwear soles, leather, fur and metal parts in clothing, and glass fibres in technical textiles).

2.2.6. Baseline scenario for the year 2035

Parameters of the DPMFA were projected in 2035 according to a baseline scenario, which assumes business-as-usual economic and technological trends, considering only policies already in place before 2023. Assumptions of the baseline scenario involve future production, import and export of manufactured products, separate collection, reuse rate, recycling capacity, import and export of discarded textiles and energy recovery and landfill rate as summarized below, while the formula and/or value considered for their quantification is reported in Table SM10.

- Production, import and export: the Compound Annual Growth Rate (CAGR) equal to 3%. This value is aligned to the Strategy for Sustainable and Circular Textiles (European Commission, 2022). In addition, during the JRC workshop on textile waste, stakeholders confirmed that a 3% compound annual growth rate is a realistic outlook for the EU;
- Separate collection (SC): Total separately collected textile in 2035 is assumed to be between 3.2 and 3.6 Mt yr-1 based on Kohler et al. (2021). This assessment is based on an estimated growth of separately collection in the EU-27 of 65 000 to 90 000 tonnes yr-1. The upper bound is preferred since separate collection is low in many EU countries and is likely to increase significantly before 2035.
- Recycling capacity (RC): The projection is based on two following assumptions: i) future total recycling capacity in 2035 of 1.3 Mt yr-1 (as discussed during the JRC workshop); and ii) as for current-state scenario, 1/3 of total recycled textile mass is assumed to come from post-industrial waste.
- Reuse (R): lower reuse rate of additionally collected textiles, due to lower quality is considered
- Import of discarded textile (IDT): Linear extrapolation based on historical data/Comtext database (Eurostat, 2022c) is assumed.
- Export of separately collected textile (ESC): A decrease in the exports to third countries of unsorted textile waste is expected because: (i at present, approximately 50% of the textiles are exported to non-OECD countries. With a possible revised Waste Shipment Directive in place (European Commission 2021) environmental sound waste management practices and the demonstration thereof may be instead for such textile waste; ii) in addition, and potentially also in response to

## Page 6

the point above, receiving countries may set stricter quality requirements on the amounts and types of textiles that are they import.  
- Energy recovery (ER) and landfill (L) rate: A linear extrapolation based on historical data/ Eurostat 2023 is considered.  

### 2.3. Uncertainty analysis  

Uncertainty of life expectancy of manufactured products, separate collection and waste treatment parameters described in Tables SM6 and SM1, both for the 2019 and 2035, respectively, was propagated on estimates of mass flows of total discarded textiles, addition to in-use stock, separate collection, textile waste and microfiber release with a Monte Carlo approach. Mean values and confidence intervals comprised by the 5th and the 95th percentiles were calculated over 10,000 simulations of the DPMFA. As reported in Tables SM6 and SM1, parameters values were extracted in each simulation from uniform distributions, defined over ranges observed in literature data. Due to limited data availability, with no more than 5 data points available for each parameter, uniform distributions were assumed, as the simplest alternative.  

### 3. Results  

This section presents an overview of the generated results, including i) the DPMFA results on the EU textile flows in 2019 and the composition of mass flows of textile products newly put on the market and discarded textile products and in the EU in 2019 at category and subcategory level (Section 3.2); ii) the DPMFA results on the EU textile flows in 2035 (baseline scenario Section 3.3); comparison with other existing MFA studies (Section 3.4) and the limitation of the study and potential future research (Section 3.5).  

#### 3.1. Textile flows in the EU  

The Sankey diagram with results of the DPMFA on EU textile flows in 2019 are illustrated in Fig. 2 (See Table SM11). The diagram reports point estimates of each flow, which correspond to the DPMFA output when model parameters are set to their average value. All flows are expressed in Mt yr<sup>-1</sup>.  

The EU textile supply chain mass flows are mainly driven by imports (Fig. 2). Import of fibres, yarns, fabrics and finished products, corresponding to 13.5 Mt yr<sup>-1</sup>, represent the main input of textile mass in the EU. Particularly, finished textiles products are the major share of imports, representing 67% out of the total Mt yr<sup>-1</sup> put on the EU market, with remaining 33% coming from domestic production. At the retail stage, only a very minor flow of 0.33 Mt yr<sup>-1</sup> of finished textiles product going to retail remains unsold and exported out of the EU. As mentioned in Section 2.2.1, data on flows of fibres, yarns and finished products retrieved from Prodcom and manufacturing losses did not perfectly verify mass balances in corresponding nodes. In details, mass balance gap in case of yarns production was 40% of the input flows, while for fabric and finished textiles production it was 9% an 13%, respectively. Particularly, mass balance gap in yarns production is not completely negligible and it would require further research. However, such gap represents only 2.4% of total mass of imported textile material and domestic production of fibres, and rescaling step described in Section 2.2.1. was considered an acceptable approximation. Such errors in mass balances can be either due to uncertainty of measurement of import, export, and domestic production quantities, or in the definition of the modelling scope, particularly in the identifications of products which should be mapped in the manufacturing stages.  

Post-industrial waste was estimated to be 1.34 Mt yr<sup>-1</sup>, representing a minor share of total textile waste (10%). It is important to notice that MFA results suggest that losses from finished textiles production are a relevant contribution to the total flow of textile waste going to recycling. Pre-consumer losses were estimated at 0.28 Mt yr<sup>-1</sup>.  

The DPMFA estimates 10.9 Mt yr<sup>-1</sup> of textile articles discarded after use, along with a total mass of shed microfibres equal to 0.21 Mt yr<sup>-1</sup>. The sum of these flows was exceeded by consumption by 0.6 Mt, which represents the estimated mass of textiles flowing in EU stock in 2019. Results suggest then that the total amount of in-use textiles in the EU increased in 2019. Only 2.43 Mt yr<sup>-1</sup> of discarded textile products are separately collected, representing 22.4% of total discarded textile flow. Most of the latter is lost in mixed waste and thus incinerated or landfilled. 1.8 Mt yr<sup>-1</sup> of separately collected textiles are then sorted in the EU ("Sorting" node in Fig. 2), with a significant share (38%) that is exported unsorted after sorting ("Export (discarded textiles) node in Fig. 2). Most of textiles sorted in the EU are sent to reuse (50%), either domestic or not, with a minor share being sent to recycling (25%). Importantly, almost all sorted textiles are sent to open loop recycling, namely they are not re-converted into raw fibres for production of new textile products, these textiles are mechanically recycled for further use as cleaning rags or non-woven materials for the non-woven textile sector and other industrial applications (e.g., insulation material for construction or automotive sector).  

The estimated composition of flows of textile products newly put on the market and discarded textile products and in the EU in 2019 at category and subcategory level is summarized in Fig. 3. Results show that composition is basically identical in case of flows of new and discarded textiles. Since lifespans of products are mostly below 10 years, with an average of 5 years, results suggest that composition of imported and produced products did not change significantly in the past decade. Clothing and footwear textiles accounted for 48-49% of the total amount of textile products, whereas household and technical textiles for 35-36% and 14-15%, respectively. Jackets and coats as well as non-woven articles products represent the most consumed textile products, accounting for 12% and 15% of all textile and footwear categories.  

<center>Fig. 2. Textiles MFA for EU 27 in 2019 [Mt/yr] Composition of mass flows. </center>

## Page 7

covered in the 2019 assessment, respectively.

Fiber composition is substantially equal in case of new and discarded textile products as reported in Table SM12, so the composition of discarded textiles flow only is reported in Figs. SM1 and SM2. It is estimated that cotton is the most prevalent fibre type covering 33% of presence both in the new textile products and textile waste, followed by polyester (30%), polyamide (7%) and wool (4%). Polypropylene, viscose, and acrylic have minor shares (3%).

3.2. Baseline Scenario

Results of MFA baseline scenario of EU textile flows in 2035 are illustrated in Fig. 4 (See Table SM11), where all flows are expressed in Mt yr-1. As can be seen, the baseline scenario is mainly driven by a significant increase in import and production, due to the expected increase in apparent textile consumption (positive CAGR). Textiles placed on the EU market in the baseline scenario are approximately 30% more than the current state scenario of (about 17 Mt yr-1). As in the 2019 scenario, only about 35% of all textiles placed on the EU market originate from domestic production and the import of fibres, yarns, fabrics and, particularly, finished products jointly corresponds to 20 Mt yr-1. Increase in mass of manufactured products determines a proportional increase in both post-industrial waste and total discarded textiles after consumption. Post-industrial waste increased by 25% (2.22 Mt), still representing a smaller fraction (13%) of the total waste, similarly to the 2019 scenario. 0.3 Mt yr-1 of microfibres are emitted during washing of textiles. The overall share of separately collected discarded textiles is substantially the same in 2035, estimated as 23%. This is due to an expected annual increase in flow of discarded textiles which basically equals growth of separate collection, as consequence of the increase in consumption. As a result of baseline scenario assumptions, more textiles are sorted in the EU, due to a reduction of textiles exported after being separately collected. Also, Fig. 4 reports the quantification of the assumed increase in recycling capacity, both for post-industrial and sorted textiles. Importantly, the other main difference of baseline scenario with respect to 2019 lays in the share of textile waste sent to energy recovery, which drastically increase (from 39% to 59%), with a consequent decrease of landfilled waste. Flow of discarded textile not separately collected and sent to energy recovery is approximately 9.09 Mt yr-1 in the baseline scenario and 4.33 Mt yr-1 in 2019. Such increase was projected due to the observed increase in the share of incinerated textile waste observed in historical data. Finally, a 50% increase in import of textile waste is expected, because of the trend observed in historical data. Despite the significant growth, this flow remains not relevant (0.51 Mt) with respect to the overall amount of domestic textile waste.

Fig. 3. Comparison of the composition of flows of newly consumed and discarded textiles in the EU in 2019.

## Page 8

3.3. Uncertainty results

The DPMFA provides estimates of uncertainties in calculated mass flows. As reported in Fig. SM3, for both DPMFA scenarios (current and baseline) distributions of estimated flows of textiles to use and discarded textile products flows are the widest. Flows of discarded textiles and going to stock vary in a 3 Mt wide range, as result of uncertainties in life expectancies of products. The combined effect of propagation of discarded textiles uncertainty and waste treatment parameters uncertainty result in roughly 0.5 to 1.5 Mt wide ranges in estimates of textiles flowing to separate collection, energy recovery and landfill. While results described above highlight wide uncertainties in an absolute perspective, relative uncertainty results shed light on where uncertainty is higher compared to the mean value and is thus more critical in current effort to quantify textile waste flows. As reported in Fig. SM4, relative uncertainty is generally higher for all flows downstream the sorting node, because of the joint effect of uncertainty of all parameters considered. As an exception to this, stock flow has the highest relative uncertainty due to its calculation methodology. Uncertainty in stock estimation is basically equal to discarded textiles estimate, since the former is calculated as the difference between input to use node and discarded textiles. Uncertainty of a large mass flow is then applied to a much lower one, resulting in wide relative uncertainty.

3.4. Comparison with other studies

DPMFA results were compared with previous MFA studies available in scientific literature and technical reports. The comparison is summarized in Figs. 5 and 6 and Table SM13. DPMFA estimate of consumption of new textile products, i.e., the sum of import and domestic production of manufactured products (Usein, see paragraph 2.2.2) equals 26.3 kg person\(^{-1}\) year\(^{-1}\) and is consistent with several previous results in literature (EEA (2019), (2022); Euratex (2020); EU Parliament (2022)), which estimate consumption ranging from 23.9 to 29.3 kg person\(^{-1}\) year\(^{-1}\). These references share the same scope as the DPMFA, comprising both clothing, footwear, household, and technical textiles and referring to the whole EU. In a few cases (EEA 2019, (2022)), results are based on Prodcom dataset (see section 2.2.1). Consumption estimated by Kohler et al. (2021) for the EU equals 12.1 kg person\(^{-1}\) year\(^{-1}\).

Fig. 5. Comparison of the DPMFA results with previous MFA studies: on per capita flows consumption and discard of textiles (a) and shares of separate collection and waste treatment (recycling and reuse shares are calculated with respect to total separately collected textiles) (b).

## Page 9

being half of the DPMFA estimate. This is explained by a significantly different scope, which exclude bulky textile items like carpets upholstery and pillows and all technical textiles. Technical textiles, carpets and household textiles used for non-aesthetic purposes (sacks and bags, cleaning articles) make up for 43%, with the remaining 57% corresponding to 15 kg person<sup>-1</sup> year<sup>-1</sup>, which is more consistent with Kohler et al. (2021) results. The Ellen MacArthur Foundation (2017) estimated a global production of clothing of 48 Mt year<sup>-1</sup>, corresponding to 6.3 kg person<sup>-1</sup> year<sup>-1</sup>, which is significantly lower than the DPMFA estimate. The EU is among the top clothing consuming regions in the world, with an expenditure of about 223 billion euros per year (Statista, 2023), out of 2000 billion dollars spent worldwide (Fashion United, 2023). Based on that, Europeans consume approximately 11% of global clothing, corresponding to 5.3 Mt year<sup>-1</sup> out of the total 48 Mt year<sup>-1</sup> accounted by the Ellen MacArthur Foundation (2017). This leads to an estimated consumption of 11.8 kg person<sup>-1</sup> year<sup>-1</sup>, consistently with the DPMFA estimate for clothing consumption. Consumption estimated by a recent MFA study on UK clothing is reported too (Millward-Hopkins et al. (2023)), showing per capita consumption of clothing higher than current study estimate for the EU.

Recent MFA studies with both EU-wide (Euratex (2020); Mckinsey (2022)) and country specific scopes (Millward-Hopkins et al. (2023); Maldini et al. (2021); Iyer et al. (2022); Dahlbo et al. (2021); Amicarelli et al. (2022), Ellen McArthur Foundation (2017)) provide significantly lower estimates of flow of discarded textiles, mainly due to the more limited scope of their analysis (Table SM13). Importantly, as can be seen in Fig. 5 most of past estimates fall within the range delimited by values of total discarded clothing and footwear and the sum of clothing, footwear, and household, highlighting that the cause of the discrepancy is due to the exclusion of technical and part of household textiles.

Fig. 5b shows that shares of separate collection, reuse, recycling, energy recovery and landfill estimated by the DPMFA always fall within the ranges of values given by past studies. Importantly, the DPMFA is in good agreement with past results on recycling shares of separately collected textiles in the EU. However, when considering studies with a global or country specific global scope, ranges observed in literature are significantly wide, mainly due to the differences in countries waste management treatment systems. For example, it is known that Austria and the Netherlands treat higher shares of residual waste by thermal treatment (Eurostat, 2022d). The DPMFA estimate on separate collection is relevantly lower than most of results from past studies. Again, this is to be attributed to the more limited scope of results available in literature, which refer separate collection shares to apparel and part of household textiles, resulting in higher values. Consistently, these results are closer, if not falling within, the range assumed in the DPMFA model for separate collection of clothing, footwear, and small household items.

Results from data collection campaigns in several EU countries are available in two recent technical reports (Circle Economy, 2022; Refashion, 2023), reporting fibre composition of recyclable fraction of textile waste at the output of sorting centres. These composition results are compared in Fig. 6 with the DPMFA estimate for the overall flow of discarded textiles. Data confirmed that the DPMFA correctly identify most relevant fractions, with cotton and polyester being the first and the second by presence, respectively. However, the DPMFA estimates lower amounts of viscose and acrylic, while estimating a higher share of polyamide in comparison to the other studies. Finally, same share of wool is estimated (4%). Such discrepancies could be due by the fact that available data are collected after sorting and considering only fraction of non-reusable sorted waste. It is, for instance, documented that technical textiles and carpets contain a greater share of synthetic fibres compared to apparel. Composition of textile waste flow can change throughout the separate collection and sorting step, because of different durability of materials. Besides, errors could occur during data collection, due to intrinsic limitations of the Near-Infrared technology used to identify materials (Circle Economy (2022)).

Importantly, fibre composition estimated by the DPMFA significantly differs from the shares of material in the global production of fibres (Textile Exchange, 2020). Particularly, polyester make up for 60% of the total production of fibres, with the DPMFA estimating only 32% of polyester, similarly to already cited data collection studies. This can be explained by the global fibre market, where consumption of more than two thirds of polyester fibres happens in China, India, and South-East Asia, with Western Europe accounting for a minor share of the market (Azlin et al. (2020)).

3.5. Limitations and future research

This study has several limitations which future research should address to improve the accounting of textile flows and their composition. First, the DPMFA development faced significant data scarcity in the field of textile manufacturing and waste generation and treatment. Importantly, future efforts in data collection could address the following topics to significantly improve model robustness:

(i). Data on life-expectancy of products: knowledge on average time spent by textile items in consumer households is fundamental to link consumption to waste generation. Importantly, collection of primary data is preferable, since textiles life expectancy is not only determined by intrinsic material durability but is also significantly shortened by fashion trends and marketing campaigns.

(ii). Measurement of post-consumer waste flow: data on total post-consumer waste flows with complete scope description are now scarce, while targeted campaigns could help validating models as the DPMFA.

(iii). Consistency of unit of measurement: data on textiles are reported as mass or pieces (or pairs), asking then for a unit conversion step which requires assumptions and, thus, introduce uncertainty. Consistent use of mass units could reduce uncertainty of results.

(iv). Manufacturing losses: due to scarcity of data, the DPMFA estimate flows of losses during yarns, fabric and finished textiles manufacturing relying on data referred to a global scope, which is influenced by the state of art of technology of less developed countries, possibly over-estimating post-industrial waste.

The DPMFA model assumptions, structure and scope should be improved for a more comprehensive description of aspects of the textile value-chain which are now missing:

(i). Share of blended fibres in composition of products: knowledge on the presence of blended fibres is fundamental to understand reusability and recyclability of textile flows going to sorting and recycling centres.

(ii). Modelling of dismantling process: recycling of textiles often requires disassembling of products into smaller parts, which could imply change in composition and losses of material.

(iii). Modelling of changes in composition: separate collection and sorting could determine changes in the overall composition of flows to reuse and recycling, due to different material durability, recycling technology barriers and second-hand market demand.

(iv). Modelling of flows to specific recycling processes: currently, the DPMFA does not tell between flows of textile waste to mechanical and chemical recycling, mainly because of very scarce data on the latter, which is an emerging technology.

Finally, this work clearly highlights the importance of a detailed description of the study scope in textile MFA studies, involving both description of value-chain stages included and, importantly, the type of textile raw, semi-manufactured and manufactured product types included in system boundaries. This will allow good comparability of results and correct interpretation of results both for future research, policy making and education of the public.

## Page 10

4. Conclusion and recommendation

This study aimed at establishing a Dynamic Probabilistic Mass Flow Analysis model (DPMFA) for the whole value chain of textiles in EU27, from fibres production to end-of-life textile management. The DPMFA was conducted for the: i) whole value chain of textile in the EU27 in the year 2019 (current-state DPMFA, Fig. 2 and Section 3.1), and a ii) baseline scenario has been defined, projecting several key parameters in the year 2035 (Fig. 4 and Section 3.3). An uncertainty analysis of the different DPMFA scenarios results has been also conducted (Section 3.4). Flows composition in terms of product type (for clothing, household, and technical textiles) and fibre type (e.g. acrylic, polyester, cotton, wool etc.) have been also added in the model (Section 3.2).

The main problems observed for textile waste management relate to the lack of separate collection and the export of non-sorted fractions to non-OECD countries, where they can create negative environmental and social impacts due to the low quality and re-usability of this exported material. Both management pathways are not aligned to the waste management hierarchy as they involve the incineration and, worse, the landfilling, and dumping of textile waste.

Then, the performed study highlighted the importance to apply substantial improvements and actions to achieve a more circular textile waste management considering that:

- Many used/waste textiles are not separately collected. The relatively low rate of separate collection is a bottleneck for a more sustainable waste management system, as the share that goes to incineration/landfilling following separate collection and sorting is low. This highlights the importance of separate collection and minimum sorting requirements.
- Many textiles leave the EU unsorted and may contribute to adverse impacts in third countries. The importance of limiting unsorted textile exports to third countries that lack sound waste management systems is extremely fundamental.
- Re-use of separately collected textiles in the EU is very low. Next actions should focus on i) the development and improving of the reuse infrastructures to get the lifetime textiles prolonged and more textiles reused and ii) the development and funding of alternative management options/technologies, such as textile recycling, especially when (waste) exports may be more limited in a future.

Research data statement: The underpinning data used in the study are available in the supplementary material.

CREDIT authorship contribution statement

Loredana Napolano: Writing – review & editing, Writing – original draft, Visualization, Methodology, Investigation, Formal analysis. Jacopo Foschi: Writing – review & editing, Writing – original draft, Visualization, Methodology, Investigation, Formal analysis. Carla Caldeira: Methodology, Investigation. Dries Huygens: Writing – review & editing, Validation, Methodology, Conceptualization. Serenella Sala: Writing – review & editing, Validation, Methodology, Conceptualization.

Declaration of competing interest

None.

Data availability

Data will be made available on request.

Acknowledgment

This study is part of a project on the development of a textiles accounting system financially supported by the Directorate- General for Environment (DG-ENV), in the context of the Administrative Arrangement contract n° JRC 36207-2021, between DG-ENV and the Joint Research Centre of the European Commission (EC-JRC). The authors are a grateful to all experts who have contributed and provided information, data and comments that helped the development of this study.

Supplementary materials

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2024.107888.

References

Abreu, M.C.S.de, Nogueira Holanda Ferreira, F., Proenca, J.F., Ceglia, D. 2021. Collaboration in achieving sustainable solutions in the textile industry. J. Bus. Ind. Market. 36 (9), 1614-1626. AISE, (2023). AISE - Market and economic data. Available at: https://www.aise.eu/our-industry/market-and-economic-data-2292.aspx. Amicarelli, V., Bux, C., 2022. Quantifying textile streams and recycling prospects in Europe by material flow analysis. Environ. Impact. Assess. Rev. 97, 106878 https://doi.org/10.1016/j.eiar.2022.106878. Athanasopoulos, P., Zabaniotou, A., 2022. Post-consumer textile thermochemical recycling to fuels and biocarbon: a critical review. Sci. Tot. Environ. 834, 155387. Aus, R., Moora, H., Vihma, M., Unt, R., Kiisa, M., Kapur, S., 2021. Designing for circular fashion: integrating upcycling into conventional garment manufacturing processes. Fash. Textil. 8 (1), 1. https://doi.org/10.1186/s40691-021-00262-9, 18. Azlin, M.N.M., Sapuan, S.M., Zainudin, E.S., Zuhri, M.Y.M., 2020. Natural fibre reinforced polyester composites: a review. In: 7th Postgraduate Seminar on Natural Fibre Reinforced Polymer Composites. Carpets Closeouts, (2019). Ways to Determine the Quality of a Carpet. Available at: https://www.azcarpetcloseouts.com/ways-to-determine-the-quality-of-a-carpet/. Circle Economy, 2022. EigenDreads, & Fashion for Good. Sorting for circularity Europe. Available at: https://reports.fashionforgood.com/report/sorting-for-circularity-europe/. Dahlbo, H., Rautiainen, A., Savolainen, H., Oksanen, P., Nurmi, P., Virta, M., Pokela, O., 2021. Textile flows in Finland 2019. Reports from Turku University of Applied Sciences 276. Turku University of Applied Sciences, Turku. Dahlbom, M., Aguilar Johansson, I., Billstein, T., 2023. Report number C736. Swedish Environmental Research Institute (IVL). Drycleaning Institute of Australia Ltd, 2015. International Fair Claims Guide For Consumer Textiles Products. Edana, (2023). Nonwoven Markets, Facts and Figures. Available at: https://www.edana.org/nw-related-industry/nownovens-markets. EEA, (2022). Textiles and the Environment the role of design in Europe’s circular economy. http://europa.eu. EEA, (2019). Textiles in Europe’s circular economy. Available at: https://www.eea.europa.eu/publications/textiles-in-europes-circular-economy Accessed March 2024. EEA, (2021). Progress towards preventing waste in Europe — the case of textile waste prevention. https://doi.org/10.2800/494502. Ellen MacArthur Foundation, (2017). A new textiles economy: redesigning fashion’s future. http://www.ellenmacarthurfoundation.org/publications). Euratex. (2020). ReHubs: a joint initiative for industrial upcycling of textile waste streams & circular materials. Available at Recycling-Hubs-FIN-LQ.pdf (euratex.eu) Accessed March 2024. European Commission. (2018). DIRECTIVE (EU) 2018/851 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL of 30 May 2018 amending Directive 2008/98/EC on waste. European Commission. (2020). A new Circular Economy Action Plan. https://www.un.org/sustainabledevelopment/sustainable-consumption-production/. European Commission. (2021). Exploration of potential policy responses to review the Waste Shipment Regulation. https://doi.org/10.2779/224991. European Commission. (2022). Sustainable and Circular Textiles by 2030. https://doi.org/10.2779/07199. European Commission (2023) Proposal for a DIRECTIVE OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL amending Directive 2008.98.EC on waste. COM(2023) 420 final. European Parliament, (2022). The impact of textile production and waste on the environment (infographic). https://www.europarl.europa.eu/news/en/headlines/society/20201208STO93327/the-impact-of-textile-production-and-waste-on-the-environment-infographic. Eurostat. (2022a). Database - Eurostat. https://ec.europa.eu/eurostat/data/database. Eurostat. (2022b). Overview - Prodcom - statistics by product - Eurostat. https://ec.europa.eu/eurostat/web/prodcom. Eurostat. (2022c). Trade in waste by type of material and partner. https://ec.europa.eu/eurostat/databrowser/view/env.wastrdmp/default/table?lang=en. Eurostat. (2022d). Municipal waste by waste management operations. https://ec.europa.eu/eurostat/databrowser/view/ENV_WASMUN/default/table?lang=en.

## Page 11

Fashion United (2023). Global Fashion Industry Statistics. https://fashionunited.com/global-fashion-industry-statistics. Gabel. (2022). Home - GABEL GROUP. (2022. https://www.gabelgroup.com/. Grand View Research, 2018. Europe Carpet Market Size Analysis Report By Product. Available at: https://www.grandviewresearch.com/industry-analysis/europe-carpet-market-analysis. Hann, S., Sherrington, C., Jamieson, O., Hickman, M., Kershaw, P., & Bapasola, A. (2018). Investigating options for reducing releases in the aquatic environment of microplastics emitted by (but not intentionally added in) products Final Report. www.icf.com. Huggard Consulting Group, 2016. The Household Care and Professional Cleaning and Hygiene Products Industry - A Socio-economic Analysis. IKEA. (2022). Textiles - Home Textiles - IKEA. https://www.ikea.com/gb/en/cat/textiles-tl001/. Iyer, S.V., et al. (2022) "Pertinence of textile-based energy harvesting system for biomedical applications." < 2022 . Jorgensen, P.E., Werner, A., 2022. Research and identification of textile plants globally - focusing on fibre-to-fibre recycling for the fashion & textile industry. Published by Lifestyle & Design Cluster. August 2022, Second version. Available at: https://ldcluster.com/wp-content/uploads/si. Juanga-Labayen, J.P., Labayen, I.V., Yuan, Qiuyan, 2022. A review on textile recycling practices and challenges. Textiles 2 (1), 174-188. Kazancoglu, Ipek, et al., 2020. A conceptual framework for barriers of circular supply chains for sustainability in the textile industry. Sustain. Develop. 28 (5), 1477-1492. Khalifa, T.F. (2013). Technical Textile; Design & Methodology. Köhler, A., Watson, D., Trzepacz, S., Löw, C., Liu, R., Danneck, J., Konstantas, A., Donatello, S., Faraca, G., & Europaische Kommission Gemeinsame Forschungsstelle. (2021). Circular economy perspectives in the EU textile sector final report. Lalita, K., Klepp, I.G., Henry, B., 2018. Does use matter? Comparison of environmental impacts of clothing based on fiber type. Sustainable. (Switzerland) 10 (7). https://doi.org/10.3390/su10072524. McKinsey. (2022). Scaling textile recycling in Europe-turning waste into value. Millward-Hopkins, J., Purnell, P., Baurley, S., 2023a. A material flow analysis of the UK clothing economy. J. Clean. Prod. 407, 137158 https://doi.org/10.1016/j.jclepro.2023.137158. Norup, N., Pihl, K., Damgaard, A., Scheutz, C., 2019. Evaluation of a European textile sorting centre: material flow analysis and life cycle inventory. Resour. Conserv. Recycl. 143, 310-319. https://doi.org/10.1016/j.resconrec.2019.01.010. Rosa, L., Angela, D., Grammatikos, S.A., 2019. Comparative life cycle assessment of cotton and other natural fibres for textile applications. Fibres 7, 101, 12. ... & Leal Filho, W., Ellams, D., Han, S., Tyler, D., Boiten, V.J., Paço, A., Balogun, A.L., 2019. A review of the socio-economic advantages of textile recycling. J. Clean. Prod. 218, 10-20. MaiaConsulting, 2023. EU-27 Textile Recycling Industry Market Research Report. Maldini, I., Samira, I., Lalita, K., Vitters&oslash;, G., Jestratijevic, I., Mirena, A., Vladimirova, K, 2021. Dress and the city: a comparative study of clothing and textiles environmental policy in five European cities. In: Proceedings of the 20th European Roundtable in Sustainable Consumption and Production. Millward-Hopkins, J., Purnell, P., Baurley, S., 2023b. A material flow analysis of the UK clothing economy. J. Clean. Prod. 407, 137158. Muller, E., Hilty, L.M., Widmer, R., Schluep, M., Faulstich, M., 2014. Modeling metal stocks and flows: a review of dynamic material flow analysis methods. Environ. Sci. Technol. 48 (4), 2102-2113. Muthu, S.S., 2020. Assessing the environmental impact of textiles and the clothing supply chain. Woodhead publishing. Palacios-Mateo, C., van der Meer, Y., Seide, G., 2021. Analysis of the polyester clothing value chain to identify key intervention points for sustainability. Environ. Sci. Eur. 33, 1 2. Quantis, (2021). Draft Product Environmental Footprint Category Rules (PEFCR) Apparel and Footwear. https://eeb.org/library/draft-product-environmental-footprint-category-rules-pefcr-apparel-and-footwear/. Refashion. (2023). Characterisation study of the incoming and outgoing streams from sorting facilities Summary Report April 2023. Sadowski, M., Perkins, L., McGarvey, E., 2021. Roadmap to net zero: delivering science-based targets in the apparel sector. World Resour. Instit. https://doi.org/10.46830/wriwp.20.00004. Sala, S. and Saney Mengual, E., (2022) Consumption Footprint: assessing the environmental impacts of EU consumption, European Commission. Science for policy briefs. Available at JRC Publications Repository - Consumption Footprint: assessing the environmental impacts of EU consumption (europa.eu) Accessed March 2024. Sandin, G., Peters, G.M., 2018. Environmental impact of textile reuse and recycling-a review. J. Clean. Prod. 184, 353-365. Sleep Foundation, (2023). How Heavy Should a Weighted Blanket Be? Available at: http://www.sleepfoundation.org/bedding-information/weighted-blanket-weight -chart. Statista Search Department, 2023. Household consumption expenditure on clothing in the European Union (27 countries) from 2008 to 2020 (in million euros). Statista. https://www.statista.com/statistics/417674/eu-european-union-textile-clothing-h ousehold-consumption/. Textile Exchange, 2020. Preferred Fiber & Materials Market Report, 2020. UN, (2015). t The 17 Sustainable development goals. Available at: https://sdgs.un.org/goals. Van Duijn, H., Papú Carrone, N., Bakowska, O., Huang, Q., Akerboom, M., Rademan, K., Vellanki, D., (2022). Sorting for circularity europe - an evaluation and commercial assessment of textile waste across europe. https://vb.nweurope.eu/media/19017/sorting-for-circularity-europe.fashion-for-good.pdf. Vassilenko, E., Watkins, M., Chastain, S., Mertens, J., Posacka, A.M., Patankar, S., Ross, P.S., 2021. Domestic laundry and microfiber pollution: exploring fiber shedding from consumer apparel textiles. PLoS One 16 (7). https://doi.org/10.1371/journal.pone.0250346. Watson, D., Svendsen, S.T.N.L., Skottfelt, S., W, Kiorboe, N., Elander, M., Nordin, HL., 2020. Towards 2025 - Separate Collection and Treatment of Textiles in six EU Countries. Miljøstyrelsen. ... & Wiedemann, S.G., Biggs, L., Nebel, B., Bauch, K., Lalita, K., Klepp, I.G., Watson, K., 2020. Environmental impacts associated with the production, use, and end-of-life of a woollen garment. Int. J. Life Cycle Assess. 25, 1486-1499.

