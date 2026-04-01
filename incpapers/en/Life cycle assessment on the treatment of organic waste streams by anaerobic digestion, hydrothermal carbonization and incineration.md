## Page 1

Life cycle assessment on the treatment of organic waste streams by anaerobic digestion, hydrothermal carbonization and incineration

Felix Mayer a,*, Ramchandra Bhandari a, Stefan A. Gath b

a Institute for Technology and Resources Management in the Tropics and Subtropics, TH Köln (University of Applied Sciences), Betzdorfer Strasse 2, 50679 Cologne, Germany
b Department of Agricultural Sciences, Nutritional Sciences and Environmental Management, Justus-Liebig-University, Heinrich-Buff-Ring 26-32, 35392 Giessen, Germany

ABSTRACT

By means of source-segregation, organic waste streams are deterred from mass-burning and more sustainable treatment paths may be enabled. This study analyzed the environmental and economic performance of custom treatment paths for organic waste streams in Germany towards energy generation. The reference quantity was the production and export of 1 kWh of exergy, while treating a certain amount of waste. The methodologies of environmental life cycle assessment (eLCA) and levelized costs of exergy (LCOE) were applied. The considered treatment systems were (i) anaerobic digestion, (ii) hydrothermal carbonization (HTC) and (iii) incineration. The technologies were considered individually or in a cascade. The analyzed waste streams were the organic fraction of municipal solid waste (OFMSW), food waste and waste wood.

For food waste and OFMSW, anaerobic digestion followed by the spreading of the digestate was characterized by overall beneficial environmental and economic properties. As the preferable treatment system was the same for both substrates, a separate collection of food waste was not considered worthwhile. For waste wood, the most environmentally friendly and economic option was direct incineration - either in a waste incinerator or in a lignite power plant. The implementation of an HTC process appeared viable for the treatment of OFMSW and food waste, both from an environmental and economic point of view. However, the energy intensive system must be outlined towards an environmentally friendly heat source. In this context, a cascading of anaerobic digestion with the HTC-process proofed to be an acceptable alternative.

© 2021 Elsevier Ltd. All rights reserved.

1. Introduction

The European waste directive provides guidelines for the treatment of organic waste towards a high environmental compatibility. Provided that reuse of waste is not an option, it suggests material recovery, energy recovery or, ideally, a combination of both (European Union, 2008). Available technologies with a high market maturity include mass burning (energy recovery), composting (material recovery) and anaerobic digestion coupled with digestate spreading (material and energy recovery). Currently, another thermochemical conversion technology draws attention in the waste management sector: the hydrothermal carbonization (HTC). By the application of medium temperatures (180–250 °C) and autogenic pressure, the substrate is converted into a carbonized product (hydrochar) within a liquid environment. As the technology operates under wet conditions, waste streams with a high moisture content appear to be an apt input material for the HTC. At this point however, only few industrial applications of this concept are reported (Saqib et al., 2019).

This study tried to find preferential treatment strategies for organic waste streams from an environmental and economic point of view. Anaerobic digestion, incineration and HTC were thereby compared from a waste-to-energy perspective. The three technologies were considered individually and in a cascaded setup. As each technology is characterized by specific advantages and disadvantages towards the properties of the treated substrate (Table 1), three different waste streams were assessed in this context: the organic fraction of municipal solid waste (OFMSW), food waste

Abbreviations: CHP, combined heat and power; DM, dry matter; eLCA, environmental life cycle assessment; FU, functional unit; GWP, global warming potential; HTC, hydrothermal carbonization; LCI, life cycle inventory; LCIA, life cycle impact assessment; LCOE, levelized costs of exergy; MSW, municipal solid waste; OFMSW, organic fraction of municipal solid waste; O+M, operation and maintenance; wc, water content.

* Corresponding author.
E-mail address: felix.mayer.thk@gmail.com (F. Mayer).

## Page 2

Table 1
Advantages and disadvantages of the considered treatment options in the realm of the treated substrates.

| Advantages | Anerobic digestion | Incineration | HTC |
|-------------|---------------------|--------------|-----|
|             | Substrates with high moisture contents can be treated (up to 98 wt.-%) (Kaltschmitt et al., 2016) | No specific pre-treatment is required (Newohall et al., 2019). | Wet substrates are applicable (Pandey et al., 2019) |
|             | Infinitely scalable (Pullen, 2015) | Chemically-bound energy can be completely converted (Pavlas et al., 2011) | High dewaterability (to > 50% DM) of the product (hydrochar), due the development of a hydrophobic character (Hitzl et al., 2015) |
|             | Energy-autarkic operation mode (Wellinger, 2013) | Grate systems operate autarkic for LHV > 6 MJ (Rand et al., 2000) | Product is characterized by a higher carbon share and LHV in comparison to the input material (Kaltschmitt et al., 2016) |
|             | Production of a high-quality secondary fuel (biogas) and nutrients can be recovered from the digestate (Bank, 2007) | Residues are hygienically flawless and solid residues may be considered inert (Bank, 2007) | |
| Disadvantages | Only easily biodegradable substrate is converted (Kaltschmitt et al., 2016). | Only plants with a high throughput are economic (Flamme et al., 2018) | Market maturity is not yet reached (Blöhse et al., 2017) |
|             | Sensitive to inhibitors (e.g. heavy metals, disinfectants, antibiotics) (Kaltschmitt et al., 2016). | High moisture contents impair the combustion process (Bank, 2007) | External thermal energy demand is required for the carbonization process (Blöhse et al., 2017) |
|             | High retention times (several days) (Bank, 2007) | Extensive flue gas treatment systems are required (Newuhall et al., 2019) | Transfer of organic matter to the liquid and gaseous phase, which thus evades an energetic exploitation in the realm of the hydrothermal utilization (Krylova and Zaitchenko, 2018; Román et al., 2018). |
|             | Digestate may still contain shares of impurities (e.g. plastics, metal parts etc.) (Logan and Visvanathan, 2019; Weithmann et al., 2018) | Residues (slag and ash) require post treatment (Bank, 2007) | |
|             | Depending on the substrate the digestate requires hygienization (Kaltschmitt et al., 2016). | Nutrient recovery is currently not economical (Huygens et al., 2019). | |
|             | High-temperature corrosion (caused by Cl-species) limits electrical efficiency (Newohall et al., 2019). | | |

a Assuming that biogas is combusted in a combined heat and power plant/boiler to cover the parasitic energy demand of the biogas plant.

and waste wood. They represent the main fractions of the total organic waste generation in Germany and thus their investigation shows a high relevancy. Also, they deviate largely with respect to their composition and properties, which makes them prime examples for the usability of different technological approaches.

To assess environmental impacts from waste treatment systems, environmental life cycle assessment (eLCA) has emerged as proven method. Both anaerobic digestion and incineration were frequently targeted and compared (Laurent et al., 2014; Mayer et al., 2019), but a bias towards either technology for the treatment of organic waste was found to be subject to the technological framework, the utilized substrate and what was included in the impact assessment. Also the HTC-process was previously thoroughly outlined by means of eLCA studies (Berge et al., 2015; Owsianiak et al., 2016; Zeymer et al., 2017). However, it was only contrasted against other alternative waste treatment systems in two studies. Medick et al. (2018) determined the carbon abatement factor for HTC followed by incineration of green waste, when it was compared to a counterfactual scenario consisting of composting and the combustion of hard coal. In Benavente et al. (2017) incineration, anaerobic digestion and HTC followed by incineration were contrasted for the treatment of olive mill waste.

Against the background of previously conducted work this study aims at closing prevailing knowledge gaps by approaching the subsequent objectives: (i) determination on how the HTC process performs from an environmental point in comparison to well established treatment paths for the considered substrates, (ii) analysis of implications of cascaded setups, as it is hypothesized that a sequence of treatment systems, could lead to a higher energy exploitation and synergetic effects along the treatment chain (e.g., onsite heat provision for a secondary heat consuming step), (iii) analysis of the meaningfulness of source-segregation of the considered waste streams. Currently OFMSW and waste wood are collected separately, while food waste is part of the OFMSW. If the preferred treatment path for food waste and OFMSW differ, source segregation of both waste streams appears advantageous. (iv) Lastly also an economic estimation of the HTC process in comparison to proven methods is currently missing in the literature and was included in this study. While environmental sustainability is ranked as the primary objective in the context of circular economy the treatment must also be economically feasible (§7 German Circular Economy Law).

In this study, the environmental impacts of each treatment path were compared, interpreted and broken down in the realm of a hotspot analysis. Thereby preferential treatment strategies could be deducted. The environmental balance was complemented by the calculation of levelized cost of exergy (LCOE) to approximate the economic feasibility. This work represents a continuation of previously conducted work, wherein models and technological properties for the HTC (Stobermack et al., 2020), incineration and anaerobic digestion (Mayer et al., 2020) were outlined.

2. Materials and methods

To maintain a fair comparison, between the treatment strategies, an “Ex Ante” approach (Cucurachi et al., 2018) was chosen to make the different treatment technologies on the respective substrates comparable. This means that all technologies were considered as fully functional within the industrial scale. In the scenarios it was also assumed that source-segregation of food waste was implemented by the post-consumer.

2.1. Substrates

The analyzed waste streams were defined explicitly by their chemical composition. The utilized composition of the three substrates and their digestates are given in Table 2. A more detailed breakdown on the substrates and the composition of secondary waste streams is found in the Supplementary Information II – B.1. Energy yields, emission rates and mass distributions were derived from the elemental composition of waste streams.

OFMSW targeted in this study represented biowaste as found in German biowaste bins (code 20 03 01 04, according to the German waste code system). The elemental composition of samples, which were taken from the reception area of a biogas plant for OFMSW in North Rhine Westphalia, Germany were utilized (Mayer et al., 2020).

For food waste, a comprehensive composition was not available for the German scope. Instead, Danish household food waste (Riber et al., 2009), which was assumed to show similar properties, because of similar consumption patterns (Bräutigam et al., 2014)

## Page 3

was used as a proxy. The dry matter (DM) content, which is bound to have major impacts, on incineration processes was cross-validated with other sources from the European scope: Andersen et al. (2011) determined median DM-contents of 25.5 wt-%, Banks et al. (2018) found an average DM-content of 25–27 wt-% across Europe, Chiew et al. (2015) states 28.7 wt-% and Zhang et al. (2013) arrive at DM-contents of 23–33 wt-%.

In this study, waste wood represented highly contaminated wood (classes AIII and AIV), which cannot be used for material recovery. The composition was based upon the evaluation of multiple datasets (ECN.TNO, 2020; Fritsche, 2004; Gras, 2002; Kutschera and Winter, 2006) and the water content was 20%. As the HTC process is predestined for wet substrates, the water content of waste wood was altered in the realm of a sensitivity analysis to 50% and 75%.

2.2. Treatment paths

Five different treatment options were assessed for the waste streams. For waste wood, any treatment paths containing anaerobic digestion were not analyzed, as woody biomass does not undergo anaerobic digestion. The referenced throughput rates of the waste streams were 40,000 t/a for OFMSW and 10,000 t/a for food and waste wood.

Option ‘I’: Incineration in a waste incinerator and downstream ash disposal. For waste wood, the co-combustion in a lignite power plant was also assessed (system ‘co-I’).

Option ‘AD’/‘AD + comp’: Anaerobic digestion of organic waste. For OFMSW the digestate was dewatered and the solid digestate underwent tunnel composting (system ‘AD + comp’). The liquid digestate was processed to liquid fertilizer. The digestate from food waste was directly pasteurized (system ‘AD’) and used as fertilizer.

Option ‘AD + I’: Anaerobic digestion followed by combustion of the solid digestate in a waste incinerator. The solid digestate was pre-dried at the anaerobic digestion site, prior to its combustion. Thereby the substrate was dried to an LHV > 6 MJ a point to enable autothermal combustion.

Option ‘HTC + I’: HTC and co-combustion of hydrochar in a lignite power plant. A boundary condition was instated, wherein the solid product must be characterized by H/C and O/C ratios that are similar to lignite (validated against the van-Krevelen in section A.3.5 in the Supplementary Information I). Operational conditions of \(\phi = 200^\circ C\) and \(t = 3\) h were implemented for OFMSW and food waste. Given the higher complexity of the molecular structure in wood, the temperature was increased to 220 \(^\circ C\) for waste wood. Process-water was partly recirculated, while the remainder was purified by means of nanofiltration and reverse osmosis. Excess retentate from the process water treatment was combusted in a municipal waste incinerator.

Option ‘AD + HTC + I’: A combination of ‘AD’ and ‘HTC + I’. Substrate underwent anaerobic digestion first and the solid digestate was post-treated in an HTC-plant (\(\phi = 200^\circ C, t = 3\) h). The hydrochar was co-combusted in a lignite power plant.

The treatment paths for the three different substrates are summarized in Fig. 1. More detailed flowsheets that give the mass and energy flows for each considered scenario are in the Supplementary Information I - A.2. Extensive descriptions of the components are found in A.3.

2.3. Boundary conditions

2.3.1. Onsite heat and electricity distribution

Within the systems heat and/or electricity were produced. The systems were outlined as autarkic systems and parasitic electricity demands were deducted from the produced electricity. Heat demands were preferably satisfied by heat which was co-produced in CHP plants. Both the dryer and the HTC plant required high temperature heat (flue gas stream of the CHP plant). Heat demands of the digester, the pasteurization unit or the district heating system could be satisfied by either low or high temperature heat. If insufficient heat was available onsite, further heat was provided by an external heat source, i.e. natural gas. All systems were optimized to keep the share of external heat to a minimum. However, if systems were spatially separated, heat could not be passed between heat producing and heat consuming components. Flow schemes provided in the Supplementary Information I - A.1 illustrate the relationships.

## Page 4

2.3.2. Export of heat

It was assumed that biogas plants were distant to external heat consumers. Therefore, heat which was produced on-site in a CHP plant could not be exported initially. However, if the parasitic on-site heat demand was satisfied throughout the year, it was assumed that a share of the biogas was branched off to satellite CHP plants, which were located next to residential areas. In this case, it was assumed that 70% of the heat within the district heating system was provided by the CHP system (Dötsch et al., 1998). A standard load profile for detached houses was developed for this purpose (BDEW et al., 2018). Heat that could not be exported due to a disparity in demand and production was not credited. Heat losses were accounted for and they were 15% for losses in the network and 10% at the heat transfer stations of the buildings. The same approach was used for co-produced heat from municipal waste incinerators. However, a spatial proximity to district heating system was always assumed for waste incinerators. Supplementary Information I – A.1 provides further information on the export of heat.

Fig. 1. Schematic visualization of the analyzed treatment paths (AD = anaerobic digestion, I = incineration, HTC = hydrothermal carbonization).

## Page 5

2.4. Environmental assessment

The eLCA was conducted in line with the respective ISO-norms 14040 and 14044.

2.4.1. Goal and scope
The aim of the study was the assessment of a preferential treatment path for organic waste streams, which aim at energy recovery. The outcome of this study shows a high relevancy (i) for coordinators and operators of regional waste management systems, (ii) it may form the basis for the justification of legal frameworks.

The assessment was based upon the situation in Germany, but the geographical scope may be extended to countries with similar waste compositions and technology standards. The system boundary enclosed the entire life cycle of the waste treatment process chain. All activities started with the waste collection and ended with the deposition of residues that could not be exploited any further (e.g. grate ash) or the return of nutrients to the nutrient cycle (e.g. spreading of digestate). The approach may be defined as cradle-to-grave or cradle-to-cradle, given that the transition from the status of a useful material to an unwanted or unusable material is considered as the cradle. Within this study, an attributional LCA approach was chosen.

The systems fulfilled two main functions, i.e. (i) treatment of waste and (ii) production of useful energy. The functional unit (FU) was defined as “the production and export of 1 kWh of exergy, while treating a certain amount of waste”. Exergy merges thereby thermal and electric energy. The exergy factor of electric energy is 1, while the exergy factor of thermal energy was derived from the ratio of the temperature level of the heat (T\text{heat}) to the ambient temperature (T\text{a}). The Carnot efficiency was applied to determine the respective exergy factor: 1-T\text{a}/T\text{heat}. Heat was only credited for, when it was exported and utilized beyond the system boundary in a district heating system. The temperature of the heat was \(\theta_{\text{heat}} = 70^\circ \text{C}\) (inlet temperature at buildings) and the ambient temperature was \(\theta_{\text{a}} = 10^\circ \text{C}\) (average annual temperature).

To harmonize all analyzed product systems, with regards to the treatment of a specific substrate, the same amount of waste would have to be treated in the respective product systems. Systems that showed the highest specific exergy output for each substrate were set as reference and the respective amount of waste that was required to generate 1 kWh of exergy was calculated. Remaining treatment systems were characterized by an exergy output < 1 kWh\text{Ex} for the treatment of the same amount of waste and the residual exergy amount was assumed to be satisfied by the German electricity mix. In Supplementary Information I – A.2 the individual system setups are outlined towards the FU.

Finally, some systems fulfilled a third function, i.e. the return of nutrients. When digestate and compost, were applied to agricultural areas, they were credited as organic fertilizer and were offset against mineral fertilizer (allocation by system expansion).

2.4.2. Life cycle inventory
The entire life cycle inventory (LCI) is fully disclosed and presented in the Supplementary Information II – B.2. The respective literature sources are stated alongside. Where parameters needed to be calculated, the calculation steps are detailed. The ecoinvent database v. 3.5 (Wernet et al., 2016) was used as background database. openLCA v. 1.10 (GreenDelta, 2020) was used as modelling software. The base value of each flow was supplemented by an uncertainty range, which resulted from deviations in the literature or the quality of the data. If only one value was available, the quality of a flow, was assessed by the Pedigree-Matrix (Ciroth et al., 2016).

2.4.3. Life cycle impact assessment
Environmental impacts were calculated by means of the ReCiPe midpoint 2016 (H) method (Heijungs et al., 2009), but long-term effects were not considered. Initially all environmental compartments which are described in the ReCiPe Midpoint 2016 (H), were assessed (Supplementary Information I – A.5). The accumulated uncertainties in the product systems were derived via a Monte-Carlo simulation (1000 runs).

2.4.4. Interpretation
Several mechanisms were used to minimize errors in the modelling phase. Mass and energy balances were closed for each process and for the entire product system. Hotspot analyses were performed to determine the most relevant processes. The impacts of the product systems were compared with the impacts of the German electricity mix to validate whether the calculated values were in the right order of magnitude. Lastly, environmental impacts were weighted by the ReCiPe endpoint (H) methodology (Huijbregts et al., 2017) and were summed up for three areas of protection (damage to human health, ecosystems and resource availability). It was used as an interpretation aid and to determine the most relevant impact categories. The weighting factors are declared in the Supplementary Information I – A.5.

2.5. Economic assessment

Levelized costs of exergy (LCOE) were computed to determine the marginal costs of energy production for the considered treatment options. Equation (1), which is a modified version of the equation for levelized costs of electricity (Konstantin, 2013), was therefore applied.

\[
\text{LCOE} = \frac{\sum_t \text{expenses}}{\sum_t \text{exergy}} \\
= DC \cdot \frac{\sum I_0 + \sum_{t=1}^{N} \frac{(O+M)_t}{(1+r_{DC}-i)^t} + EC \cdot \sum_{t=1}^{N} \frac{(O+M)_t}{(1+r_{FC}-i)^t}}{\sum_{t=1}^{N} \frac{\text{exergy}}{(1+r_{DC}-i)^t} + EC \cdot \sum_{t=1}^{N} \frac{\text{exergy}}{(1+r_{FC}-i)^t}}
\]

(1)

with DC being the share of debt capital [\%], I\text{0} being the investment costs of the plant and additional components [\text{€}], (O + M)\text{t} being the annual net operation and maintenance costs [\text{€/a}], r\text{DC} being the interest rate on debt capital [\%], i being the rate of inflation [\%], exergy being the annual exported exergy consisting of thermal and electric energy [kWh], EC being the share of equity capital [\%], r\text{FC} being the interest rate on equity capital [\%], t being the respective year and n being the lifetime of the product system.

The lifetime of the product systems ‘AD’ and ‘AD + I’ was aligned to the economic lifetime (It) of biogas plants and was 20 years. The lifetime of the system ‘HTC + I’ was 15 years, the system ‘AD + H TC + I’ and ‘I’ were calculated for 30 years and ‘co-I’ for 35 years. A component was replaced, if the economic lifetime ended prior to the lifetime of the product system. If the lifetime of a component exceeded the lifetime of a product system, its residual value was credited for. Discounting is accounted for in both cases. Within cascaded treatment systems, the lifetime expenses of each subsystem were calculated and divided by the total energy output.

The investment costs and O + M costs were taken from literature data. They are presented in the Supplementary Information I – A.6. An individual distribution was allocated to the datasets, when varying values were found. The total uncertainty was determined via a Monte-Carlo simulation (1000 runs). Where needed, the costs were adjusted to the respective throughput by applying the six-tenth rule (Coulson et al., 1964):

\[
\text{cost}_{\text{st}} = \text{cost}_{\text{stlt}} \cdot \left( \frac{tp_{\text{st}}}{tp_{\text{lit}}} \right)^{0.6}
\]

## Page 6

with costs<sub>st</sub> being the required costs for the respective throughput in this study, cost<sub>lit</sub> being the costs as found in the literature, tp<sub>st</sub> being the required throughput and tp<sub>lit</sub> being the throughput given in the literature. While biogas plants, composting plants and HTC plants were scaled to the respective throughput, the yearly throughput of the lignite plant and waste incineration plant were fixed at 3.2 and 0.24 Mio t/a.

2.6. Substrate utilization

The exergy exploitation ratio (the amount of exergy, which can be generated from the respective substrate) is an important indicator for the performance of the systems, as both the economic and environmental assessment were outlined to the production of exergy. Eq. (3) was utilized to determine the exergy factor f<sub>EX</sub>. It was corrected for support fuel that was utilized in the foreground system.

\[
f_{EX} = \frac{Q_{th} \cdot \left(1 - \frac{(10 + 273.15)K}{(70 + 273.15)K}\right) + Q_{el}}{m_{sub} \cdot LHV_{dry} \cdot DM + Q_{support}}
\]

(3)

with f<sub>EX</sub> = exergy factor \([-]\), \(Q_{th}\) = exported thermal energy to district heating system [kW], \(Q_{el}\) = net electrical energy output from the system [kW], \(Q_{support}\) = amount of support fuel [kW], \(m_{sub}\) = mass flow of the substrate [kg/h], LHV<sub>dry</sub> = lower heating value of dry matter [kWh/kg], DM = dry matter content of fresh matter \([-]\).

3. Results and discussion

3.1. Substrate exploitation

Table 3 declares the exported energy, required support fuel and the respective exergy factors (f<sub>EX</sub>). With regards to the fU, also the amounts of treated waste and the additional exergy which needs to be provided in the systems are declared. For OFMSW, the largest exergy factor was given for 'HTC + I'. Product yields during HTC were 0.64 kg dry char/kg dry OFMSW and the respective char could be converted in lignite power plants at an efficiency of 38%. However, larger demands in support fuel were required for the HTC-process and the dryer. In 'AD + HTC + I', the exergy factor was only marginally lower, but simultaneously, heat from the CHP of the AD-process could be exploited. This reduced the amount of support fuel. Both 'AD + comp' and 'I' resulted in significantly lower exergy factors. In the system 'I' energy exploitation was compromised by a high moisture content of the substrate. In 'AD + comp' only \(\sim 45\%\) of the chemically bound energy was converted into biogas, while the digestate was not used for energy utilization. An energetic utilization of the digestate according to 'AD + I', increased the exergy factor by \(\sim 30\%\), but at the same time a support fuel was needed for pre-drying the digestate.

For food waste, two main aspects resulted in different outcomes in comparison to the treatment of OFMSW. Firstly, higher biogas yields were achieved for food waste in comparison to OFMSW. Thus, the substrate was more thoroughly exploited during AD (\(\sim 60\%\) of the chemically bound energy is converted to biogas) and the energy content in the digestate was reduced. Consequently, the meaningfulness of a secondary energy exploitation step from digestate was reduced. This is shown in the exergy factor of 'AD + I' and 'AD + HTC + I', which was only marginally higher in comparison to 'AD'. Secondly, the product yield during HTC was reduced in comparison to OFMSW and was on average only 0.52 kg char/kg dry food waste. Food waste is characterized by high shares of protein and chemically bound water and hardly contains shares of woody biomass. These aspects are known to reduce the product yield (Blöhse, 2017). It is however understood that the initial composition of food waste has a significant influence and char yields as high as 75% are reported for the referenced or even higher reaction intensities (Berge et al., 2015; Li et al., 2013; McGaughy and Toufiq Reza, 2018).

For waste wood the system 'co-I' led to a high exergy factor due to the high conversion of the LHV of wood into electricity. For 'I' similar amounts of energy are exported, but a larger part can be accounted to heat which is characterized by a low exergy factor. In the system 'HTC + I', \(\sim 30\%\) of the LHV of the substrate were transferred to the liquid and gaseous phase and were not available for energy exploitation. Additionally, support fuel was required to maintain the HTC-process and dryer.

3.2. Environmental analysis

3.2.1. Extraction of relevant impact categories

The eLCA revealed that the categories "climate change", "fossil depletion", "fine particular matter", "ozone formation", "terrestrial acidification" and "human toxicity" were the main drivers within

| Substrate | Scenario | Support fuel [kWh<sub>th</sub>/kg<sub>FM</sub>] | Exported net heat [kWh<sub>th</sub>/kg<sub>FM</sub>] | Exported net electricity [kWh<sub>el</sub>/kg<sub>FM</sub>] | Specific input<sup>b</sup> [kg/kWh<sub>EX</sub>] | Exergy factor [kWh<sub>EX</sub>/kWh<sub>input</sub>] | Add. exergy<sup>c</sup> [kWh/fU] |
|-----------|----------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| OFMSW    | I        | 0                                | 0.32                            | 0.11                            | 6.03                            | 0.11                            | 0.53                            |
|           | AD + comp| 0                                | 0.09                            | 0.16                            | 5.66                            | 0.11                            | 0.50                            |
|           | AD + I   | 0.19                            | 0.18                            | 0.23                            | 3.86                            | 0.15                            | 0.26                            |
|           | HTC + I  | 0.34                            | 0                                | 0.35                            | 2.85                            | 0.18                            | 0                              |
|           | AD + HTC + I| 0.07                            | 0                                | 0.28                            | 3.57                            | 0.17                            | 0.20                            |
| Food waste| I        | 0                                | 0.30                            | 0.09                            | 6.86                            | 0.09                            | 0.60                            |
|           | AD        | 0                                | 0.11                            | 0.28                            | 3.38                            | 0.20                            | 0.19                            |
|           | AD + I   | 0                                | 0.07                            | 0.30                            | 3.24                            | 0.21                            | 0.15                            |
|           | HTC + I  | 0.20                            | 0                                | 0.29                            | 3.41                            | 0.17                            | 0.19                            |
|           | AD + HTC + I| 0                                | 0.11                            | 0.34                            | 2.75                            | 0.24                            | 0                              |
| Wood waste| I        | 0                                | 1.08                            | 0.48                            | 1.49                            | 0.17                            | 0.54                            |
|           | co-I      | 0                                | 0                                | 1.47                            | 0.68                            | 0.37                            | 0                              |
|           | HTC + I  | 0.73                            | 0                                | 0.96                            | 1.04                            | 0.20                            | 0.34                            |

<sup>a</sup> Used in foreground system.  
<sup>b</sup> Amount of substrate which is required to satisfy the fU, bold number represent the amount of waste which is treated in each system per fU (different for each treated substrate).  
<sup>c</sup> Additional exergy provided by the German electricity mix to maintain the fU.

## Page 7

the environmental balance. The relevancy of these categories is derived from the weighting step of the impact categories (Supplementary Information II – B.3). Since weighting is strictly subjective the remaining impact categories were individually assessed. Although little relevancy was accounted to eutrophication during weighting, it was considered in more detail, as spreading of solid digestate was highly correlated to eutrophication.

Other impact categories were excluded from an in-depth analysis for the subsequent reasons. Freshwater and marine ecotoxicity were principally relevant but showed a strong conformity with the category human toxicity. Separate consideration would lead to a redundant evaluation. Mineral resource scarcity showed an overall little impact (maximum value \(\sim 2\text{E-3 Cu-Eq}\)) and stemmed mainly from the consumption of capital goods. Water consumption did not result from the foreground system (e.g., fresh water needed for the HTC-process), but almost exclusively from water degradation in the background system. Ionizing radiation originated exclusively from the background system.

3.2.2. Comparative and hotspot analysis

In Fig. 2 a comparative analysis is presented for the most relevant impact categories. The uncertainty range, derived from the Monte-Carlo simulation is shown as a notched box plot for all impact categories. The impacts of all other impact categories (given as base case values) are presented in the Supplementary Information II – B.3. To better comprehend how the environmental impacts were compiled, a hotspot analysis is presented in Fig. 3. The results were normalized in a way that the total burdens did not exceed 100%.

a. Substrate independent findings

Throughout all systems and impact categories, a high substrate utilization reduced the impacts associated with the generation of additional exergy, which was required to maintain the functional unit (Fig. 3). The grid mix for the additional electricity production has a significant impact on the results of the LCIA. An electricity mix with low relative environmental burdens would benefit treatment paths with a low substrate conversion rate into exergy and vice versa. A sensitivity analysis with regards to different grid mixes was however beyond the scope of this work.

Secondly, the (i) treatment of impurities (ii) waste collection and (iii) transport to or in between treatment plants resulted in a considerable base amount (Fig. 3). Similarly, the intermediate storage of biodegradable waste added to this base value, as \(\text{NH}_3\), \(\text{N}_2\text{O}\) (denitrification processes) and \(\text{CH}_4\) (anaerobic conditions within the substrate) were released during storage. One exception was the system 'I', where air from the intermediate storage (waste bunker) was utilized as combustion air and emissions were not directly released to the environment.

Equally applicable for all substrates were findings on cascaded treatment systems. Here two opposing effects were notable. Cascaded systems entailed longer process chains and thereof the consumption of additional resources. Additionally, the secondary conversion step was characterized by a reduced amount of additional energy exploitation, due to reduced fuel properties. This resulted in disproportionately higher environmental burdens in comparison to a mono-treatment. The main beneficial aspect of cascaded treatment systems was a synergetic heat utilization. High temperature heat, which was provided by CHP plants, could be exploited for driving the HTC-process or for pre-drying the substrate. In turn the external fossil heat demand was reduced and impacts in the categories fossil depletion and climate change declined (Fig. 2).

a. OFMSW

For OFMSW the results for the treatment paths are at first ambiguous. Initially the mono-treatment systems 'AD + comp' and 'I' were compared. 'AD + comp' showed an increased risk potential for human toxicity and eutrophication, which was by \(\sim 1\) order of magnitude larger than for 'I' (Fig. 2). Both impacts could be associated to digestate spreading on agricultural areas (Fig. 3).

Eutrophication could be traced back to the emissions of phosphorous to the soil (freshwater eutrophication) and the emission of nitrate to the ground water (marine eutrophication). Whether eutrophication plays a significant role, is depended on the degree of fertilization. Runoff of nitrate and phosphate come mainly into effect, when the nutrient demand of plants and the given nutrient supply are imbalanced. Human toxicity stemmed from heavy metals, which were applied to the soil via the digestate. Concentrations are however below thresholds that would cause either environmental or human damage (Tóth et al., 2016). These results were therefore excluded from further interpretations, as they reflect an erroneous result caused by the linearity of LCA models.

In 'I' human toxicity was decreased as larger parts of heavy metals were retained in the realm of the flue gas treatment. Both the combustion process and the subsequent landfilling of the material lead to a limited transfer of heavy metals to the environment.

Throughout the categories climate change, acidification and particulate matter similar impacts could be determined for 'AD + comp' and 'I'. For ozone formation 'AD + comp' showed decreased impacts, as fewer NOx emissions were released during the combustion of biogas in comparison to the incineration of OFMSW. Another exception is the category fossil depletion (Fig. 2). The return of nutrients to the nutrient cycle led to environmental credits in the system 'AD + comp'. It could compensate the fossil depletion potential that resulted from the consumption of ancillary goods and transportation (Fig. 3). At the same time, the return of nutrients was however associated by increased environmental burdens. The emissions of \(\text{CH}_4\), \(\text{NH}_3\) and \(\text{N}_2\text{O}\) in the realm of composting and digestate spreading were main drivers of climate change and acidification (Fig. 3).

Given the high burdens resulting from the management of digestate in 'AD + comp', an alternative post-treatment path appears worthwhile. Pre-drying and incineration of digestate ('AD + I') did hereby not lead to a reduction of the environmental burdens (Fig. 2). The burdens associated with the energy provision for drying (Fig. 3) in comparison to the limited additional exergy output led to a detrimental cost-benefit ratio (Table 3). 'AD + HI C + I' reflected a more promising approach. Despite an excessive treatment step for the process water and higher transportation distances, the environmental impacts of 'AD + HTC + I' were similar or lower in comparison to 'AD + I' (Fig. 2). This arose primarily from an overall lower external heat demand in comparison to the drying step and a higher energy output in the system 'AD + HTC + I'.

The cascaded system 'AD + HTC + I' could also outcompete the linear system 'HTC + I'. Both the GWP and fossil depletion potential were reduced significantly (Fig. 2). In 'AD + HTC + I', high temperature heat from the combustion of biogas could be utilized to fuel the HTC process and thus the external heat demand could be reduced.

b. Food waste

In comparison to OFMSW, the anaerobic digestion of food waste ('AD') was characterized by a lower GWP and fossil depletion potential. The main reasons included higher shares of nutrients (N, P, K) in food waste and the increased biomethane production rate. The increased amount of nitrogen in the substrate showed however mainly negative aspects. The emissions of \(\text{NH}_3\), \(\text{N}_2\text{O}\) and

## Page 8

nitrate increased significantly throughout the system. This affected the categories fine particulate matter, acidification, global warming and eutrophication negatively (Fig. 2).

A higher nitrogen content also compromised the system 'I', as N₂O and NOₓ emissions increased. In 'I' ~1% of fuel-N was emitted as N₂O, mainly due to a formation during the DeNox stage. Similarly, more NOₓ emissions were released during the

## Page 9

incineration of food waste (420 mg/kg) in comparison to OFMSW (290 mg/kg).

The direct comparison between 'AD' and 'I' showed lower impacts for 'AD' in the categories climate change, fossil depletion and ozone formation and similar impacts for particulate matter formation. Analogous to OFMSW, a high eutrophication potential in 'AD' stemmed from the spreading of digestate. With regards to the acidification potential, an increased potential was observed.

## Page 10

for 'AD'. The uncontrolled release of \(\text{NH}_3\) during the spreading of digestate was the main driver.

The cascaded systems 'AD + I' and 'AD + HTC + I', showed a promising setup. The heat which was co-produced during the biogas combustion was sufficient to either pre-dry the substrate in 'AD + I' or fuel the HTC-process and dryer in 'AD + HTC + I'. Regardless, 'AD + I' resulted in higher impacts in climate change, fossil depletion and ozone formation potential and similar impacts for particulate matter formation (Fig. 2) in comparison to 'AD'. 'AD + I' showed only a slight increase in the exergy factor in comparison to 'AD', the cost-benefit ratio was imbalanced. Additional ancillary goods, capital goods and transportation efforts could not be compensated by the marginally additional energy output. 'AD + HTC + I' on the contrary showed similar LCIA results as 'AD' throughout, due to an increased energy output.

Lastly, 'HTC + I' was characterized by the highest impact in fossil depletion. Given the lack of an onsite heat source, the heat demand of the HTC plant and the adjacent infrastructure was satisfied by natural gas. This in turn entailed an increased GWP. In comparison to direct incineration ('I'), higher impacts in the category particulate matter formation, ozone formation and terrestrial acidification were found. As both the HTC-char and the process water were incinerated, the \(\text{NO}_x\) emissions were not reduced in comparison to 'I'. Additional \(\text{NO}_x\) and \(\text{SO}_x\) emissions stemmed from the combustion of support fuel and the ancillary goods which were required for the HTC process and dryer.

c. Waste wood

For waste wood the hydrothermally carbonized product was characterized by an LHV, which was \(\sim 15\%\) higher in comparison to the raw substrate. However larger shares of wood were transferred to the liquid and gaseous phase and evaded an energetic utilization. In comparison to co-I, benefits in 'HTC + I' only resulted from a lower transportation effort, as less mass with a higher energy density was transported to the lignite power plant. In other respects, the HTC process and its downstream processes required excessive amounts of support fuel and entailed an infrastructure, which resulted in increased environmental burdens (Fig. 2). Throughout all impact categories the HTC of wood could initially not be considered as an environmental positive alternative and direct incineration was considered preferable. In the realm of a sensitivity analysis, the water content of wood was altered and showed that the combustion of wood waste was still preferable at increased water contents (Fig. 2).

3.2.3. Final ranking

To arrive at a conclusion the individual analysis was complemented by weighted results according to the ReCiPe Endpoint (H). The individual categories were aggregated for the categories (i) damage to human health, (ii) damage to ecosystem diversity and (iii) damage to resource availability. The results are presented in Fig. 4.

a. OFMSW

Based on both the individual analysis (Fig. 2 and Fig. 3) and the weighted results (Fig. 4), the treatment path 'AD + comp' may be ranked as preferential option. A short, linear treatment path keeps ancillary and capital goods to a minimum. Both an autarkic operation and the return of nutrients led to an advantageous setup. It is however vital that digestate is spread in a needs-oriented manner to diminish the discharge of nitrate and phosphorous to water bodies. Agricultural areas in Germany are partly characterized by over-fertilization and additional application of digestate would lead to high runoff rates and increased eutrophication. Limitations of eLCA include that impacts cannot be modelled according to regional circumstances. In this context another shortcoming of eLCA results from plastic emissions. During 'AD + comp' impurities may not be removed comprehensively and macro and micro plastic pieces are eventually transferred to the environment. These emissions are not yet covered in eLCA.

Given that spreading of digestate does not present a viable solution, because the need for a fertilizer is not given, a thermochemical treatment approach should be chosen. With the exception of fossil depletion, direct incineration ('I'), showed similar environmental impacts as 'AD + comp' and may be considered an acceptable alternative. The system 'AD + I' and 'HTC + I' showed higher impacts in comparison to the linear systems 'I' and 'AD + comp' and were therefore not considered viable. The main disadvantage resulted from the demand in external energy. In 'AD + HTC + I', the environmental balance was improved, as external energy could partly be covered by the upstream heat production from biogas. Conclusively, the following ranking is proposed: 'AD + comp'>I' > 'AD + HTC + I' and 'AD + I'>HTC + I'. The decisive advantage of the system 'AD + comp' was its recovery of nutrients and autarkic operation, which led to a reduced impact in the category fossil depletion.

b. Food waste

Like OFMSW, the system 'AD' was found to result in the overall fewest impacts. The cascaded systems 'AD + I' and 'AD + HTC + I' were identified as the second-best options. In comparison to OFMSW, a support fuel for both systems was not necessary, as the combustion of biogas in a CHP plant provided sufficient high-temperature heat. 'I' was little preferable due to high \(\text{N}_2\text{O}\) and \(\text{NO}_x\) emissions and a low energy exploitation rate. Equally, the system 'HTC + I' was little suitable for the treatment of food waste, as larger shares of the organic matter were transferred to the liquid phase. This was accompanied by a lower amount of energy which was transferred to the hydrochar, a higher specific energy demand for the HTC process and an increased burden resulting from the process water post-treatment. The final ranking was 'AD'>'AD + H TC + I' and 'AD + I'>I'>HTC + I'.

c. Waste wood

HTC of waste wood did not result in advantages and could not be considered as a promising treatment path. Not even for very high water contents, HTC + I became competitive and direct combustion was preferential. Higher conversion efficiencies, as found in lignite power plants in comparison to waste incinerators could reduce the overall environmental impact. Within the given boundary conditions, incineration in a municipal incinerator resulted in marginally higher environmental burdens. 'co-I'>I'>HTC + I' is proposed as final ranking.

3.3. Economic assessment

The results of the LCOE are presented in Fig. 5 as violin plots that show the respective distribution curves. In Supplementary Information I – A.6, the lifetime costs for the main components are contrasted against the exergy which was respectively produced.

3.3.1. OFMSW

For OFMSW, 'I' showed the highest LCOE for the waste treatment. The mass specific expenses were higher than those of biogas plants or HTC plants, while the energy output was limited. As separate waste collection was not required the expenses for waste collection decreased. For 'AD + comp', the opposite effects were true.

## Page 11

and the system showed similar LCOE than 'I'. The system 'AD + I' achieved a similar economic performance as 'AD + comp'. The energy output was higher in 'AD + I', but this benefit was opposed by (i) an additional transportation step to the incineration unit, (ii) missing revenues for fertilizer and (iii) higher expenses of the incineration unit comparison to the composting unit. The systems 'HTC + I' and 'AD + HTC + I' led to the lowest LCOE. While HTC plants and downstream post-treatment steps were characterized by higher lifetime expenses than biogas plants, the increased exergy output lead to similar treatment costs. Additionally, the expenses for waste collection were accordingly reduced which led to an overall preferential setup. Bearing in mind that the industrial implementation of HTC is hardly present, the actual costs are yet to be validated. Considering, however that many components of the HTC-process and its infrastructures (e.g. heat exchangers, continuously stirred reactors, pelletizers etc.) are state-of-the-art, little deviation from the presented values is expected.

3.3.2. Food waste

For food waste the divergence between 'AD' and 'I' was more pronounced. The incineration process became more costly, due to a reduced exergy output. At the same time, the system 'AD', showed an increased energy output and slightly higher revenues for digestate application. Additionally, burdens for composting were omitted. The incineration of digestate according to 'AD + I' showed slightly higher LCOE than 'AD', as the cost-benefit ratio between increased exergy yields and additional burdens for the incineration process was disadvantageous. The system 'HTC + I' did not show economic benefits. This is mainly because (i) two treatment systems were required, (ii) external heat had to be supplied and (iii) longer transportation distances had to be paid for. In 'AD + HTC + I' the balance was improved in comparison to 'HTC + I'. Sufficient heat could be produced onsite and compared to 'AD' a higher energy yield could be achieved. Detrimental were the requirement for three different treatment systems and the required infrastructure. Additionally, the throughput of the HTC-plant was comparably low (-1300 t DM/a) and economies of scale became visible, which resulted in higher specific treatment costs.

3.3.3. Waste wood

Due to a higher exergetic efficiency, the co-incineration of waste wood in lignite power plants showed lower treatment costs than the incineration in a lignite power plant. Despite the much higher exergy output in the system 'co-I', expenses for transportation became a crucial cost factor. In the base case the system 'HTC + I' was not characterized by beneficial economic aspects. Only for water contents of 75 wt-%, 'HTC + I' became an economic alternative for direct incineration.

4. Limitations

In contrast to a case study, a high degree of generality was aimed for in this research. The implementation of uncertainties aided in the enhancement of the robustness of the model, but regional specifics could not be covered. This may include the specific waste composition, the transportation distances or the integrability of district heating networks. A major shortcoming of this study is the lack of empirical values for the industrial application of HTC plants. Solid product yields could only be derived from lab-scaled experiments, the respective heat demands had to be modelled and the transfer of material to the liquid phase, which is crucial for the modelling of the process water treatment was calculated by difference. In this context, the treatment path for the process water treatment may be improved. While the functionality of the implemented setup is given (Stark and Maas, 2012), reten-

## Page 12

tate with a high water content is combusted, which led to respectively high environmental burdens. Lastly, it may be argued that the environmental burdens of the HTC process can be reduced, with respect to the operation mode. The application of lower reaction intensities (lower temperatures and residence times) would (i) reduce the thermal energy demand, (ii) increase the solid product yield and - despite a lower energy density of the product - the hydrochar energy yield (Heidari et al., 2019; Reza et al., 2016; Sermyagina et al., 2015) Finally, the transfer of material to the liquid phase is potentially diminished (Lucian et al., 2018; Parmar and Ross, 2019; Suwelack et al., 2016) and the effort of the process water treatment would be reduced. Lower temperatures may however restrict relevant reaction mechanisms (Funke and Ziegler, 2010; Ischia and Fiori, 2020) associated with the degradation of complex macromolecules. They would reduce the char properties and additionally as shown in Blöhse (2017) the dewaterability of the HTC-char, as hydrophobic properties are compromised. The aspect of dewaterability may be considered as one of the most important aspects of HTC as it reduces energy intensive drying. When optimizing the HTC-process the trade-off between higher heat demands for the HTC-process and the additional drying effort must be carefully evaluated. Under the instated reaction intensities it is deemed that mechanical dewatering >50% w.c. will be achieved for the substrates (Hitzl et al., 2015; Ramke and Blöhse, 2010; Stemann et al., 2013). An increase in reaction intensities would otherwise not increase the heat demand dramatically (<10% per 20 K, <1% for doubling the residence time (Stobernack et al., 2020)). The choice in the residence time must however be carefully evaluated against economic implications, as longer residence times would increase the reactor sizes.

Constraints of this study also arise from methodological choices that had to be made during the modelling phase. The choice in the fU and the allocation procedure are known to alter the results. The allocation by means of exergy was found to be the “golden mean” for energy allocation (Rehl et al., 2012), but the provision of external exergy by the German electricity mix introduces a strong temporal dependency.

4.1. Implicit recommendations

For OFMSW, the presented results support the current treatment situation for organic waste streams in Germany. Anaerobic digestion with downstream composting is state-of-the art and is increasingly practiced. Currently, existing composting plants are extended by an anaerobic digestion stage. This effort is worthwhile from an environmental point of view, as any activities connected to the anaerobic digestion result in comparably low additional environmental impacts. Furthermore, the recovery of nutrients is not impaired and energy may be exported, which reduces the environmental impacts. In comparison to OFMSW, the anaerobic digestion of food waste resulted in lower economic and environmental burdens. This is mainly the result of higher biomethane yields and thus a higher energy output. Since the preferred treatment paths

## Page 13

for both OFMSW and food waste are identical, a separate waste collection of food waste would not lead to advantages.

Provided, that a local market for organic fertilizer is not given, an alternate treatment path should be chosen. The incineration of digestate ('AD + I') is hereby a little promising option. For both substrates, the implementation of an HTC step proofed to be an interesting alternative. In this context, a cascaded treatment in the realm of 'AD + HTC + I' is preferable, so that the demand in support fuel can be minimized. The economic costs are similar or even decreased in comparison to the systems 'AD + comp' or 'AD'. Especially, if proximity to a lignite power plant is provided, this treatment path becomes attractive. Direct incineration ('I') represents a reasonable solution for OFMSW, but is not recommended for food waste. This also implies that deterring food waste from mass burning is more meaningful than it is for OFMSW.

For waste wood, the implementation of an HTC step could only reduce economic expenses for wood with a high moisture content (75- wt%), while the environmental burdens were still elevated. Direct incineration in a lignite power plant or a waste incinerator is recommended.

5. Conclusion

An economic and environmental assessment on waste treatment options for different organic substrates was performed. The conversion technologies incineration, anaerobic digestion and HTC were applied to the substrates OFMSW, food waste and waste wood. While considering the given limitations, it was found that anaerobic digestion represented the preferential treatment path for OFMSW and food waste, if eutrophication was not compromised. For waste wood direct incineration in a waste incinerator or in a lignite power plant are recommended, even at increased water contents. The recommended options are also characterized by the overall lowest monetary expenses and environmental burdens. The implementation of an HTC step may appear worthwhile for OFMSW and food waste under certain circumstances. Most importantly heat must be provided by a non-fossil resource, which can be achieved if anaerobic digestion is coupled with the HTC process.

Declaration of Competing Interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This scientific work was carried out at: metabolon, a joint venture of TH Köln and BAV.

The project is financially supported by the European Commission and the European Regional Development Fund (ERDF) under the slogan "Investing in our future".

Appendix A. Supplementary material

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2021.05.019.

References

Andersen, J.K., Boldrin, A., Christensen, T.H., Scheutz, C., 2011. Mass balances and life cycle inventory of home composting of organic waste. Waste Manage. (New York, N.Y.) 31 (9-10), 1934-1942. https://doi.org/10.1016/j.wasman.2011.05.004.

Funke, A., Ziegler, F., 2010. Hydrothermal carbonization of biomass: A summary and discussion of chemical mechanisms for process engineering. Biofuels. Bioprod. Bioref. 4 (2), 160-177. https://doi.org/10.1002/bbw.v4:210.1002/bbb.198.

Bank, M., 2007. Basiswissen Umwelttechnik: Wasser, Luft, Abfall, Lärm und Umweltrecht. Vogel Buchverlag, Würzburg, p. 1772.

Banks, C., Heaven, S., Zhang, Y., Baier, U., 2018. Food waste digestion: anaerobic digestion of food waste for a circular economy. BDEW, VKU, GEODE, 2018. Leitfaden. Abwicklung von Standardlastprofilen Gas, Berlin.

Benavente, V., Fullana, A., Berge, N.D., 2017. Life cycle analysis of hydrothermal carbonization of olive mill waste: Comparison with current management approaches. J. Cleaner Prod. 142, 2637-2648. https://doi.org/10.1016/j.jclepro.2016.11.013.

Berge, N.D., Li, L., Flora, J.R.V., Ro, K.S., 2015. Assessing the environmental impact of energy production from hydrocarbon generated via hydrothermal carbonization of food wastes. Waste Manage. (New York N.Y.) 43, 203-217. https://doi.org/10.1016/j.wasman.2015.04.029.

Blöhse, D., 2017. Hydrothermal Karbonisierung: Nutzen dieser Konversionstechnik für die optimierte Entsorgung feuchter Massenreststoffe. Dissertation, Essen.

Blöhse, D., Echterhof, T., Eichenauer, S., Heger, S., Kammann, C., Kruse, A., Quicker, P., Schulten, M.-A., Weber, K., 2017. Biokohle: Herstellung, Eigenschaften und Verwendung von Biomassekarbonisaten. Springer Fachmedien Wiesbaden, Wiesbaden, 458 pp.

Bräutigam, K.-R., Jörissen, J., Priefer, C., 2014. The extent of food waste generation across EU-27: different calculation methods and the reliability of their results. Waste Manage. Res.: J. Int. Solid Wastes Public Cleansing Association, ISWA 32 (8), 683-694. https://doi.org/10.1177/0734242X14545374.

Chiew, Y.L., Spångberg, J., Baky, A., Hansson, P.-A., Jönsson, H., 2015. Environmental impact of recycling digested food waste as a fertilizer in agriculture—A case study. Resour. Conserv. Recycl. 95, 1-14. https://doi.org/10.1016/j.resconrec.2014.11.015.

Ciroth, A., Muller, S., Weidema, B., Lesage, P., 2016. Empirically based uncertainty factors for the pedigree matrix in ecoinvent. Int. J. Life Cycle Assess 21 (9), 1338-1348. https://doi.org/10.1007/s11367-013-0670-5.

Coulson, J.M., Richardson, J.F., Backhurst, J.R., Harker, J.H., 1964. Chemical Engineering: Fluid flow, heat transfer and mass transfer. Pergamon Press.

Cucurachi, S., van der Giesen, C., Guinée, J., 2018. Ex-ante LCA of Emerging Technologies. Procedia CIRP 69, 463-468. https://doi.org/10.1016/j.procir.2017.11.005.

Dötsch, C., Taschenberger, J., Schönberg, I., 1998. Leitfaden Nahwärme, UMSICHT-Schriftenreihe, Band 6, 162. Fraunhofer Institut, Oberhausen.

ECN.TNO, 2020. Phyllis2 Database: Database for biomass and waste. European Union, 2008. Directive 2008/98/EC of the European Parliament and of the Council of 19 November 2008 on waste and repealing certain Directives". Off J Eur Union 51, 3-30.

Flamme, S., Hanewinkel, J., Quicker, P., Weber, K., 2018. Energieerzeugung aus Abfällen: Stand und Potenziale in Deutschland bis 2030. 51/2018, Dessau-Roßlau. http://www.umweltbundesamt.de/publikationen (accessed 8 July 2019).

Fritsche, U., 2004. Stromstoffanalyse zur nachhaltigen energetischen Nutzung von Biomasse. Öko-Institut, Freiburg, Darmstadt, Berlin, p. 262.

Gras, B., 2002. Schadstoffe in Altholz, Hamburg. https://www.hamburg.de/contentblob/112268/8c1ed8fd9a46c645abbb8f4499a9998f/data/schadstoffe-altholz-2002.pdf;jsessionid=9BA4FA84B4A03BC4ACD33B16DCOD85F9.liveWorker2 (accessed 6 April 2020).

GreenDelta, 2020. openLCA. Berlin, Berlin.

Heidari, M., Dutta, A., Acharya, B., Mahmud, S., 2019. A review of the current knowledge and challenges of hydrothermal carbonization for biomass conversion. J. Energy Inst. 92 (6), 1779-1799. https://doi.org/10.1016/j.joei.2018.12.003.

Heijungs, R., Huijbregts, M.A., Schryver, A. de, Struijs, J., van Zelm, R., 2009. ReCiPe 2008, A life cycle impact assessment method which comprises harmonised category indicators at the midpoint and the endpoint level. Report 1: Characterisation, first edition. RIVM Report.

Hitzl, M., Corma, A., Pomares, F., Renz, M., 2015. The

## Page 14

Table 1: Summary of the study's findings on the impact of different interventions on the incidence of COVID-19 in the United States.

