## Page 1

Scenarios for the implementation of EU waste legislation at national level and their consequences for emissions from municipal waste incineration

Dominik Saner\textsuperscript{a, *}, Yann B. Blumer\textsuperscript{b}, Daniel J. Lang\textsuperscript{b, c}, Annette Koehler\textsuperscript{a, d}

\textsuperscript{a} Group for Ecological Systems Design, Institute of Environmental Engineering, ETH Zurich, Schafmattstrasse 6, 8093 Zurich, Switzerland
\textsuperscript{b} Natural and Social Science Interface, Institute for Environmental Decisions, ETH Zurich, Universitätsstrasse 22, 8092 Zurich, Switzerland
\textsuperscript{c} Institute of Ethics and Transdisciplinary Sustainability Research, Leuphana University of Lüneburg, Scharnhorststraße 1, 21335 Lüneburg, Germany
\textsuperscript{d} PE INTERNATIONAL AG, Jägerstrasse 2, 8406 Winterthur, Switzerland

ARTICLE INFO

Article history:
Received 25 February 2011
Received in revised form 21 July 2011
Accepted 2 September 2011

Keywords:
Municipal solid waste incineration
Formative scenario analysis
Probabilistic emission model
Waste directives
Europe

ABSTRACT

Incineration plays a significant role in modern municipal solid waste (MSW) management of European countries. There are 405 treatment facilities in the European Union (EU) and another 43 plants are planned to be built in the coming years. The number of municipal solid waste incineration (MSWI) plants is not only increasing due to rising waste amounts but also as a consequence of EU waste-concerned directives issued over the last two decades. This study analyses the potential influence of diverse national implementations of EU waste policies on the future emission loads to air from MSWI in different European countries. This is exemplified by constructing waste policy implementation scenarios using an adapted formative scenario analysis approach, coupled with a probabilistic MSWI emission model employing microsimulation, which enables us to model changing incinerated waste amounts and waste compositions for each country over time. This allows us to describe possible future emission levels of MSWI in the year 2020 in 33 European countries, and in detail for Switzerland, Poland and the United Kingdom. Uncertain future emission levels are calculated and compared with the emission levels determined by the scenarios' implications.

We find that, depending on the scenario selected, in countries with currently small MSWI sectors like Poland median pollutant emission loads can change by a factor of between 1.4 and 336 for greenhouse gases (GHG) and 1.8 and 561 for ammonia (NH\textsubscript{3}) compared to the reference state. For countries like the United Kingdom, with a current 9.7% share of MSWI in their waste management, this factor would be in the range of 1.3 and 7.3 for GHG and 1.3 and 9.7 for NH\textsubscript{3}. Our results suggest that these variations are not primarily the results of the EU policy framework, but are mainly caused by the way these policies are implemented on the national level. However, comparing the emissions for Switzerland, a country with a high share of MSWI (50%), we do not find significant changes in the emission loads between the reference state and the future considering various scenarios and the uncertainty in the emission loads.

© 2011 Elsevier B.V. All rights reserved.

1. Introduction

In Europe, landfilling is currently the predominant municipal solid waste (MSW) treatment option, claiming a 40% share (status: 2008; CEWEP, 2011). Also, the number of municipal solid waste incineration (MSWI) plants has been constantly increasing. In the year 2008, 405 MSWI plants were in operation in the EU27 member states and 453 all over Europe, with an additional 43 plants planned until 2020 (CEWEP, 2011) (cf. Fig. 1).

This development is a result of several EU municipal waste directives (European Commission, 2011), which have been adopted over the last two decades and which are guiding municipal waste management practice from landfilling towards waste prevention, material recovery, and energy recovery. Several directives, such as the directive on the restriction of the use of certain hazardous substances in electrical and electronic equipment directive (European Commission, 2003), the directive on waste batteries and accumulators, and the directive on packaging and packaging waste (European Commission, 1994) represent three prominent examples. Such directives allow national authorities within a certain scope to stress either recycling or thermal treatment when implementing these policies into national law. The way that the directives are implemented has direct consequences on national waste management practice and the MSWI sector, respectively. However, to the authors' knowledge, studies that account for the consequences of the implementation of municipal waste policies on the future development of the waste management sector and that simultaneously analyze the direct effects on the environment on national levels for Europe are missing.

## Page 2

Several methodologies have been proposed that focus entirely on forecasting future waste generation in Europe. Beigl et al. (2008) provide a thorough review of such approaches, mostly linear regression models, concluding that available municipal waste generation estimation models are mainly driven by social (e.g. population and household size, degree of urbanization) and economic parameters (e.g. gross domestic product, final household consumption expenditures). The effects of future waste generation in combination with different future municipal waste management strategies and operational settings, e.g. the MSW allocation among recycling, landfilling and incineration, which are determined by different municipal waste policy options, are generally not discussed. To our best knowledge, only Skovgaard et al. (2006) have estimated the amount of waste directed to landfills and incineration based on a policy scenario. They considered the gradual reduction of landfilling of biodegradable waste, which is demanded by the EU directive 1999/31/EC (European Commission, 1999), and the number of waste incineration plants under construction and planned until 2020. Furthermore, Christensen et al. (2009) calculated the life cycle CO\(_2\) equivalent (eq) emissions per ton of municipal waste for 40 different municipal waste management scenarios. They describe in detail the methodology applied for constructing scenarios, but the methodological approach on how to select these 40 scenarios from all possible scenarios was not elaborated. In our work, in contrast, we apply a distinct scenario selection algorithm to avoid the assessment of arbitrary or inconsistent scenarios and demonstrate the respective methodological approach.

In this study, we determine scenarios based on both the national implementation of existing EU municipal waste policies and also socio-economic forecasts and then translate these scenarios into spatially and temporally resolved input parameters of a MSWI emission model to simulate the pollutant emission loads. In this way, we explicitly model the direct emissions from waste incineration and analyze their trends, while emissions and resource use from upstream and downstream processes and other waste management technologies (e.g. recycling) are left outside the study scope. This study focuses on analyzing in-depth 11 different pollutants directly emitted to air from incineration to gain deeper insight into how different implementation pathways of municipal waste policies could regionally influence the emission levels of the MSWI sector in the future. Concurrently, the relevance of these emission changes is assessed in the context of the uncertainty of the underlying emission estimation model. Such integrated assessments of combined scenario analysis and probabilistic emission modeling have not been performed before as available waste management models (e.g. EASEWASTE (Kirkeby, 2006)) generally neglect probabilistic information on the model parameters. We provide the theoretical background on the model to calculate median emissions and respective uncertainty ranges from MSWI, formative scenario analysis (FSA), which was used to develop consistent municipal waste policy scenarios, and the approach of coupling the two methods via microsimulation. Furthermore, we present and discuss prospective estimations of emissions from the MSWI sector, with a geographical resolution at the country level. The paper closes with a final discussion about the adequacy of the selected approach.

2. Methodology

2.1. Methodological framework

The timeframe of this study for forecasting the waste sector developments was the year 2020. In 2020 all EU waste directives ratified over the past two decades are expected to be implemented, including their respective targets (such as a certain recycling targets for a specific waste fraction). We started by defining the input parameters required for the probabilistic MSWI emissions model. Then, we compiled existing EU municipal waste legislations that will still influence these input parameters in the future. Based on policies and socio-economic forecasts, we constructed and selected scenarios, which were translated into quantifiable intermediate variables. These were fed into two microsimulation models to compute prospective input parameters for the emission model. Microsimulation models aggregate systems on the level of individual units (IMA, 2011). One of our microsimulations operates at the level of individual MSWI plants and simulates their future technological configurations based on the selected scenario. The other model simulates future municipal waste compositions and amounts of incinerated waste on a country level. We chose the

## Page 3

reference year 2005 as starting point for the modeling. Fig. 2 depicts the applied methodological framework.

2.2. Probabilistic emission modeling for MSWI

We used the probabilistic emission model for municipal solid waste incineration of Koehler et al. (2011), which computes annual pollutant releases to air and water. Plant-specific amounts of incinerated waste are allocated to 20 different materials, according to country-specific waste compositions, and then multiplied with the materials' elemental compositions. The elemental transfer from waste feed to environmental media is calculated by means of transfer coefficients (Baccini and Bader, 1996), according to different plant-specific flue gas cleaning systems, and is then assessed with emission factors. The original model builds on a MSWI plant inventory for 2005 that contains the latest data about plant location, furnace capacity and the flue gas cleaning system of each MSWI plant in Europe. For our study, we expanded the inventory with data from recently constructed MSWI plants and plants planned until 2020. Because the aim was to analyze future emissions on a country level, for those countries that currently do not operate any MSWI plants (e.g. Greece or Lithuania), future plants were assumed to be built in the largest cities, as waste amounts are highest in these regions. All model parameters were described with probability distribution functions derived from literature data. Generic standard deviations were applied for incinerated waste amounts and

## Page 4

for country-specific waste material fractions (Koehler et al., 2011). Although probability distributions derived by statistical analysis are generally preferable, the generic uncertainty parameters provided the opportunity to also model prospective mean input values stochastically. The uncertainty ranges of emission outputs were calculated by a Monte Carlo simulation with Latin hypercube sampled parameters (Iman et al., 1980).

2.3. Scenario analysis

Scenarios have already been widely used for environmental assessment studies (Höjer et al., 2008). We applied an adapted formative scenario analysis (FSA), as described by Scholz and Tietje (2002), to construct waste policy implementation scenarios for the year 2020. FSA was used in earlier in studies about waste management (Spoerri et al., 2009) and in prospective studies in other areas, including spatial planning or mobility (e.g. Gurung and Scholz, 2008; Spielmann et al., 2005). A scenario is defined as the combination of different possible descriptive future states of relevant impact variables. In modifying the original FSA, we defined these impact variables as exogenous variables. An exogenous scenario \( k \) is formally described as a vector:

\[
\vec{s}_k = (d_1^{ex,m_1}, \ldots, d_1^{ex,m_i}, \ldots, d_1^{ex,m_N}) \tag{1}
\]

Exogenous scenarios are composed of different descriptive future states \( m_i \) of \( N \) exogenous variables \( d_1^{ex} \). The future states of one exogenous variable \( d_1^{ex} \) are denoted as \( d_1^{ex,1}, \ldots, d_1^{ex,m_i}, \ldots, d_1^{ex,M_i} \). The total number of all possible exogenous scenarios \( k_0 \) is given by the number of possible combinations of future states of exogenous variables. It is calculated as \( K_0 = \prod_{i=1}^{N} M_i \) (Scholz and Tietje, 2002).

We denoted the scenarios as exogenous because they are constructed from variables, which are exogenous to the system under observation, as waste policy implementations exogenously affect the resulting emissions from the MSWI sector. The input parameters to run the probabilistic emission model for MSWI are labeled as endogenous variables \( d_1^{en} \). They are (i) the country-specific amounts of incinerated MSW \( d_1^{en} \), (ii) the national waste compositions (i.e. shares of waste materials such as paper, plastics, organic waste, metals, etc.) \( d_2^{en} \), (iii) the elemental compositions (e.g. C, F, S, P, Cl, H, N, etc.) of the waste materials \( d_3^{en} \), (iv) the plant-specific incineration process \( d_4^{en} \) (grate furnace or grate furnace with upstream pyrolysis), and (v) the plant-specific flue gas cleaning system \( d_5^{en} \). We distinguished the following flue gas cleaning systems: cyclones, fabric filter, and electrostatic precipitation (CYC/FF/ESP), dry/semi-dry flue gas scrubbing (DRY), and wet flue gas scrubbing (WET) (for detailed set-up see Koehler et al. (2011)). Additional \( N_0 \) removal as well as carbon capture and storage were considered.

With the distinction of endogenous and exogenous variables, we followed other scenario studies (Spielmann et al., 2005; Wiek et al., 2008), which also distinguished between two or more types of variables. According to Bishop et al. (2007), the exogenous variables describe variables that influence endogenous variables but are not themselves influenced by the latter. The advantage of such a differentiation is to exclude the targeted, endogenous variables from the actual scenario construction and selection process, which only considers exogenous variables.

In order to better understand the interrelations between and among endogenous and exogenous variables, we assigned levels of the human system hierarchies according to Scholz (2011) to the variables, ranging from the individual to the group, organizational, institutional, national up to the supranational level. This step represents a methodological extension of the classical FSA. We assumed that variables of a lower hierarchical level (e.g. organizational level) do not influence variables of a higher hierarchical level, for instance the supranational level, as the former are generally of lower legal significance. This assumption simplified subsequent steps of the scenario analysis significantly. The timeframe considered seems to justify this assumption, as the effect of national policies on policies at the EU level would require a longer time to become effective. All endogenous variables were of the organizational or national level, meaning that two of them were specific for each MSWI plant \( (d_4^{en}, d_5^{en}) \) and three of them for each European country \( (d_1^{en}, d_2^{en}, \) and \( d_3^{en}) \). For the exogenous variables, we only considered legislative and socio-economic factors, for which the future states varied among different European countries, (national level) or were equal for all of Europe (supranational level). Based on these hierarchical preconditions, a preliminary set of exogenous variables was defined and then assessed by means of qualitative cross-impact analysis (Asan, 2004) in order to reduce it to a final set of exogenous variables. This final set, depicted in Table 1, contains policies that restrict hazardous substances, influence the allocation of waste to one of the three waste treatment pathways (recycling, landfill, and incineration), or address waste incineration technologies as well as socio-economic factors. Detailed information on qualitative cross-impact analysis and the final set of exogenous variables is included in the supplementary content (Section S1).

Descriptive future states were defined for each exogenous variable. We defined only one descriptive future state for exogenous variables, which express socio-economic factors \( (d_1^{ex} \) to \( d_1^{ex} \)), because here we used forecasts developed by the Statistical Office of the European Communities (2011), or alternatively of the EU energy system model, PRIMES (Capros, 2004; Capros et al., 2007). For each exogenous variable related to a municipal waste policy, we defined two descriptive future states. The fundamental assumption of our study was that waste policies may shift in two general directions: (i) towards energetic recovery and, thus, support waste incineration or (ii) towards material recovery and, thereby, increase recycling. Thus, each variable had different states labeled 'energy recovery' and 'material recovery'. For the exogenous variable \( d_2^{ex} \), which denotes the EU Directive 94/62/EC on packaging waste, for instance, we set a 55% recycling (and additional 5% incineration) target to be fulfilled by the year 2012 as one future state, and an 80% recycling target as the other, with both of them fulfilling the requirements of the respective directive. After defining all descriptive future states \( d_1^{ex,m_i} \) accordingly, all combinatorially possible exogenous scenarios were constructed. There were 12 exogenous variables \( (d_1^{ex} \) to \( d_1^{ex} \)) with two descriptive future states each, and four exogenous variables with only one future state \( (d_1^{ex} \) to \( d_1^{ex} \)) (cf. Table 1). This resulted in 4096 different scenarios.

To reduce this number of possible scenarios to a small set of distinct and internally consistent scenarios we defined four reference scenarios by applying the top-down selection procedure outlined by Scholz and Tietje (2002) and then derived four consistent scenarios close to the references. For that, we assumed that each scenario has a supranational, EU-wide focus and simultaneously a country-specific focus. According to the terminology of Scholz and Tietje (2002), this essentially means that we have two shell scenarios, which reflect the development at the EU level, and two variants, which reflect the developments at the national level. All possible combinations of shells and variants resulted in four reference scenarios \( \bar{s}_{ref} \): Material Recovery (supranational focus)/Material Recovery (national focus) (MR/MR), Material Recovery/Energy Recovery (MR/ER), Energy Recovery/Material Recovery (ER/MR), and Energy Recovery/Energy Recovery (ER/ER). To identify all scenarios that were closest to the four reference scenarios, we modified the 'distance-to-selected' algorithm, developed by Tietje (2005). The distance \( \delta \) between two scenarios, \( \bar{s}_A \) and \( \bar{s}_{ref} \) is defined as the weighted sum of the differences between their exogenous variable states, where \( \omega_i \) is the weighing factor for each exogenous variable. The weights were determined based on how clearly the

## Page 5

Table 1Final set of exogenous variables with their respective descriptive future states.

| Exogenous variables | Future states of exogenous variables | Hierarchical level | Defining | Reference |
|----------------------|--------------------------------------|------------------|----------|-----------|
| \(d_1^{ex}\) EU Directive 86/278/EEC (Sewage Sludge) | 1 | Tightening of 86/278/EEC (sewage sludge incinerated) | National | \(d_1^{en}, d_2^{en}\) | European Commission (1986) |
| \(d_2^{ex}\) EU Directive 94/62/EC (Packaging Waste) | 1 | Implementation of 86/278/EEC (sewage sludge in agriculture) | National | \(d_1^{en}, d_2^{en}\) | European Commission (1994) |
| \(d_3^{ex}\) EU Directive 1999/31/EC (Landfilling) | 1 | Implementation of 94/62/EC (recycling of packaging waste) | National | \(d_1^{en}, d_2^{en}\) | European Commission (1999) |
| \(d_4^{ex}\) EU Directive 2002/96/EC (WEEE) | 1 | Implementation of 1999/31/EC (incineration of biodegradable waste) | National | \(d_1^{en}, d_2^{en}\) | European Commission (2003a) |
| \(d_5^{ex}\) EU Directive 2006/66/EC (Batteries and Accumulators) | 2 | Implementation of 2002/96/EC (years later than regulated by the Directive) | National | \(d_1^{en}, d_2^{en}\) | European Commission (2006a) |
| \(d_6^{ex}\) EU Directive 2002/95/EC (RoHS) | 1 | Tightering of 2006/66/EC (45% recovery in 2012, 75% recovery in 2016) | Supranational | \(d_3^{en}\) | European Commission (2003) |
| \(d_7^{ex}\) EU Regulation 1013/2006 (Waste Shipment) | 1 | Tightering of 2002/95/EC (additional heavy metals banned) | Supranational | \(d_1^{en}\) | European Commission (2006b) |
| \(d_8^{ex}\) Energy from Waste | 1 | Tightering of 1013/2006 (municipal waste shipment prohibited) | National | \(d_1^{en}\) | Capros et al. (2007) |
| \(d_9^{ex}\) EU Directive 2008/1/EC (IPPC) | 1 | Energy from waste (20% of biomass energy) | National | \(d_4^{en}\) | European Commission (2008b) |
| \(d_{10}^{ex}\) EU Directive 2000/76/EC (Incinerator) | 1 | Energy from waste (today's share of biomass energy) | National | \(d_4^{en}, d_5^{en}\) | European Commission (2000) |
| \(d_{11}^{ex}\) EU Directive 2009/29/EC (EU ETS) | 1 | Best available technology for new and existing (after 30a) MSWI plants | National | \(d_5^{en}\) | European Commission (2009) |
| \(d_{12}^{ex}\) Proposal for EU Directive 2008/0015 (CCS) | 1 | Pyrolysis and gasification penetrate the market | Supranational | \(d_4^{en}, d_5^{en}\) | European Commission (2008a) |
| \(d_{13}^{ex}\) Economic Development | 1 | Implementation of 2000/76/EC (limit values) | National | \(d_5^{en}\) | Capros et al. (2007) |
| \(d_{14}^{ex}\) Demographic Development | 1 | Tightering of 2000/76/EC (more stringent limit values) | National | \(d_5^{en}, d_6^{en}\) | Capros et al. (2007) |
| \(d_{15}^{ex}\) Total Amount of Municipal Solid Waste | 1 | Implementation of 2009/29/EC (excluding MSWI) | National | \(d_1^{en}\) | European Commission (1991) |
| \(d_{16}^{ex}\) Total Amount of Sewage Sludge | 1 | Tightering of 2009/29/EC (including MSWI) | National | \(d_1^{en}\) | European Commission (1991) |

variable could be assigned to either material or energy recovery (i.e. 0.5 = barely assignable, 1 = assignable, 2 = strongly assignable).

\[\delta(\bar{s}_A, \bar{s}_{ref}) = \sum_{i=1}^{N} \begin{cases} \omega_i & \text{if } d_i^{ex,mi}(A) \neq d_i^{ex,mi}(ref) \\ 0 & \text{otherwise} \end{cases} \quad (2)\]

For each reference scenario \(\bar{s}_{ref}\), a set \(B_{ref}\) of neighboring scenarios was identified, where \(\delta(\bar{s}_k, \bar{s}_{ref}) \leq 4\) was true for all \(\bar{s}_k \in B_{ref}\). An inconsistency check was performed for each scenario in \(B_{ref}\) by applying the cross-impact balance analysis, proposed by Weimer-Jehle (2006). The procedure is based on a cross-impact matrix, which uses qualitative cross-impact judgments on the interdependencies between all future states of all exogenous variables.

While other waste management scenario studies (e.g. Spoerri et al., 2009) construct cross-impact matrices based on expert knowledge from waste treatment businesses, public authorities, or pressure groups, in our study, we filled the cross-impact matrix on the basis of the expertise of the study team (cf. supplementary content S1.3).

2.4. Microsimulation

After selecting the scenarios, we translated all future states for all exogenous variables into qualitative values of intermediate variables and determined them for each year from 2005 to 2020 for 33 European countries (27 EU member states, the three accession

## Page 6

Table 2
List of selected scenarios. For each scenario the state of each variable is shown (as defined in Table 1) as well as the distance to the reference scenarios and its internal consistency \( c(\hat{s}_k) \) according to Weimer-Jehle (2006).

| Scenarios \(\bar{s}_k\) | \(d_1^{ex,m_1}\) | \(d_2^{ex,m_2}\) | \(d_3^{ex,m_3}\) | \(d_4^{ex,m_4}\) | \(d_5^{ex,m_5}\) | \(d_6^{ex,m_6}\) | \(d_7^{ex,m_7}\) | \(d_8^{ex,m_8}\) | \(d_9^{ex,m_9}\) | \(d_{10}^{ex,m_{10}}\) | \(d_{11}^{ex,m_{11}}\) | \(d_{12}^{ex,m_{12}}\) | \(\delta(\hat{s}_k, \bar{s}_{ref})\) | \(c(\hat{s}_k)\) |
|------------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| Supranational focus | National focus |              |              |              |              |              |              |              |              |              |              |              |              |
| Material Recovery | Material Recovery | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 0 | 0 |
| Material Recovery | Energy Recovery | 1 | 1 | 1 | 2 | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 2.5 | 0 |
| Energy Recovery | Material Recovery | 2 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 4 | -1 |
| Energy Recovery | Energy Recovery | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 0 |
| \(\omega_i\) | 1 | 1 | 1 | 0.5 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |

states Croatia, the Former Yugoslav Republic of Macedonia, and Turkey, and the non-EU states of Iceland, Norway and Switzerland). The value of an intermediate variable is not constant but rather changes over time. For instance, if the exogenous variable, 'EU Directive 2006/66/EC (Batteries and Accumulators)', requires a 45% recycling rate in 2016, then its corresponding intermediate variable, 'recycled batteries and accumulators', will change linearly from the current recycling rate to 45% in 2016 and remain constant after that.

Supplementary content Section S3 describes how spatially and temporally resolved values for all intermediate variables were determined. All intermediate variables were combined in a microsimulation to model prospective annual municipal waste properties for each country. The municipal waste properties consisted of prospective values for the amounts of incinerated waste and the waste composition.

A second microsimulation considered the MSWI plant properties based on the aforementioned MSWI plant inventory. The inventory contained data about the location, the current flue gas cleaning system, and date of the last refurbishment of each individual MSWI plant in Europe. We assumed a 15-year refurbishment cycle for MSWI plants. Thus, we were able to simulate the future MSWI plant properties on an annual basis up to the year 2020. The outputs of the two microsimulation models were then fed into the MSWI emission estimation model for the calculation of respective future emission loads for 2020.

3. Results and discussion

3.1. Exogenous scenarios

Based on the scenario selection algorithm described above, four exogenous scenarios (cf. Table 2) were identified. They are the closest consistent representatives of the defined reference scenarios. The 'Material Recovery/Material Recovery' scenario is fully consistent and identical with its reference scenario. For the reference scenario 'Energy Recovery/Material Recovery' a close and fully consistent representative could not be identified. The closest scenario has a distance of four and one inconsistency. This suggests that the simultaneous promotion of energy recovery at the EU level, with a focus on material recycling at the national level is not plausible. In contrast, for the reference scenario 'Material Recovery/Energy Recovery', a representative scenario was found that was fully consistent. This scenario represents the case in which material recovery is favored at the EU level while national authorities are promoting energy recovery. However, the representative scenario differs in three future states from its reference: in the cases of the WEEE directive, the waste batteries directive, and the IPPC directive. This means that consistency can only be achieved if the future states of these three variables also promote material recovery at a national level. The 'Energy Recovery/Energy Recovery' scenario differs in the future state of the variable \( d_8^{ex} \) (IPPC) from its reference, which indicates that promoting energy recovery also brings forward new incineration technologies.

3.2. Future emissions from European waste incineration

The two most diverse exogenous policy scenarios (MR/MR and ER/ER) provide the range in which emissions from MSWI in Europe may vary, given a certain growth of the population and the national economies. For the reference years 2005 and 2020, the air emissions of greenhouse gases and cadmium were calculated for 33 European countries (cf. Fig. 3). In this analysis, greenhouse gases (in \( \text{CO}_2 \) equivalents) comprise non-biogenic \( \text{CO}_2 \) (primarily stemming from plastics), \( \text{CH}_4 \) and \( \text{N}_2\text{O} \). The weights were chosen according to the characterization factors for the global warming potential over 100 years (IPCC, 2007). Cadmium was chosen because this heavy metal is directly or indirectly targeted by several exogenous variables. Normalization by the number of inhabitants allows for a comparison to the reference year 2005. As a result, the two scenarios lead to different emission levels.

For MR/MR, we find a slight increase in greenhouse gases in the year 2020 as compared to 2005. The increase concerns, with some exceptions (Ireland, Latvia, Slovakia, Slovenia, and Turkey), only countries that were already incinerating municipal waste in 2005. For countries that presently incinerate a substantial share (around 50-55%) of their MSW (e.g. Switzerland or Denmark), per-capita GHG emission levels are stable for all three cases (reference year 2005, MR/MR, ER/ER). As these countries already have a developed recycling system (recycling rates 35-40%), the scenarios will not change their waste management regime substantially. Increases in greenhouse gases are induced by the increase of population in combination with economic growth leading to absolute increases in municipal waste amounts.

The ER/ER scenario represents an extreme scenario, in which some countries without MSWI in the year 2005 are forced to incinerate a third of their municipal solid wastes (e.g. Slovenia) by 2020. Others, with a marginal share of 0.3% MSWI in 2005 (Statistical Office of the European Communities, 2011), like Poland, would even have to incinerate 85% of their MSW, a target quantity that can hardly be achieved. The United Kingdom as another example would have to increase MSWI from 8% in 2005 (Statistical Office of the European Communities, 2011) to 44% in 2020. The ER/ER scenario leads to a situation where half of the European countries release more than 195 kg of \( \text{CO}_2 \) eq/capita/yr via the stacks of their MSWI plants, which represents a substantial increase in comparison to 2005. At that time, the annual per-capita GHG emission level averaged over all European countries was 73 kg \( \text{CO}_2 \) eq (with a median of 19 kg \( \text{CO}_2 \) eq/capita/yr).

Cadmium emission levels per capita for all countries in the MR/MR scenario are lower or equal to the emission levels of the reference year 2005. The WEEE and the waste batteries directives have direct impacts on the amount of cadmium in waste by reducing cadmium-containing items transferred to incineration. Hereby, the recycling rate for batteries was assumed to be 75% in 2016,

## Page 7

and an average recycling target of 68% for WEEE had already been achieved in 2006. In the ER/ER scenario, in contrast, the both aforementioned directives lead to substantially lower recycling rates for batteries of 45% in 2016 and for WEEE of 68% in 2016. This explains why cadmium emission levels are considerably higher than for the MR/MR situation. Despite increased amounts of incinerated waste across Europe, only in some countries (e.g. Spain or Germany) do per-capita cadmium loads exceed the 2005 levels. In 2020, these countries will still rely on CYC/ESP/FF and DRY flue gas cleaning technology (around 50% of the plants), as these systems

## Page 8

### United Kingdom

| Country | GHG | SO2 | NOx | NH3 | HCl | PM10 | PCDD/F | Cd | Hg | Pb | Zn |
|----------|-----|-----|-----|-----|-----|------|--------|-----|-----|-----|-----|
| UK       | 1.3 | 1.3 | 1.4 | 1.4 | 1.2 | 1.3   | 1.3     | 0.8 | 1  | 1.1 | 1.7 |
| UK       | 1.5 | 1.4 | 1.4 | 1.4 | 1.3 | 1.3   | 1.4     | 0.9 | 1.2 | 1.4 | 2.1 |
| UK       | 1.5 | 1.4 | 1.4 | 1.4 | 1.3 | 1.4   | 1.4     | 1   | 1.3 | 1.4 | 2.1 |
| UK       | 1.5 | 1.4 | 1.4 | 1.4 | 1.3 | 1.3   | 1.3     | 1   | 1.3 | 1.4 | 2.1 |

### Poland

| Country | GHG | SO2 | NOx | NH3 | HCl | PM10 | PCDD/F | Cd | Hg | Pb | Zn |
|----------|-----|-----|-----|-----|-----|------|--------|-----|-----|-----|-----|
| Poland  | 1.3 | 0.9 | 0.5 | 1.3 | 0.4 | 1.1   | 1.1     | 0.05| 0.4| 0.1| 0.04|
| Poland  | 7.3 | 6.2 | 3.6 | 9.7 | 1.7 | 5.5   | 5.5     | 0.2 | 1.9| 0.6| 0.1|
| Poland  | 1.3 | 1.1 | 0.5 | 1.3 | 0.5 | 1.2   | 1.3     | 0.09| 0.8| 0.2| 0.06|
| Poland  | 7.3 | 6.2 | 3.7 | 9.7 | 1.7 | 5.5   | 5.4     | 0.2 | 2.2| 0.6| 0.1|

### United States

| Country | GHG | SO2 | NOx | NH3 | HCl | PM10 | PCDD/F | Cd | Hg | Pb | Zn |
|----------|-----|-----|-----|-----|-----|------|--------|-----|-----|-----|-----|
| US       | 1.3 | 0.9 | 0.5 | 1.3 | 0.4 | 1.1   | 1.1     | 0.05| 0.4| 0.1| 0.04|
| US       | 7.3 | 6.2 | 3.6 | 9.7 | 1.7 | 5.5   | 5.5     | 0.2 | 1.9| 0.6| 0.1|
| US       | 1.3 | 1.1 | 0.5 | 1.3 | 0.5 | 1.2   | 1.3     | 0.09| 0.8| 0.2| 0.06|
| US       | 7.3 | 6.2 | 3.7 | 9.7 | 1.7 | 5.5   | 5.4     | 0.2 | 2.2| 0.6| 0.1|

### United Kingdom

| Country | GHG | SO2 | NOx | NH3 | HCl | PM10 | PCDD/F | Cd | Hg | Pb | Zn |
|----------|-----|-----|-----|-----|-----|------|--------|-----|-----|-----|-----|
| UK       | 1.3 | 1.3 | 1.4 | 1.4 | 1.2 | 1.3   | 1.3     | 0.8 | 1  | 1.1 | 1.7 |
| UK       | 1.5 | 1.4 | 1.4 | 1.4 | 1.3 | 1.4   | 1.4     | 0.9 | 1.2 | 1.4 | 2.1 |
| UK       | 1.5 | 1.4 | 1.4 | 1.4 | 1.3 | 1.4   | 1.4     | 1   | 1.3 | 1.4 | 2.1 |

### United States

| Country | GHG | SO2 | NOx | NH3 | HCl | PM10 | PCDD/F | Cd | Hg | Pb | Zn |
|----------|-----|-----|-----|-----|-----|------|--------|-----|-----|-----|-----|
| US       | 1.3 | 0.9 | 0.5 | 1.3 | 0.4 | 1.1   | 1.1     | 0.05| 0.4| 0.1| 0.04|
| US       | 7.3 | 6.2 | 3.6 | 9.7 | 1.7 | 5.5   | 5.5     | 0.2 | 1.9| 0.6| 0.1|
| US       | 1.3 | 1.1 | 0.5 | 1.3 | 0.5 | 1.2   | 1.3     | 0.09| 0.8| 0.2| 0.06|
| US       | 7.3 | 6.2 | 3.7 | 9.7 | 1.7 | 5.5   | 5.4     | 0.2 | 2.2| 0.6| 0.1|

## Page 9

were installed just recently. As a consequence, refurbishments will most likely not be performed before 2020. Countries with a high share of MSWI plants equipped with WET flue gas treatment, including Switzerland (100% WET) and Austria (93% WET), are generally less sensitive to increased incineration. This finding is consistent with the cadmium air emission levels determined by Koehler et al. (2011) for DRY and WET flue gas cleaning technology.

Although the ER/ER scenario is rather extreme in terms of amounts of incinerated waste, our results suggest that the exogenous scenarios constructed have plausible consequences on future emissions from MSWI compared to the reference year 2005. There are three main drivers behind the emission levels of greenhouse gases and cadmium: (i) the amount of incinerated waste, (ii) policies restricting hazardous substances by reducing pollutant-containing items in the incineration waste, and (iii) policies addressing the technical standards of waste incineration technologies. These exogenous drivers, together with the initial state of the national MSWI sectors and the national MSWI plant inventory, define the emission levels in each individual country.

3.3. Emissions in Switzerland, the United Kingdom, and Poland

Based on the aforementioned findings, we investigated the three countries Switzerland, United Kingdom, and Poland in greater detail. Our goals were twofold: first, to better understand the impact of changes in national implementation of the different waste policies (i.e. the MR/ER and the ER/MR scenarios) and, second, to assess the relevance of model uncertainties on air emission loads in relation to the differences induced by the scenario analysis (cf. Fig. 4). This detailed analysis allows us to consider further pollutants, such as SO₂, NOₓ, NH₃, and HCl, PM₁₀ and dioxins, as well as three more heavy metals (Hg, Pb and Zn).

Switzerland (CH) was chosen as a representative of countries with a predominant share of thermal treatment (50% in the year 2008) in their national waste management systems. Although the United Kingdom (UK) and Poland (PL) are comparable with regard to their waste management strategies (<25% incineration; cf. Fig. 1), there are differences in their historic waste treatment choices. While the oldest still operating MSWI plant in the UK was built in 1970, PL just built their first plant 15 years ago. In the year 2008, the UK was incinerating 9.7% of their MSW while Poland was incinerating just 0.6% (Statistical Office of the European Communities, 2011), whereas more than 25% of MSW was recycled in both countries (48.5% in the UK; 28.1% in Poland). In Fig. 4 we compare the country-specific pollutant emission loads of eleven typical air pollutants (e.g. CH₄, SO₂ or heavy metals), including their uncertainty ranges calculated by the MSWI emission model for all four scenarios and for the reference year 2005.

In the case of Switzerland the exogenous scenarios have only a minor influence on the total emission loads. The differences in emission loads identified by the scenario analysis are completely overlaid by the error bars triggered by uncertain MSWI model parameters (e.g. waste amounts and material compositions). Also, there is no clear difference to the 2005 emission situation. For the median values there are trends appearing, such as slightly higher GHG emissions for 2020 (by factors of 1.3–1.5); however, considering the uncertainties of the emission model, for the Swiss case the consequences of the scenarios do not show significant variations. For the UK and PL cases there are observable changes in the median yearly emission levels, which are directly controlled by the scenario settings. For the UK the 95% confidence intervals for some of the pollutants (SO₂, NOₓ, PM₁₀, PCDD/F, Hg, and to some extent also Cd) and the four scenarios are overlapping. This indicates that although there is a similar pattern for the median emissions under the four scenarios such as in Switzerland, differences in the prospective emission loads are within the range of the uncertainties of the MSWI emission model. In this case, the scenario analysis does not give an answer as to whether the implementation of the selected waste policies will lead to significantly different emission situations. However, variations in GHG, NH₃, and HCl emissions are clearly induced by the varying exogenous policy scenarios. The factors between the median emissions of the reference year and the MR/MR and the ER/ER scenarios range for PL (UK) from 1.4 to 336 (1.3 to 7.3) for GHG, 1.8 to 561 (1.3 to 9.7) for NH₃, and 25.4 and 2,591 (0.4 to 1.7) for HCl, thus giving a clear indication of future developments regarding the emission levels in Poland and the UK. The parameter uncertainties for C, which determine part of the uncertainty of GHG, are small due to accurate traceability of C in waste input and the respective transfer of this element to air (Koehler et al., 2011). In the case of Poland, the uncertainty ranges of the emission loads – except for Hg and PM₁₀ – are not overlapping for the four scenarios. Compared to the reference case 2005 significantly different emission loads can also be observed for SO₂, Pb, and Zn emissions.

The scenario specific results for the UK, and even more for Poland, evidently indicate that there are considerable differences between the impacts of national and supranational-level policies. MR/MR and ER/MR, as well as ER/ER and MR/ER, yield almost identical results. These results pinpoint that the emission loads resulting from the scenarios are particularly driven by exogenous variables with a national focus. Thus, supranational exogenous variables – which determine whether regulations are implemented EU-wide in the same manner – only slightly influence the pollutant emissions. If the EU focus was on material recovery, while the national waste management strategy of the UK was aiming at energetic recovery from MSWI, then emission loads would increase. Depending on the pollutant type, this increase would amount to a factor of 7.3 for GHG, 6.2 for SO₂ and 9.7 for NH₃, compared to the year 2005. If the national strategy promoted material recovery as well, then the amount of incinerated MSW would only increase by 20%.

4. Conclusions

We have presented a quantitative approach for the estimation of future emissions from the MSWI sector for various air pollutants. The scenario analysis applied not only included socio-economic variables, it primarily focused on the effects of different waste policies and their interactions as well. The chosen approach of combining a probabilistic MSWI emission model with an adapted formative scenario analysis reflects a suitable method to assess how the implementation of waste policies both at the EU and the national level might affect emission loads from the MSWI sector in future. The main advantage of the chosen methodology is that we can elaborate consistent ensembles of policy measures by means of a scenario analysis and exemplify the impacts of these interrelations through an emission model. We found that introducing hierarchies of variables can substantially facilitate scenario analysis. They both allow for a simplified cross-impact analysis and also introduce a regional focus into the scenarios. However, the assumption that variables of a higher hierarchy cannot influence variables of a lower hierarchy only holds true under the assumption that no feedbacks from low hierarchy variables are expected within the time period under observation. For the time span of 15 years, which was used in our study, the assumption can be regarded as reasonable.

The goal of the scenario selection was to find the closest relatives to the predefined reference scenarios for material and energy recovery. In this way we ensured that the developed scenarios would reflect plausible future states of the MSWI sector in Europe. Despite this methodological choice we found that mainly in countries with little or no waste incineration in their waste management

## Page 10

regimes the developed scenarios had major consequences for future MSWI emission loads. In contrast, the effects of the scenarios were almost negligible for countries with an already established waste incineration strategy. The resulting median emissions for the scenario focused on energy recovery suggest that if, for instance, power production from MSWI plants were to be promoted in the context of a renewable energy strategy, the various pollutant emissions would not increase equally. As more greenhouse gases would be directly emitted, Cd emissions might even be reduced due to better flue gas cleaning systems.

These findings were supplemented by analyzing the underlying parameter uncertainties of the applied MSWI emission model. We found that depending on the country and the pollutant the introduced 95% confidence intervals completely masked the changes in emission loads induced by the different scenarios. The combination of scenario analysis with a probabilistic emission model puts the differences between the scenario results into perspective. This core finding clearly implies that results from scenario analyses should be in any case interpreted with care, if uncertainties and variability in the underlying parameters are not taken into account in the modeling exercise. Thus, it may indicate that differences in scenario results are not significant.

This study is subject to certain limitations and the inclusion of a large variety of variables asked for simplification. For instance, the technological development of MSWI plants was simply represented by grate incineration and an upstream pyrolysis process. Thereby, further progress in incineration processes and other already available combustion technologies such as fluidized bed reactors were neglected (European IPPC Bureau, 2006; Spoerri et al., 2010). Also, the choice of focusing only on policy implementation scenarios may to some extent limit the robustness of our results as changing socio-economic parameters (e.g. population growth) and legal policies may have complex and considerable interactions, which were not studied here. This cut-off of further parameters was chosen to avoid an exponential increase in efforts to identify causal relations. Nevertheless, the model is capable of examining such distinct interrelations.

Furthermore, we only investigated the impacts of exogenous waste policy implementation scenarios on the direct emissions to air from the waste incineration sector alone. A complementary study that also considers pollutant releases into all environmental media (i.e. water and soil) and also from recycling, landfilling and other treatment technologies, including the supply chains of auxiliary material and services, would additionally shed light on the overall environmental performance of waste management systems influenced by specific policies. Such extended analyses could also reveal trade-offs and potential problem shifts by stressing either recycling or incineration of municipal waste. Christensen et al. (2009), for instance, showed that the recycling of paper saves greenhouse gas emissions compared to primary production. On the other hand, higher loads of greenhouse gas emissions are generated in the energy sector as power production in incineration plants is reduced by a lowered calorific value of the incinerated waste and thus the equivalent amount of electricity generation has to be replaced by marginal electricity from coal power plants. Such interrelations can be further assessed by applying a life cycle perspective. Although our study focuses on direct emissions from waste incineration, it provides a general scenario analysis framework coupled with uncertainty assessment that could enhance prospective life cycle assessment studies for waste management or other sectors.

Overall, the proposed methodology has its most significant strength in the combination of a probabilistic municipal solid waste incineration emission model with a structured scenario analysis method. It thereby enables the determination of different prospective and country-specific emission loads, depending on exogenous policy implementation scenarios. Uncertainty analysis allows for appraising the significance of emission load changes due to scenarios. The presented methodology provides a valuable basis for prospective analyses of other economic sectors, such as the energy and transportation sectors, particularly when in combination with other methods like life cycle assessment.

Acknowledgements

This work was carried out within and financially supported by the HEIMTSA EU integrated project (www.heimtsa.eu) under the EU Sixth Framework Programme. We thank Andy Spoerri for his valuable and profound feedback and Ari Zwick for language proof reading.

Appendix A. Supplementary data

Supplementary data associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2011.09.002.

References

Asan U. A fuzzy approach to qualitative cross impact analysis. Omega 2004;32:443-58.
Baccini P, Bader H-P. Regionaler Stoffhaushalt: Erfassung, Bewertung und Steuerung. Heidelberg (DE): Spektrum Akademischer Verlag; 1996.
Beigl P, Lebersorger S, Salhofer S. Modelling municipal solid waste generation: a review. Waste Management 2008;28:200-14.
Bishop P, Hines A, Collins T. The current state of scenario development: an overview of techniques. Foresight 2007;9:5-25.
Capros P. The PRIMES energy system model summary description. Athens (GR): National Technical University of Athens (NTUA); 2004.
Capros P, Mantzos L, Papandreou V, Tasios N. European energy and transport – trends to 2030. Brussels (BE): Directorate-General for Energy and Transport (DG TREN); 2007.
CEWEP. Confederation of European Waste-to-Energy Plants. http://www.cewep.com/ [website consulted 15.02.11].
Christensen TH, Simion F, Tonini D, Møller J. Global warming factors modelled for 40 generic municipal waste management scenarios. Waste Management & Research 2009;27:871-84.
EEA. The road from landfilling to recycling: common destination, different routes. Copenhagen (DK): European Environment Agency (EEA); 2007.
European Commission. Council Directive 86/278/EEC of 12 June 1986 on the protection of the environment, and in particular of the soil, when sewage sludge is used in agriculture. Official Journal of the European Communities 1986; L181:6-12.
European Commission. Council Directive 91/271/EEC of 21 May 1991 concerning urban waste-water treatment. Official Journal of the European Communities 1991; L135:40-52.
European Commission. European Parliament and Council Directive 94/62/EC of 20 December 1994 on packaging and packaging waste. Official Journal of the European Communities 1994; L365:266-87.
European Commission. Council Directive 1999/31/EC of 26 April 1999 on the landfill of waste. Official Journal of the European Communities 1999; L182:1-22.
European Commission. Directive 2000/76/EC of the European Parliament and the Council of 4 December 2000 on the incineration of waste. Official Journal of the European Communities 2000; L332:91-111.
European Commission. Directive 2002/95/EC of the European Parliament and of the Council of 27 January 2003 on the restriction of the use of certain hazardous substances in electrical and electronic equipment. Official Journal of the European Communities 2003; L37:19-23.
European Commission. Directive 2002/96/EC of the European Parliament and of the Council of 27 January 2003 on waste electrical and electronic equipment (WEEE). Official Journal of the European Union 2003a; L37:1-24.
European Commission. Directive 2006/66/EC of the European Parliament and the Council of 6 September 2006 on batteries and accumulators and waste batteries and accumulators and repealing Directive 91/157/EEC. Official Journal of the European Communities 2006a; L266:1-14.
European Commission. Regulation No 1013/2006 of the European Parliament and the Council of 14 June 2006 on shipments of waste. Official Journal of the European Union 2006b; L190:1-98.
European Commission. 2008/0015 Proposal for a Directive of the European Parliament and the Council on the geological storage of carbon dioxide. 2008.
European Commission. Directive 2008/1/EC of the European Parliament and the Council of 15 January 2008 concerning integrated pollution prevention and control. Official Journal of the European Communities 2008b; L24:8-29.
European Commission. Directive 2009/29/EC of the European Parliament and of the Council of 23 April 2009 amending Directive 2003/87/EC so as to improve and extend the greenhouse gas emission allowance trading scheme of the Community. Official Journal of the European Union 2009; L140:63-87.

## Page 11

European Commission Summaries of EU legislation. http://europa.eu/legislation_summaries/environment/waste_management/index_en.htm [website consulted 15.02.11].European IPPC Bureau. Reference document on the best available techniques for waste incineration. Waste management and the environment III. Seville, ES: WIT Press; 2006. Gurung DB, Scholz RW. Community-based ecotourism in Bhutan: expert evaluation of stakeholder-based scenarios. The International Journal of Sustainable Development and World Ecology 2008;15:397-411. Höjer M, Ahlroth S, Dreborg K-H, Ekvall T, Finnveden G, Hjelm O, et al. Scenarios in selected tools for environmental systems analysis. Journal of Cleaner Production 2008;16:1958-70. IMA. International Microsimulation Association. http://www.microsimulation.org/ [website consulted 15.02.11]. Iman RL, Davenport JM, Zeigler DK. Latin hypercube sampling (program user's guide). Texas, TX: Sandia Laboratories; 1980. IPCC Contribution of Working Group I to the fourth assessment report of the intergovernmental panel on climate change. New York, NY: IPCC; 2007. Kirkeby JT. Environmental assessment of solid waste systems and technologies: EASEWASTE. Waste Management & Research 2006;24:3-15. Koehler A, Peyer F, Salzmann C, Saner D. Probabilistic and technology-specific modeling of emissions from municipal solid-waste incineration. Environmental Science & Technology 2011;45:3487-95. Scholz RW. Environmental literacy in science and society: from knowledge to decisions. Cambridge (UK): Cambridge University Press; 2011.

