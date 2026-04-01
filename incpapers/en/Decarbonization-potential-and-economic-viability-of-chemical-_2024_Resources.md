## Page 1

Decarbonization potential and economic viability of chemical recycling for China's transformation towards carbon neutrality: Case analysis of global warming potential and costs of municipal solid waste gasification for methanol production

Raoul Voss\textsuperscript{a,b, *}, Roh Pin Lee\textsuperscript{c}, Florian Keller\textsuperscript{b}, Qiuliang Huang\textsuperscript{b}, Magnus Fröhling\textsuperscript{a}

\textsuperscript{a} Professorship for Circular Economy, Technical University of Munich (TUM), Straubing, Germany
\textsuperscript{b} Institute of Energy Process Engineering and Chemical Engineering, Technische Universität Bergakademie Freiberg (TUBAF), Freiberg, Germany
\textsuperscript{c} Professorship for Decarbonization & Transformation of the Industry, Brandenburg University of Technology Cottbus-Senftenberg (BTU Cottbus-Senftenberg), Cottbus, Germany

ABSTRACT

The waste and chemical sectors contribute significantly to China's carbon footprint. Linking these sectors via chemical recycling could contribute to achieving China's goal to decarbonize via defossilization. This study comparatively evaluates the decarbonization and economic potential of gasification-based chemical recycling of municipal solid waste against conventional waste treatment (i.e., landfilling and waste incineration). Results from Life Cycle Assessment (LCA) and Techno-Economic Analysis (TEA) indicate that not only does waste gasification exhibit higher global warming reduction potential than conventional treatment (e.g., -70 kg CO2-eq. per tonne of waste compared to currently expanding waste incineration), but this potential will also increase as China's energy mix becomes increasingly renewable (i.e., -320 kg CO2-eq). However, this decarbonization potential will also be associated with higher plant investments (+50 %) and a lower net present value (-20 %). Insights from this study enrich the Chinese discourse on sustainable waste management practices across scientific, regulatory, and industrial dimensions.

1. Introduction

China – as the global manufacturing powerhouse with 30 % of global manufacturing output and the world's largest population at over 1.4 billion people – is the world's largest CO\textsubscript{2} emitter (Richter, 2021; Roser et al., 2013). In 2021, about 11.5 billion metric tonnes CO\textsubscript{2} were emitted by China, accounting for about 30 % of global CO\textsubscript{2} emissions (Statista, 2023a, 2023b). To combat climate change and transform its economic structure towards sustainable development, China has thus set dual carbon goals to peak CO\textsubscript{2} emissions by 2030 and achieve carbon neutrality by 2060 (Dong et al., 2021).

Decarbonization can be defined as decreasing CO\textsubscript{2} emission intensity in a trend and represents a cornerstone of current Chinese sustainability strategies and strategies to implement a circular economy (Bleischwitz et al., 2022; Chen et al., 2023; Sun, 2005). A key sector of focus for decarbonization in China is the chemical industry – an important pillar of the Chinese economy which is dependent on fossil raw materials (Peng et al., 2023). As the world's largest chemical producer (Forward Industry Research Institute, 2019), China's chemical industry emitted approximately 550 Megatonnes (Mt) CO\textsubscript{2} – about 5 % of the country's

\textsuperscript{a} Abbreviations: CHP, Combined heat and power; CR, Chemical recycling; DPP, Dynamic payback period; GHG, Greenhouse gas; GWP, Global warming potential; LCA, Life Cycle Assessment; LCCA, Levelized cost of carbon abatement; MBT, Mechanical-biological treatment; MPS, Mechanical-physical stabilization; MSW, Municipal solid waste; MSWI, Municipal solid waste incinerator; Mt, Megatonne; NPV, Net present value; RDF, Refuse-derived fuel; TCI, Total capital investment; TEA, Techno-Economic Analysis; TRL, Technology readiness level; WtE, Waste-to-Energy.

\textsuperscript{b} Corresponding author.
E-mail address: raoul.voss@tum.de (R. Voss).

https://doi.org/10.1016/j.resconrec.2024.107613
Received 18 October 2023; Received in revised form 4 March 2024; Accepted 3 April 2024
Available online 26 April 2024
0921-3449/© 2024 The Author(s). Published by Elsevier B.V. This is an open access article under the CC BY-NC license (http://creativecommons.org/licenses/by-nc/4.0/).

## Page 2

CO₂ emissions – in 2020 (163 Research Bereau, 2021). While facing increasing pressure to decarbonize via defossilization (i.e., reduce CO₂ emissions via reducing fossil inputs for production), it faces significant challenges in reducing its carbon footprint and implementing the necessary transition from fossil to renewable carbon carriers in its resource base. Under current trends and policy directions, it is projected that China’s chemical sector will miss the 2030 peak carbon target and only achieve it in 2035 (Guanghua School of Management, 2021).

Another important anthropogenic source of greenhouse gas (GHG) emissions in China is the waste sector. Total GHG emissions from this sector more than tripled from less than 55.38 Mt in 2006 to 178.06 Mt in 2019, with landfills accounting for the majority of the emissions. Furthermore, as China transits from landfilling towards incineration of municipal solid waste (MSW), a growing contribution of waste incineration to the sector’s GHG emissions – from only 7.8% in 2006 to 22.4% in 2019 – is also observed (Bian et al., 2022). With waste incineration being strongly encouraged by the Chinese government (Ministry of Housing and Urban-Rural Development, 2022; Yu, 2022), a further increase in this sector’s contribution to China’s carbon footprint is therefore anticipated in the coming years.

In view of the key roles played by both the chemical and waste sectors in China and their significant contributions to the country’s carbon footprint, their decarbonization thus plays a key role in China’s transformation towards carbon neutrality. One potential sustainability transformation route is through their coupling via chemical recycling (CR) such that waste is used as an alternative feedstock for chemical production (Lee et al., 2020, 2021). As further elaborated in Voss et al. (2023), the term CR encompasses recycling technologies that go beyond the mere melting of materials (i.e., conventional mechanical recycling techniques) by following chemical process principles of solvent-based purification, depolymerization, liquefaction, or gasification. Corresponding technologies differ in their products at different molecular decomposition levels, but also in their robustness towards feedstock heterogeneity and impurities (Voss et al., 2023). Specifically, using gasification-based CR (i.e., waste gasification), highly heterogeneous carbon-containing waste materials can be converted under high-temperature and high-pressure conditions into synthesis gas – composed mainly of carbon monoxide (CO) and hydrogen (H₂) – for subsequent chemical production (Lee et al., 2020). Through waste gasification, China’s waste sector could transform from merely disposing MSW as heterogeneous carbon-containing waste through landfilling and incineration to becoming a provider of secondary carbon resources for chemical production. At the same time, the chemical sector will become a value generator from domestic waste instead of from (imported) fossil resources (i.e., oil, natural gas, and coal).

Waste gasification has been identified in extant literature as having the potential to reduce the carbon footprint of chemical and waste sectors in diverse economies (Jenseit et al., 2003; Keller et al., 2022c; Rolfe et al., 2022; Voss et al., 2021, 2022a; R 2022b). With China’s significant capacity and associated experiences and expertise in gasification-based coal-to-chemicals production (Lee et al., 2020, 2021), gasification-based CR thus represents an opportunity to defossilize these carbon-intensive sectors. However, to date, China has focused on transforming its waste sector from landfilling towards incineration. The decarbonization potential of using waste as an alternative feedstock for chemical production is so far neglected. To address this gap, this article aims to (1) comparatively evaluate the environmental impacts of gasification-based CR against conventional waste treatment routes, and (2) identify the costs which would be associated with its implementation.

The investigation utilizes a case analysis approach and focuses on the treatment of MSW in China. Using Life Cycle Assessment (LCA) and Techno-Economic Analysis (TEA), the global warming potentials (GWP) and costs which are associated with four MSW treatment routes are quantified and analyzed:

Conventional treatment routes

(1) Landfilling of MSW
(2) MSW incineration for electricity production

CR treatment routes

(1) Pretreatment of MSW (using mechanical-physical treatment) with gasification and synthesis for methanol production
(2) Pretreatment of MSW (using mechanical-biological treatment) with biogas utilization for electricity production as well as gasification and synthesis for methanol production

Following this, specific details on the geographical context of this research are provided, encompassing comprehensive information on the infrastructure, organization, and regulation of MSW treatment in China. This aids in contextualizing the study results and assessing their transferability to other research contexts, including different waste treatment systems in other countries.

2. Research context

2.1. China’s chemical sector

Scarcity of domestic oil and gas reserves coupled with an abundance of coal resources has resulted in a significant role of coal chemistry in China’s chemical production (Li and Hu, 2017). While this contributed to raw material supply security for China’s chemical sector and cushioned it from fluctuating oil and gas prices on the global market, coal-based chemical production is also associated with a significant carbon footprint.

Take for instance methanol, one of the most commonly produced chemicals in the world. While this chemical is generally produced from natural gas (Blumberg et al., 2019), 76% of China’s methanol are produced via gasification of coal and coke (McKinsey and Company, 2023). The high carbon intensity of coal and coke thus resulted in a much higher carbon footprint for China’s chemical sector compared to others. Specifically, producing 1 tonne of methanol from natural gas generates between 0.7 to 0.9 tonnes of CO₂. Up to two to three times more CO₂ (between 1.8 to 2.1 tonnes) is generated when it is produced from coal/coke (Li et al., 2018a, 2018b; McKinsey and Company, 2023; Wang et al., 2022).

Over 600 Mt CO₂ were estimated to be emitted by China’s coal chemical industry in 2015 (Zhang et al., 2019). Not only is this higher than the annual carbon footprint of nations such as Brazil (528 Mt), Canada (587 Mt), Indonesia (513 Mt), and the United Kingdom (419 Mt), it also accounted for about 75% of CO₂ emissions from Europe’s manufacturing power house Germany (788 Mt) (Crippa, 2022). In 2020, under the assumption of a modern coal chemical industry, CO₂ emissions from China’s coal chemistry industry have decreased but remained high at almost 420 Mt (Zhang et al., 2019), accounting for about 75% of the carbon emissions from China’s chemical industry (163 Research Bereau, 2021). The decarbonization of China’s (coal-intensive) chemical sector is thus an integral building block to enable the country’s transformation towards carbon neutrality.

2.2. China’s waste sector

China is the world’s largest waste producer (Greenpeace, 2021). Annual MSW production nearly doubled from 136 Mt in 2002 to 249 Mt

## Page 3

in 2021 (National Bureau of Statistics of China, 2023). Faced with growing waste quantities, policy-makers have increasingly shifted their focus from landfilling to waste incineration (see Appendix, Figure A.1).

Incineration is considered to have a dual emission abatement effect (China Environment News, 2022). First, in replacing landfilling, it reduces the generation of landfill gas which is composed of roughly 50% methane and 50% CO₂, thus reducing direct CO₂-eq. emissions significantly (United States Environmental Protection Agency, 2023). Second, power generation via waste incineration (i.e., Waste-to-Energy/WtE) decreases the necessity of combusting fossil resources for electricity production and thus reduces associated emissions.

However, the role of waste incineration as a GHG emission sink in China has been questioned (Li, 2022; Wang et al., 2015; Woon and Lo, 2013). One key reason being – due to the high moisture of China’s MSW arising from its high organic content (e.g., 60%) (Nelles, 2017) – the lower energy efficiency of the country’s WtE plants at 320 to 390 kWh/t compared to overseas counterparts (e.g., Europe at 410 to 820 kWh/t) (Wang et al., 2015). Additionally, while incineration is widely believed to generate less GHG emissions than landfilling (Long et al., 2022; Zhao et al., 2022), opposite findings have also been reported. Wang et al. (2015) – from their analysis of two WtE options namely incineration with energy recovery vs. landfill with landfill gas utilization for a typical northern city (Tianjin) and a southern city (Xiamen) in China – observed that incineration is preferable in northern cities while landfill gas utilization is more feasible in southern cities where higher temperatures and humid climates could facilitate faster degradation of organic waste. These suggest that whether waste incineration serves as an emission sink is highly situational and depends on various factors ranging from heating value of waste, climate condition, composition to available equipment and downstream utilization.

In view of the significant emissions associated with both landfilling and waste incineration (Lee et al., 2020), Lee et al. (2021) have highlighted the potential contribution of another waste management option – namely CR in the form of waste gasification – to China’s transition towards carbon neutrality and zero waste. Waste gasification facilitates the binding of carbon in waste in chemical products rather than their emission as CO₂ into the atmosphere upon incineration (Lee et al., 2018). A first project to explore the technical feasibility of waste gasification has been initiated in China. In 2021, a collaboration between Lunan Chemical and SEDIN Engineering Co., Ltd was announced for the construction of a pilot plant for domestic MSW gasification with a capacity of 10,000 tonnes per year (SEDIN company, 2021). Goal is the construction of an industrial demonstration plant for syngas (hydrogen) production from MSW in five years (Ding et al., 2022). Despite this pioneering development, the potential contribution of waste gasification to the decarbonization of China’s waste and chemical sectors as well as the economic viability of this transformation route remains unquantified.

3. Material and methods

To investigate the decarbonization potential of waste gasification for China’s carbon-intensive sectors and associated costs, LCA and TEA based on the ISO standards 14040/14044 (DIN 2006, 2009) and additional guidelines (Buchner et al., 2018; Keller et al., 2022b; Voss et al., 2023) are employed. This study comparatively evaluates two conventional waste treatment routes (i.e., landfilling and waste incineration) and two CR routes (i.e., waste gasification for methanol production after mechanical-physical stabilization and after mechanical-biological treatment).

3.1. Goal and scope definition

3.1.1. Study aims, intended audience, functional unit, geographical scope and temporal scope

The study aims to provide information to support decision-making regarding investments, further R&D activities, and process optimizations for different waste treatment options, with the intended audience being primarily industry representatives, political representatives, and academics. Investments into four MSW treatment facilities – with commissioning in 2025 – are evaluated (see Fig. 1). Treatment of one tonne of wet MSW is defined as functional unit for the LCA (further characterized in Section 3.2.1.). Geographical assessment scope is China, with inventory data presented in Section 3.2. Temporal scope is set for the time period until 2030 as assumptions for waste composition and technological efficiencies are based on current knowledge (Montejo et al., 2013).

3.1.2. Technology characterization

A technology characterization comprising detailed process descriptions and classification of technology readiness levels (TRL). This classification supports the characterization of a technology, including the required development work for actual industrial application. Moreover, it has implications for performing and interpreting the subsequent technology assessment as further explained by Keller et al. (2022b) and Buchner et al. (2018), since it is closely connected to data availability and quality.

Landfilling

Based on Dong et al. (2014), landfilling without landfill gas utilization is considered the standard in China. In this study, MSW is deposited in a well monitored landfill with surface liners, biocover, gas collection, and flaring based on Olesen and Damgaard (2014). The TRL is 9.

Waste incineration

Based on Zhou et al. (2018), this study assumes MSW incineration in a state-of-the-art MSW incinerator (MSWI) employing grate-firing technology with energy recovery, specifically optimized for electricity generation and equipped with an extensive flue gas treatment unit. The TRL is 9.

Gasification-based chemical recycling

Drawing on Keller et al. (2020), gasification-based CR is based on a fixed-bed slagging gasification process with subsequent synthesis to produce methanol. MSW is pre-treated using either mechanical-biological treatment (MBT) or mechanical-physical stabilization (MPS) to produce refuse-derived fuel (RDF) pellets as gasifier feedstock. In the MBT, high calorific fractions (e.g., plastics) are processed into RDF pellets while organic compounds (i.e., food waste) are anaerobically digested for subsequent bioenergy production. In MPS, organic compounds are physically dried as additional RDF feedstock for gasification. After pretreatment, the produced RDF pellets are fed into an autothermal gasification reactor (temperatures up to 1600 °C; pressure 40 bars) for synthesis gas production (Seidl et al., 2021). This synthesis gas is then purified and conditioned for subsequent syngas-to-methanol synthesis to produce marketable methanol, a platform chemical with multiple downstream applications including the production of olefins and aromatics (Keller et al., 2022b).

While the use of RDF as co-feedstock with coal for methanol production was previously realized on an industrial-scale in Berrenrath (1986–1997) and SVZ Schwarze Pumpe (1995-2007) in Germany (Lee et al., 2017a, 2017b; Schmalfeld and Arendt, 2008), 100 % gasification of RDF pellets using the fixed-bed slagging technology was only demonstrated successfully in the FlexiSlag pilot plant at the Institute for Energy Process Technology and Chemical Engineering (IEC), TU

## Page 4

Fig. 1. System environments. BA: Bottom ash. CR: Chemical recycling. EL: Electricity. FA: Fly ash. FS: Ferrous scrap. MBT: Mechanical-biological treatment. MPS: Mechanical-physical stabilization. MSW: Municipal solid waste. N-FS: Non-ferrous scrap. All values rounded to two significant digits.

Bergakademie Freiberg in Germany in the last years (Lee et al., 2021). Based on Buchner et al. (2018), the TRL for this gasification-based CR technology is thus 6–7 (i.e., pilot trials – final engineering) while methanol synthesis is state-of-the-art and commercially available (i.e., TRL 9).

3.1.3. System boundaries

System environments extend from the point of MSW acceptance at the treatment facility to provision of products including energy for conventional routes or methanol for CR routes (cf. Fig. 1). Applying a zero-burden approach, upstream impacts from MSW generation are excluded (Montejo et al., 2013). A system expansion approach with a background system is applied to include upstream impacts associated with supply use and downstream impacts associated with product provision. Corresponding background system data for environmental footprints and costs refer to specific or average values (i.e., attributional assessment mode; cf. Table 1).

The environmental impact of CR is assessed via the GWP indicator with a time horizon of 100 year (i.e., GWP100) as per the IPCC Sixth Assessment Report (Pörtner et al., 2022). Based on Peters et al. (2004), Sinnott and Towler (2020), and Friedman et al. (2020), economic viability is assessed using total capital investment (TCI), net present value (NPV), dynamic payback period (DPP), and levelized cost of carbon abatement (LCCA) as indicators (cf., Eqs. 1 to 4). NPV cash flow equations are presented in the Appendix (Section A.2).

\[
TCI = FCI + WC = \left( \sum FCI_{component} \left( \frac{capacity}{capacity_{ref}} \right)^{\text{degression coef}} \left( \frac{pindex}{pindex_{ref}} \right) \right) \\
(1 - \text{working capital rate})^{-1}
\]

(1)

\[
NPV = \sum_{project \ years} \frac{\sum \text{cash flows}}{(1 + \text{discount rate})^{current \ year}} - FCI \quad (2)
\]

\[
\sum_{project \ years} \frac{\sum \text{cash flows}}{(1 + \text{discount rate})^{current \ year}} - FCI = 0 \quad (3)
\]

\[
LCCA = \frac{\sum_{project \ years} \frac{\text{cost deviation}}{\text{emission deviation}}}{\sum_{project \ years} \text{emission deviation}} \quad (4)
\]

3.2. Inventory development

3.2.1. Input fraction characterization

Based on Diaz et al. (2017), MSW is defined as the entire range of solid waste discarded in households and offices. The fractional composition (i.e., shares of organics, plastics, metals, etc.) is based on Zhou et al. (2014) (see Appendix, Table A.1). Chemical characteristics (e.g., water, energy, and carbon content) are estimated based on chemical composition data of individual sub-fractions by Riber et al. (2009) (see Appendix, Table A.2).

3.2.2. Process inventory development

Landfilling

Transportation to the landfill is modeled with the combustion of 1 L diesel tonne\(^{-1}\) MSW in a 89 kW drivable machine charged on the average to 36 % (Boldrin, 2012a). After landfilling, the carbon decay rates for individual MSW subfractions are based on La Cruz and Barlaz (2010). Gas collection efficiency is modeled over a 100-year-horizon (i.e.,

## Page 5

Table 1Assumed global warming potentials (GWP100) and market prices for supplies, products, and services. MBT: Mechanical biological treatment. MSW: Municipal solid waste. Underlying values rounded to two significant digits. All prices refer to the year 2023. 

| Supply or service | Per | GWP100 [kg CO2-eq.] | Price [¥] | Source |
|------------------|-----|---------------------|----------|--------|
| Supply Activated carbon | tonne | 4700 | 11,000 | (Sphera Solutions, 2022; Ytel.com, 2022) |
| Ammonia | tonne | 5600 | 4500 | (Chinabgao.com, 2022c; Sphera Solutions, 2022) |
| Calcium hydroxide | tonne | 910 | 1100 | (Chinabgao.com, 2022a; Sphera Solutions, 2022) |
| Caustic soda | tonne | 1100 | 4000 | (Eastmoney.com, 2022; Sphera Solutions, 2022) |
| Desulfurization solvent (for MBT) | tonne | 160 | 4400 | (CEICdata.com, 2022a; Chemicalbook, 2022; Eastmoney.com, 2022; Sphera Solutions, 2022) |
| Diesel | L | 0.4 | 10 | (Chinabgao.com, 2022b; Sphera Solutions, 2022) |
| Fuel oil | L | 0.39 | 9.1 | (Oil.usd-cny.com, 2022; Sphera Solutions, 2022) |
| Process water | L | 1.9 | 0.0048 | (CEICdata.com, 2022a; Sphera Solutions, 2022) |
| Sulfuric acid | tonne | 200 | 770 | (CEICdata.com, 2022e; Sphera Solutions, 2022) |
| Nitric acid | tonne | 760 | 2300 | (Chinabgao.com, 2022d; Sphera Solutions, 2022) |
| Product Ferrous scrap | tonne | 2000 | 3800 | (Csteelnews.com, 2022; Sphera Solutions, 2022) |
| Methanol | tonne | 2500 | 2700 | (CEICdata.com, 2022d; Sphera Solutions, 2022) |
| Non-ferrous scrap | tonne | 5300 | 17,000 | (Lvdingjia.com, 2022; Sphera Solutions, 2022) |
| Sulfur | tonne | 740 | 2200 | (Mysteel, 2022; Sphera Solutions, 2022) |
| Supply and product Electricity | kWh | 0.93 | 0.63 | (CEICdata.com, 2022b; Sphera Solutions, 2022) |
| Heat | kWh | 0.31 | 0.16 | (Sphera Solutions, 2022; Tuliu.com, 2022) |
| Natural gas | tonne | 4700 | 4700 | (CEICdata.com, 2022c; Sphera Solutions, 2022) |
| Service CO2 certificate price | tonne | - | 40 | (Sphera Solutions, 2022; Tanjiaoyi.com, 2022) |
| Hazardous waste deposition | tonne | 640 | 990 | (Sphera Solutions, 2022; Zou, 2021) |
| Inerts deposition | tonne | Model output | 45 | (Shi et al., 2012; Sphera Solutions, 2022) |
| Long distance transportation | tonne km | 0.056 | 1.6 | (Sinolink Securities Co, 2019; Sphera Solutions, 2022) |
| MSW gate fee | tonne | - | 770 | (Sphera Solutions, 2022; Zeng Xiangba, 2014) |
| Skilled employee hour | hour | - | 64 | (Jobui.com, 2011; Sphera Solutions, 2022) |
| Unskilled employee hour | hour | - | 51 | (Sphera Solutions, 2022; Zou, 2021) |

LCA and TEA indicators.

e., GWP100) at 45% for years 5 to 9 inclusive, 80% for years 10 to 39 inclusive, and 95% for years 40 to 44 inclusive, with no gas being collected in the first 4 years and in the last 55 years (Olesen and Damgaard, 2014). Following a conservative approach to assess CR, the binding of fossil carbon within the landfill body is accounted for with emission savings equivalent to the corresponding CO2-eq. potential, as oriented towards Manfredi et al. (2009).

### Incineration

The MSWI for electricity production is based on process assumptions and modelling data drawn from Neuwahl et al. (2019), Murer et al. (2011), Tanner (2011), Bogale and Viganò (2014), Sorrels (2019, 2021), and Kranert (2017). Specifically, the incineration process includes a combustion chamber, a two-stage steam turbine (i.e., back pressure turbine and condensation turbine), and a flue gas cleaning stage with dust removal, dry-sorbent acid gas removal, and a deNOx system. Assuming advanced process features such as air preheating, a net energy recovery rate (i.e., after deduction of electricity consumption for plant operation) of 24% relative to the lower heating value of the input material is achieved. Incineration residues include bottom ash and fly ash. Bottom ash is deposited in an adjacent landfill after 20 km transportation, while fly ash is transported 700 km to a specialized landfill for hazardous waste materials. Note that specific assumptions for process parameters can be derived from Keller (2023) including all relevant Aspen Plus modelling assumptions.

### Pretreatment via mechanical-physical stabilization (MPS)

Based on Stadtreinigung Dresden (2012) and Shu and Shu (2007), MSW is treated in a MPS plant to produce RDF for gasification. Specifically, MSW is dried to 12% water content using a low-temperature tunnel dryer based on Shu and Shu (2007) that consumes 80 kWh electricity and 1000 kWh heat tonne\(^{-1}\) water. Subsequently, the dried MSW is introduced to a mechanical sorting step that uses 20 kWh electricity tonne\(^{-1}\) to separate into ferrous metals, non-ferrous metals, inerts, problematic wastes, and a high calorific fraction including organics. Sorting efficiencies are reported in Appendix, Table A.3 (Stadtreinigung Dresden, 2012; UBA, 2018). The high calorific fraction is compacted with a pelleting press based on Sabery (2004) to produce RDF pellets, which is then transported to the CR treatment step using a wheel loader based on Boldrin (2012b). Recovered ferrous and non-ferrous metals are introduced as secondary materials into the market. As per landfilling above, inert materials are deposited at a local landfill at 20 km distance. Problematic waste however is transported 700 km to a specialized treatment site for hazardous waste as per waste incineration.

### Pretreatment via mechanical-biological treatment (MBT)

MSW is treated in a MBT plant based on UBA (2018). Specifically, MSW is separated into a high calorific fraction (i.e., plastics, paper & cardboard, compounds, etc.), an organic fraction (i.e., food waste), a ferrous and non-ferrous metal fraction using mechanical sorting with sorting efficiencies assumed based on Montejo et al. (2011; 2013) (cf. Appendix, Table A.4). The high calorific fraction is then dried in a drum dryer based on Shu and Shu (2007) and compacted with a pelleting press based on Sabery (2004) to produce RDF pellets. The produced pellets are transported to the CR treatment step using a wheel loader based on Boldrin (2012b).

In contrast to MPS where organic compounds become part of the RDF, in MBT, the organic fraction is processed via wet anaerobic digestion to generate biogas. Based on Naroznova et al. (2016), CH\(_4\) yield is assumed at 70% of the degradable carbon, CH\(_4\) share in the product gas is 63%, biogas leakage is 2.7%, energy consumption is 30.6 kWh heat, and supply consumption is 0.9 L diesel tonne\(^{-1}\) organic fraction. Subsequently, biogas is upgraded to biomethane using a water scrubbing process as per Ardolino et al. (2021). Specifically, biogas is purified assuming a gas slip of 1.5%, a CO\(_2\)-removal-rate of 98.5%, an energy consumption of 0.25 kWh electricity, and a supply consumption of 21.4 kg desulphurization solvent, 0.05 kg water, and 0.08 kg activated carbon m\(^{-3}\) biogas. After purification, biomethane is used in a CHP stationary engine with energy efficiencies of 42% for electricity and 50% for process heat such that plant energy demands are covered.

## Page 6

Any excess biomethane is sold in the market (Münster and Lund, 2010; UBA, 2018). Climate relevant emissions from combustion of biomethane in the engine are assumed at 1.8 g CH₄, 0.71 g CO₂, and 2.8 mg N₂O m⁻³ biomethane input (Brinkmann et al., 2017; Tonini and Astrup, 2012).

Besides biogas, wet anaerobic digestion also produces a digestate that is stabilized for landfilling using post-composting with a tunnel concept based on Boldrin et al. (2009). This consumes 0.45 L diesel and 10 kWh electricity tonne⁻¹ digestate. Reduction of biodegradable carbon to 5% is modelled based on the Cumulative Respiratory Index (AT4) data for tunnel rotting facilities reported by van Praagh et al. (2009). Besides biodegradable carbon, the total mass loss includes other elements. Hence, total mass loss is modeled as loss in versatile solid content and moisture. Based on Montejo et al. (2013), versatile solid content in digestate input is reduced to 30% for organic parts, 70% for mixed parts with organic share, 85% for wood and paper parts, and 95% for composites, textiles, and hygiene products (Boldrin et al., 2011). Additionally, moisture content is reduced to 5% based on Boldrin et al. (2011). After tunnel rotting, stabilized residues are deposited at a local landfill at 20 km distance as per landfilling. The flue gas treatment is realized with a concept based on Pinasseau et al. (2018), UBA (2018), and Rose (2002). Specifically, it consists of fabric filters, acidic water scrubbers, a biofilter unit, and a regenerative thermal oxidation unit. Supply consumptions for flue gas cleaning are considered at 12 kWh electricity, 3.5 kg nitric acid, and 4.6 m³ biomethane tonne⁻¹ MSW.

Waste gasification & methanol synthesis

Based on Keller et al. (2020), RDF pellets from the MBT or MPS are gasified using a fixed-bed process with liquid slag extraction (BGL type) with a secondary reaction stage with secondary reaction agent injection to produce a raw synthesis gas. During the reaction, reaction heat is provided by the partial oxidation of the gasification feedstock (i.e., autothermal, non-catalytic). Solid components (i.e., minerals and metals) are completely oxidized and molten by a ring burner, and extracted with a slag quencher. The vitrified (i.e., glassy) gasification slag is transported 20 km to a landfill where it is deposited as per bottom ash landfilling after waste incineration. The raw product synthesis gas is introduced into a gas upgrading step for cleaning and conditioning that includes a water scrubbing unit, a two-stage adiabatic CO shift unit, a selective acid gas removal unit, and a three stage Claus plant. Subsequently, the purified gas is introduced to a syngas-to-methanol synthesis using a Lurgi-type single stage quasi-isothermal fixed bed reactor. Note that specific assumptions for process parameters for individual treatment steps can be derived from the Appendix of Keller et al. (2022a) including all relevant Aspen Plus modelling assumptions and parameters.

3.2.3. Market inventory development

The market inventory includes market prices for supplies/products/services (see Table 1), data on capital expenditures for treatment plants, and additional parameters including assumed plant availabilities, operating times, and labor requirements (see Table 2 and in more detail in the Appendix, Tables A.6 and A.7). General economic assumptions relating to economic framework conditions such as price inflation rates and the future value discount rate are presented in the Appendix, Table A.8.

3.3. Assessment models

The LCA modeling software EASETECH V3.1.7. by the Technical University of Denmark (DTU) – well-established for waste management research (Cobo et al., 2018; Maalouf and El-Fadel, 2019; Morais Lima et al., 2019) – is applied to generate mass and energy balances for landfilling, MPS, and MBT. For incineration and waste gasification processes, Aspen Plus is used to generate mass and energy balances. To generate GWP100 indicator results, all balances are then introduced into the software GaBi V9.2.0 (Sphera Solutions, 2022) – a comprehensive LCA software combining a sophisticated modelling software with content LCA databases that is well-established in science and industry. To generate economic results for TCI, NPV, DPP, and LCCA, produced energy and material balances are processed with a custom economic

## Page 7

assessment model that is developed in Microsoft Excel (Microsoft Corporation, 2019).

3.4. Scenario analysis and sensitivity analysis

Via scenario analysis, variations in systemic framework conditions on environmental impacts associated with all treatment routes are investigated. Specifically, variations in GWP are assessed for 2025, 2035, and 2045 based on projected carbon footprints for conventional electricity generation by IEA (2022), and NDRC and CNREC (2019). In addition to the impact of the energy system transformation, the impact of shifting towards electrified \(CO_2\)-based methanol production is incorporated into the scenarios based on Li et al. (2021). Corresponding electricity and methanol production mix assumptions are presented in the Appendix, Tables A.9 and A.10. Additionally, a sensitivity analysis assesses impacts of changes in central cost positions including capital expenditures, MSW gate fees, and energy prices on the economic profitability of CR as indicated by the NPV.

4. Results and discussion

Inventory results for all treatment plants are presented in Fig. 1 above and in more detail in Table A.5 in the Appendix. Deposition of MSW in a landfill requires minimal supplies but also produces no useful products. In contrast, incineration produces significant amounts of electricity to substitute conventional fossil-based electricity in China’s

Fig. 2. (a) Gobal warming potential (GWP100 based on IPCC AR6), (b) Total capital investment (TCI), and (c) Net present value (NPV). CR: Chemical recycling. FS: Ferrous scrap. MBT: Mechanical-biological treatment. MPS: Mechanical-physical stabilization. N-FS: Non-ferrous scrap. All values rounded to two significant digits.

## Page 8

energy system. Compared to MBT-based CR, MPS-based CR produces a larger amount of methanol as organic compounds are included in the RDF pellets (i.e., more gasification feedstock). However, MBT-based CR will be energy self-sufficient (i.e., no grid electricity required) as organic components are converted into electricity and process heat via biomethane combustion. GWP of the four treatment routes is presented in Section 4.1 while the economic results are presented in Section 4.2. A fossil carbon balance is available as a supplementary result in the Appendix, Table A.12.

4.1. Global warming and decarbonization potential

With methane emissions at 700 kg CO₂-eq. tonne⁻¹ MSW, landfilling is associated with significant carbon emissions and thus GWP. As methane formation is only partly compensated by the sequestration of fossil carbon (cf. Section 3.2.2), this leads to significant net emissions at 570 kg CO₂-eq. tonne⁻¹ MSW (see Fig. 2a). Moreover, this considerable GWP associated with MSW landfilling will remain even as China's future energy mix becomes increasingly renewable.

Compared to landfilling, all other MSW treatment routes exhibit a decarbonization effect. Specifically, MSW incineration has a decarbonization potential of 240 kg CO₂-eq. tonne⁻¹ MSW, largely due to emission credits for substituting fossil-based electricity. However, as China's energy system becomes increasingly renewable (NDRC and CNREC, 2019), the reduction of emission credits for electricity substitution will lead to a considerable reduction in the decarbonization potential of MSW incineration (i.e., from -240 in 2025 to -170 and -48 kg CO₂-eq. tonne⁻¹ MSW in 2035 and 2045, respectively). A similar effect of decreasing decarbonization potential of waste incineration as energy system becomes increasingly renewable was also observed in previous studies in Germany (Voss et al., 2021; R Voss et al., 2022b).

Compared to incineration, both CR routes exhibit higher decarbonization effects. MBT-based CR is identified as having the largest decarbonization potential with highest CO₂-eq. savings at 310 kg CO₂-eq. tonne⁻¹ MSW. This is because not only does it substitute conventional (fossil) methanol and has low process emissions, it furthermore avoids the anaerobic decomposition of biomass in landfills and any associated emissions. Moreover, its decarbonization effects remain relatively constant at -300 and -310 kg CO₂-eq. tonne⁻¹ MSW in 2035 and 2045, respectively. This is because the route is largely self-sufficient in electricity, producing the required electricity from methane generated during anaerobic digestion with no impacts of changes in China's energy mix. Additionally, results indicate that footprints for methanol might remain relatively stable in the medium term in China, leading to stable emission credits for the substitution of conventional methanol. According to the applied projections by Li et al. (2021), by mid-century, 50% of methanol will still be produced from coal. Moreover, even if electrified CO₂-based methanol production is adopted, the electricity mix in China will still encompass significant amounts of fossil energy, resulting in a high electricity footprint (NDRC and CNREC, 2019).

In contrast, while MPS-based CR benefits from more credits for fossil methanol substitution compared to MBT-based CR due to increased product output, the fact that MPS-based CR is not self-sufficient in electricity lead to significant energy emissions. Thus, it exhibits a lower decarbonization potential compared to MBT-based CR in 2025 at -270 kg CO₂-eq. tonne⁻¹ MSW. However, as China's future electricity mix becomes increasingly renewable, this gap in decarbonization potential will become progressively smaller over time until it leads to higher carbon reduction potential in 2045 at -370 kg CO₂-eq. tonne⁻¹ MSW.

Note that Fig. 2a reveals additional interesting insights into individual contributions to carbon emissions from CR, offering useful information for further technology development. For instance, in MPS-based CR, electricity use is associated with similar levels of carbon emissions during both the pre-treatment and the gasification steps. However, 85% of process-emissions on this route come solely from the gasification step, which is why Fig. 2a does not break down process emissions further for this route. In contrast, for MBT-based CR, a significant amount of process emissions occur during the MBT step, mainly due to methane leakage during biomethane production.

4.2. Economic viability

The higher decarbonization potential of CR routes comes at a price. Results show that significantly higher TCI is required for both MPS- and MBT-based CR routes compared to incineration and landfilling. Specifically, a landfill and a MSWI with a planned annual capacity of 300,000 tonnes MSW year⁻¹ requires investments of ¥0.28B (\$40 M) and ¥1B (\$140 M), respectively (cf. Fig. 2b). In contrast, MBT-based CR at similar capacity requires ¥1.5B (\$210 M) with the gasification unit representing the main cost driver. Note that MPS-based CR exhibits the highest TCI at ¥1.9B (\$270 M). This is due to a larger scaling of the gasification unit that is required due to the increased RDF pellet production (cf. Fig. 1).

NPV calculations indicate that all treatment routes will be profitable under the assumed process/market framework conditions. As illustrated in Fig. 2c landfilling exhibits the highest economic return at ¥1.2B (\$170 M), while incineration and MBT-based CR exhibit reduced returns at ¥0.81B (\$110 M) and ¥0.62B (\$87 M), respectively. The lowest economic return is generated using MPS-based CR at ¥0.06B (\$8.6 M). This is mainly due to the required increased investments and the energy costs.

DPP results are presented in Fig. 3a. The shortest payback period is observed for landfilling at 4 years. The payback period for incineration is 8 years, and 12 and 21 years for MBT-based and MPS-based CR, respectively. This suggests that the lower investments required for conventional treatment routes could increase their attractiveness compared to CR. Fig. 3b illustrates the LCCA results for incineration and CR routes with landfilling as the reference case. From this perspective, incineration and MBT-based CR are comparatively attractive at ¥88 (\$12) tonne⁻¹ CO₂-eq and ¥100 (\$14) tonne⁻¹ CO₂-eq., while MPS-

Fig. 3. (a) Dynamic payback period (DPP) and (b) levelized cost of carbon abatement (LCCA). CR: Chemical recycling. MBT: Mechanical-biological treatment. MPS: Mechanical-physical stabilization. All values rounded to two significant digits.

## Page 9

based CR will lead to the higher abatement costs at ¥200 (\$29) tonne\(^{-1}\) CO\(_2\)-eq. However, assuming a further development of the Chinese energy system towards renewable energy after 2045, abatement costs for CR compared to waste incineration are likely to become more favorable due to increased emissions from waste incineration (cf. Section 4.1.).

Fig. 4 illustrates sensitivity analysis for the profitability of both CR routes. The highest sensitivity is observed for assumptions regarding required investments, MSW gate fees, and methanol prices. Prices for labor, external heat, and emission allowances are observed to have minor impacts on their profitability. Note that its considerable electricity requirements play an important role in the overall profitability for MPS-based CR.

5. Conclusion

This is the first study to comparatively quantify the decarbonization potential and economic viability of a coupling of China’s waste and chemical sectors via gasification-based CR against conventional routes (i.e., landfilling and incineration) for MSW treatment. Results show that using MSW as an alternative feedstock for methanol production via CR can significantly contribute to China’s transformation towards carbon neutrality. Moreover, this significant decarbonization potential is already realizable for the MBT-based CR route today, and will increase steadily for the MPS-based CR route as China’s energy mix becomes increasingly renewable. Thus, this paper provides quantitative insights to enhance the evaluation of concepts to exploit potential opportunities for decarbonization in the currently primarily linear Chinese waste management system.

Looking at the specific characteristics of the Chinese waste treatment sector, chemical industry, and energy production system, CR can contribute to decarbonization in five significant ways. First, the existing high carbon footprints from coal-based energy production and coal chemistry amplify the environmental benefits of any value add-activity in waste treatment, be it energy recovery or chemical utilization. Second, the anticipated prolonged transition period to full green energy may decrease the emission-reduction potential of electrified production routes for methanol or other chemicals on the medium to long term, making them less attractive compared to CR. Third, there is a significant synergy potential of gasification-based CR with the extant gasification-based coal chemistry, thanks to China’s extensive expertise in the field. Fourth, beyond the operation of RDF-only gasification plants as discussed in this paper, there is a potential for future synergetic use of existing coal gasification plants with RDF as a supplementary feedstock, facilitated by the good transportability of stabilized RDF. Last but not least, integrating CR in alignment with the current governmental plans of China’s zero waste cities initiative, as further elaborated by Lee et al. (2020), could address the challenges of waste reduction, promote the perception of ‘waste as a valuable resource’, and facilitate the transition towards a significantly decarbonized circular economy in China.

However, to realize the decarbonization potential of CR, significantly higher investment costs compared to conventional waste treatment routes will be necessary, if new gasification plants are to be constructed. Moreover, there’s a trade-off between profitability and decarbonization potential, with less profits as well as longer payback.

## Page 10

periods being anticipated. The good news however is that compared to incineration, the LCCA for MBT-based CR is comparatively attractive and becomes even more attractive with every step China takes towards a fully green energy supply. Sensitivity analyses provide additional insights, indicating that especially assumptions relating to required investments, MSW gate fees, and methanol prices are found to have significant impacts on the economic viability of CR routes.

When interpreting the study results, it is crucial to consider the ‘ex-ante mode’ of the conducted LCA and TEA analyses, coming with uncertainties in multiple dimensions (Cucurachi et al., 2018; van der Giesen et al., 2020). First, uncertainties related to the real-world efficacy of the central technological concept of waste gasification, as explored in this study, which have been thoroughly examined, quantified, and discussed by Keller et al. (2022a, 2022b) and Keller (2023). However, in this study those uncertainties are expanded by case-specific uncertainties in set parameters and assumptions. For instance, this includes assumed footprints and prices for individual materials or products in China. This is particularly relevant for assumptions that are drawn from comparable cases in other countries, which are presumed applicable to China as well (cf. Section 3.2.2.). In this study, these uncertainties are addressed through applying consistent white box validation during the development and application of life cycle inventory and techno-economic models and by consulting on data acquisition and application with colleagues engaged in the field in China. Nevertheless, it may be meaningful to supplement this approach with data and results from alternative comparative environmental and economic assessments or first industrial implementations of innovative CR techniques in China in future studies. This also encompasses the geographical framework assumptions related to transportation distances for treatment residuals (i.e., bottom ash and fly ash), which are based on expert estimations in this assessment. Additionally, technical insights from first industrial applications could assist in parameter setting for a detailed sensitivity analysis looking at energy or product efficiencies that was not focused in this analysis.

To conclude, this study provided quantitative support for the decarbonization and economic viability of CR in the form of MSW gasification for China’s transformation towards carbon neutrality. While the focus on MSW as the functional unit in this study could not enable an evaluation of the decarbonization and deossilization potential of gasification-based CR for China’s coal chemical industry, it provides a valuable basis and impulse to inform future investigations in this direction. Additionally, a central limitation of the assessment is reflected in its process-based one plant perspective that does not provide insights about actual application and diffusion of CR under different regulatory framework conditions. Corresponding insights could be generated applying sophisticated systemic modeling approaches as applied by Voss et al. (2022a) for the case of Germany to generate an even more comprehensive picture of CR contributions to sustainability and decarbonization in China in the future.

**CRediT authorship contribution statement**

Raoul Voss: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Project administration, Resources, Software, Visualization, Writing – original draft, Writing – review & editing. Roh Pin Lee: Supervision, Funding acquisition, Writing – original draft, Writing – review & editing. Florian Keller: Data curation. Qiuliang Huang: Data curation, Writing – original draft. Magnus Fröhling: Supervision, Writing – review & editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

Data will be made available on request.

**Acknowledgements**

This research was funded by the German Federal Ministry of Education and Research (BMBF) through the research project grant no. 01DO21008. All opinions, results and conclusions in the text are those of the authors and do not necessarily reflect the opinions of the BMBF. Additionally, the authors acknowledge the support by colleagues from the Institute of Coal Chemistry, Chinese Academy of Sciences (ICC CAS) for their assistance in data collection and literature research for this publication.

**Supplementary materials**

Supplementary material associated with this article can be found, in the online version, at doi:10.1016/j.resconrec.2024.107613.

**References**

Research Bereau. 163 Research Bureau Carbon Neutrality Report, 2021. https://money.163.com/special/tanzhonghebaogao/ (accessed June 08, 2023).

Ardolino, F, Cardamone, GF, Parrillo, F, Arena, U., 2021. Biogas-to-biomethane upgrading: a comparative review and assessment in a life cycle perspective. Renewable Sustain. Energy Rev. 139, 110588 https://doi.org/10.1016/j.rser.2020.110588.

Bian, R, Zhang, T, Zhao, F, Chen, J, Liang, C, Li, W, et al., 2022. Greenhouse gas emissions from waste sectors in China during 2006–2019: implications for carbon mitigation. Process Saf. Environ. Prot. 161, 488–497. https://doi.org/10.1016/j.psep.2022.03.050.

Bleischwitz, R, Yang, M, Huang, B, XU, X, Zhou, J, McDowall, W, et al., 2022. The circular economy in China: achievements, challenges and potential implications for decarbonisation. Resour. Conserv. Recycl. 183, 106350 https://doi.org/10.1016/j.resconrec.2022.106350.

Blumberg, T, Tsatsaronis, G, Morosuk, T., 2019. On the economics of methanol production from natural gas. Fuel 256, 115824. https://doi.org/10.1016/j.fuel.2019.115824.

Bogale, W, Viganò, F., 2014. A Preliminary Comparative Performance Evaluation of Highly Efficient Waste-to-Energy Plants. Energy Procedia 45, 1315–1324. https://doi.org/10.1016/j.egypro.2014.01.137.

Boldrin A. External process "Other drivable machines, combustion 1 L of diesel, 2008/2011" in EASETECH V3.1.7 dataset, 2012a.

Boldrin A. External process "Wheel loader, combustion 1L of diesel, 2008/2011" in EASETECH V3.1.7 dataset, 2012b.

Boldrin, A, Andersen, JK, Moller, J, Christensen, TH, Favoiino, E., 2009. Composting and compost utilization: accounting of greenhouse gases and global warming contributions. Waste Manage. Res. 27 (8), 800–812. https://doi.org/10.1177/0734242×09345275.

Boldrin, A, Neidel, TL, Damgaard, A, Bhander, GS, Moller, J, Christensen, TH., 2011. Modelling of environmental impacts from biological treatment of organic municipal waste in EASEWASTE. Waste Manage. (New York, N.Y.) 31 (4), 619–630. https://doi.org/10.1016/j.wasman.2010.10.025.

Brinkmann, T, Canova, M, Delgado Sancho, L, La Ferreria de Fuente, JF, Jankov, I, Lecomte, T, et al., 2017. Best Available Techniques (BAT) Reference Document For Large Combustion plants: Industrial Emissions Directive 2010/75/EU (integrated pollution Prevention and Control). Publications Office of the European Union, Luxembourg.

Buchner, GA, Zimmermann, AW, Hohgrave, AE, Schomäcker, R., 2018. Techno-economic Assessment Framework for the Chemical Industry—Based on Technology Readiness Levels. Ind. Eng. Chem. Res. 57 (25), 8502–8517. https://doi.org/10.1021/acs.iecr.8b01248.

Caputo, AC, Pelagagge, PM., 2002. RDF production plants: II Economics and profitability. Appl. Therm. Eng. 22 (4), 439–448. https://doi.org/10.1016/S1359-4311(01)00101-6.

CEICdata.com. China Price: monthly Average: 36 Cities: means of Production: water: industrial Use (in Chinese), 2022a. https://www.ceicdata.com/zh-hans/china/price-monitoring-center-ndrc-transaction-price-production-material-water-industrial-use (accessed October 25, 2022).

CEICdata.com. China Transaction Price: monthly Average: 36 Cities: means of Production: electricity (in Chinese), 2022b. https://www.ceicdata.com/zh-hans/china/mia-price-monitoring-center-ndrc-transaction-price-production-material-electricity (accessed April 15, 2022).

CEICdata.com. China Producer Goods Price: market Price: petroleum & Natural Gas: LNG (in Chinese), 2022c. https://www.ceicdata.com/zh-hans/china/nbs-producer-goods-price-early-middle-and-last-third-of-the-month/cn-producer-goods-price-m arket-price-petroleum-natural-gas-lng (accessed March 20, 2022).

## Page 11

CeICdata.com. China Producer Goods Price: market Price: petrochemical Product: methanol: refine (in Chinese), 2022d https://www.ceicdata.com/zh-hans/china/nbs-producer-goods-price-early-middle-and-last-third-of-the-month/cn-producer-goods-price-market-price-petrochemical-product-methanol-refine (accessed April 21, 2022).CeICdata.com. China Producer Goods Price: market Price: petrochemical Product: sulphuric Acid: 98 % (in Chinese), 2022e. https://www.ceicdata.com/zh-hans/china/nbs-producer-goods-price-early-middle-and-last-third-of-the-month/cn-producer-goods-price-market-price-petrochemical-product-sulphuric-acid-98 (accessed April 21, 2022).Chemilabook. Vinyl Acetate Price Quotes-Chemicalbook (in Chinese), 2022. https://www.chemicalbook.com/pricieindex_cb7852732.htm#changjiabaojia (accessed April 21, 2022).Chen, R, Xu, P, Yao, H, Ding, Y., 2023. How will China achieve net-zero? A policy text analysis of Chinese decarbonization policies. Energy Res. Soc. Sci. 99, 103051 https://doi.org/10.1016/j.erss.2023.103051.China Environment News. Why waste incineration power generation can reduce twice carbon emissions? (in Chinese), 2022. http://49.5.6.212/html/2022-02/14/content-73884. htm (accessed June 08, 2023).Chinabgao.com. The latest forecast of the national calcium hydroxide price on April 19, 2022. Report Hall (in Chinese), 2022a. http://www.chinabgao.com/jiage/792073. html (accessed April 21, 2022).Chinabgao.com. The latest forecast of the national diesel price on April 16, 2022. Report Hall (in Chinese), 2022b. http://www.chinabgao.com/jiage/790071. html (accessed April 21, 2022).Chinabgao.com. The latest forecast of the national liquid ammonia price on February 23, 2022. Report Hall (in Chinese), 2022c. http://www.chinabgao.com/jiage/732770. html (accessed April 21, 2022).Chinabgao.com. The latest market forecast of national nitric acid prices on February 10, 2022. Report Hall (in Chinese), 2022d http://www.chinabgao.com/jiage/718846. html (accessed 04.21.2022).Cimpan, C, Maul, A, Wenzel, H, Pretz, T., 2016. Techno-economic assessment of central sorting at material recovery facilities – the case of lightweight packaging waste. J. Cleaner Prod. 112, 4387–4397. https://doi.org/10.1016/j.jclepro.2015.09.011.Cobo, S, Dominguez-Ramos, A, Irabien, A., 2018. Minimization of Resource Consumption and Carbon Footprint of a Circular Organic Waste Valorization System. ACS Sustain. Chem. Eng. 6 (3), 3493–3501. https://doi.org/10.1021/acssuschemeng.7b03767.Crippa M. CO2 emissions of all world countries. Luxembourg: publications Office of the European Union; 2022.Csteelnews.com. Domestic scrap steel prices rise steadily (in Chinese), 2022. http://www.csteelnews.com/sjzx/gsfx/202202/t20220223_60081. html (accessed April 21, 2022).Cucchiella, F, D'Adamo, I, Gastaldi, M, 2017. Sustainable waste management: waste to energy plant as an alternative to landfill. Energy Convers. Manage. 131 (8), 18–31. https://doi.org/10.1016/j.enconman.2016.11.012.Cucurachi, S, van der Giesen, C, Guinée, J., 2018. Ex-ante LCA of Emerging Technologies. Procedia CIRP. 69, 463–468. https://doi.org/10.1016/j.procir.2017.11.005.Diaz, LF, Savage, GM, Eggerth, LL, Golueke, CG., 2017. Composting and Recycling Municipal Solid Waste. CRC Press, Boca Raton.DIN DIN EN ISO 14044:2006, 2006.DIN DIN EN ISO 14040:2006, 2009.Ding, L, Kong, A, Zheng, X, Wang, F., 2022. Technologies For Carbon-Containing Waste to resources: Applications and Prospects.Dong, J, Chi, Y, Zou, D, Fu, C, Huang, Q, Ni, M., 2014. Comparison of municipal solid waste treatment technologies from a life cycle perspective in China. Waste Manage. Res. (ISWA) 32 (1), 13–23. https://doi.org/10.1177/0734242x13507311.Dong, L, Miao, G, Wen, W., 2021. China's Carbon Neutrality Policy: objectives, Impacts and Paths. East Asian Policy 13 (01), 5–18. https://doi.org/10.1142/S1739330521000015.Eastmoney.com. Summary of the performance of the caustic soda industry in the first quarter of 2022 (in Chinese), 2022. http://data.eastmoney.com/report/zw.industry.jshtml?encodeUrl=LaegJuBcEV706QBYeprQldcep0lmb01BMenPCamOs0l= (accessed October 25, 2022).Forward Industry Research Institute. Panorama Series of Migration Paths of 20 Major Industries (in Chinese), 2019. https://www.qianzhan.com/analyst/detail/220/190307-614647ef.html (accessed June 08, 2023).Friedman, J, Fan, Z, Byrum, Z, Ochu, E, Bhardwaj, A, Sheerazi, H., 2020. Levelized Cost of Carbon abatement: An improved Cost-Assessment Methodology for a Net-Zero Emissions World. Columbia University CGEP, New York.General Office of the State Council of the People's Republic of China. Notice of the General Office of the State Council on the Arrangement of Some Holidays in 2022, 2021. http://www.gov.cn/zhengce/content/2021-10/25/content_5644835. htm (accessed April 25, 2022).Greenpeace. Life Cycle Management of Kitchen Waste: a comprehensive review of low-carbon management (in Chinese), 2021. https://www.greenpeace.org.cn/wp-content/uploads/2021/07/kitchen-waste-life-cycle-management-report.pdf (accessed June 08, 2023).Guanghua School of Management. Carbon Footprint Report, 2021. https://en.gsm.pku.edu.cn/doc/Peking.University.Guanghua_School.of_Management_Carbon_Footprint_Report_2021.pdf (accessed June 08, 2023).Huang C. Analysis of Economic Benefit of Urban Domestic Waste Treatment, 2016. https://www.solidwaste.com.cn/news/237189. html (accessed April 25, 2022).IEA. Total energy supply (TES) by source - People's Republic of China, 2022. https://www.iea.org/countries/china (accessed 2022-10-2022).Jenseit W, Stahl H, Wollny V, Wittlinger R. Recovery options for plastic parts from end-of-life vehicles: an eco-efficiency assessment, 2003. https://www.oeko.de/oekodoc/151/2003-039-en.pdf (accessed June 08, 2023).Jobui.com. Gasification engineer salary income (in Chinese), 2011. https://www.jobui.com/salary/quanguo-qihuagongchengshi/ (accessed October 25, 2022).Keller F. Life cycle assessment of feedstock recycling processes. Dissertation., 2023. https://nbn-resolving.org/urn:nbn:de:bsz:105-qucosa2-889463 (accessed February 15, 2024).Keller, F, Lee, RP, Meyer, B., 2020. Life cycle assessment of global warming potential, resource depletion and acidification potential of fossil, renewable and secondary feedstock for olefin production in Germany. J. Cleaner Prod. 250, 119484 https://doi.org/10.1016/j.jclepro.2019.119484.Keller, F, Mamani Soliz, P, Seidl, LG, Lee, RP, Meyer, B, 2022a. Life cycle inventory data generation by process simulation for conventional, feedstock recycling and power-to-X technologies for base chemical production. Data Brief. 41, 107848 https://doi.org/10.1016/j.dib.2022.107

## Page 12

text.

## Page 13

pathways for residual municipal solid waste treatment in Germany. Waste Manage 134, 206–219. https://doi.org/10.1016/j.wasman.2021.07.040. Wang, D, Meng, W, Zhou, H, Yang, Y, Xie, J, Yang, S, et al., 2022. Novel coal-to-methanol process with near-zero carbon emission: pulverized coal gasification-integrated green hydrogen process. J. Cleaner Prod. 339, 130500 https://doi.org/10.1016/j.jclepro.2022.130500. Wang, Y, Yan, Y, Chen, G, Zuo, J, Du, H., 2015. Effective approaches to reduce greenhouse gas emissions from waste to energy process: a China study. Resour. Conserv. Recycl. 104, 103–108. https://doi.org/10.1016/j.resconrec.2015.09.002. Woon, KS, Lo, IMC., 2013. Greenhouse gas accounting of the proposed landfill extension and advanced incineration facility for municipal solid waste management in Hong Kong. Sci. Total Environ. 458-460, 499–507. https://doi.org/10.1016/j.scitotenv.2013.04.061. Ytel.com. Activated carbon price chart (updated regularly) (in Chinese), 2022. http://www.ytel.com/datas/huoxingtan-pri (accessed April 21, 2022). Yu X. In the 14th five year plan, domestic waste is managed in this way, 2022. https://www.lwxsd.com/pcen/info_view.php?tab=mynews&VID=21021 (accessed June 08, 2023). ZAB. Structure of the ZAB Association (in German), 2022. https://www.zab-mbs.de/de/der-zab/struktur (accessed September 15, 2022).

