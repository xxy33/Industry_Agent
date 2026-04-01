## Page 1

Healing the battery and the planet: An environmental perspective on self-healing batteries for smartphones

Maeva Lavigne Philippot<sup>a, *</sup>, Emre Guney<sup>b</sup>, Pradeep Kumar Dammala<sup>a</sup>, Kamil Burak Dermenci<sup>a, *</sup>, Neslihan Yuca<sup>b, c, *</sup>, Joeri Van Mierlo<sup>a</sup>, Maitane Berecibar<sup>a</sup>, Maarten Messagie<sup>a</sup>

<sup>a</sup> Electromobility Research Center (MOBI), Department of Electric Engineering and Energy Technology (ETEC), Vrije Universiteit Brussel, Pleinlaan 2, 1050, Brussels, Belgium
<sup>b</sup> Enwair Energy Technol Corp, Maslak, 34469, Istanbul, Turkiye
<sup>c</sup> Energy Institute, Istanbul Technical University, 34469, Istanbul, Turkiye

ABSTRACT

The impact on climate change (CC) of smartphones is expected to rise, due to their short lifetime and increasing demand. The battery of a smartphone is the component with the highest failure rate, emphasizing the need for long-lasting batteries. In this regard, a self-healing (SH) battery for smartphones has been developed, with lithium nickel manganese nickel oxide (NMC) and silicon as active materials. To understand the environmental impacts, a life cycle assessment (LCA) of an SH battery is performed for the first time, with a thorough sensitivity analysis on the influence of key raw materials supply routes. Inventories for cobalt sulfate, copper, lithium hydroxide, nickel sulfate, and silicon nanoparticles production have been gathered. The end-of-life (EoL) specificities of smartphones are considered: recycling, landfill, and incineration rates are calculated based on European waste statistics. The results of the 16 impact categories of the Environmental Footprint 3.1 method show that the silicon active material is relatively important, but the use stage is the main contributor to the impact on CC. The SH polymer's low contribution (below 3% for 15 categories) is a good sign of the potential benefits of this technology. To compensate for the additional impacts of the SH polymer, the battery should deliver 12% more energy than a non-SH battery, over its lifetime. The sensitivity analysis reveals the importance of modeling raw material production in LCA of the batteries. Notably, nickel sulfate influence is remarkable and the use of database averages for this material to analyze the environmental impacts of batteries is questionable. Thus, future research should gather primary data for nickel sulfate to enhance our understanding of the full environmental potential of batteries. Finally, the results show the importance of the battery lifetime, emphasizing the relevance of SH capabilities in batteries.

1. Introduction

The contribution of information and communication industry to greenhouse gas (GHG) emissions could increase by 14% between 2016 and 2040 (Belkhir and Elmeligi, 2018). The contribution of smartphones has increased from about 17 MtCO₂eq in 2010 to 125 MtCO₂eq in 2020 due to their short lifetime and increasing demand (Belkhir and Elmeligi, 2018). The lifetime of a smartphone depends on failures and perceived obsolescence (Guillard et al., 2023). Studies in developed countries show that half of the replaced phones are still functioning (Cordella et al., 2020; FNAC Darty, 2023). The main technical failures of smartphones can be found in Cordella et al. (2020) and the supplementary file. Users also keep phones “hibernating”: without using or getting rid of them. Between 282 and 438 million phones are hibernating, in the UK, Germany and France combined (Rizos et al., 2019; Schischke et al., 2021). The battery is the smartphone component with the highest failure rate (42%) and in total, 47% of failures occur during the first two years and 39% the following year (Cordella et al., 2020), highlighting the need for long-lasting batteries for smartphones.

Most portable electronic batteries are currently lithium-ion batteries (LIB) containing lithium cobalt oxide (LCO) in the cathode and graphite in the anode (M. Bielewski et al., 2022). Graphite stability over cycles makes it the preferred choice for the upscaled production. However,

## Page 2

high energy demanding technologies such as e-mobility have driven the research to find alternatives due to graphite's limited theoretical capacity (372 mAh/g) (Peled et al., 1996). Silicon-based anodes are one of the extensively studied batteries since silicon is an earth-abundant element and shows a theoretical capacity almost ten times higher than graphite. However, silicon-based batteries suffer fast capacity decay because of nearly 300% volume changes happening during lithiation/delithiation (Wang et al., 2013). These expansion and contraction drive particle pulverization and loss of electrical contact and extensive solid electrolyte interface formation (Hatchard and Dahn, 2004; Wang et al., 2013). Binders play a critical role in putting the electrode components altogether and maintain the electrical contact. But the state-of-the-art binders cannot withstand the volume changes and polymer chains are broken resulting in particle electrical contact loss. In this regard, self-healing (SH) functionalities into battery electrodes could prolong the life of silicon-based batteries. SH polymeric binders could heal themselves and be capable of recovering the broken polymeric chains ensuring particle contacts (Wang et al., 2013; Yuca et al., 2022).

Few studies have been published on the environmental impacts of silicon-based batteries. The effect of coating 2%-5% silicon onto graphite in the anode does not have a major effect on the environmental performances of batteries with lithium nickel manganese cobalt oxide (LiNi0.8Co0.1Mn0.1O2, NMC811) as cathode active material (Crenna et al., 2021). Introducing 20%-21% silicon with graphite in anodes can significantly decrease the environmental impacts of batteries (Kallitsis et al., 2020; Lavigne Philippot et al., 2023). The use of 60% silicon nanotubes or 78% nanowires in the anode can however increase some environmental impacts compared to NMC-graphite batteries (Deng et al., 2019; Li et al., 2014). No LCA of batteries with silicon nanoparticles was found and studies on silicon-based batteries only include automotive packs (Crenna et al., 2021; Deng et al., 2019; Lavigne Philippot et al., 2023; Li et al., 2014).

Cobalt, copper, lithium, manganese, and nickel are of concern in LIBs because of environmental, social, economic or geopolitical reasons (Amnesty International, 2017; Carrara et al., 2023; Murdock et al., 2021; Thies et al., 2021).

Cobalt metal is a coproduct of nickel or copper except in Morocco and in artisanal mines in the Democratic Republic of Congo (DRC) where it is mined as main product (U.S. Geological Survey, 2024). 74% of cobalt was mined in the DRC in 2023 (U.S. Geological Survey, 2024) where artisanal and small-scale mining (ASM) supplies between 18% and 30% of cobalt (Organisation for Economic Co-operation and Development, 2019). The life cycle environmental impacts of ASM are not known even though health and environmental issues are mentioned in several studies (Elenge-Molayi and De Brouwer, 2010; Kabamba Ngombe et al., 2016; Van Brusselen et al., 2020). The current impact of cobalt production ranges from 4.3 kg CO₂eq/kg (van der Meide et al., 2022), based on Ecoinvent 3.6 cut-off database, to 38 kg CO₂eq/kg (Cobalt Development Institute, 2016), based on industry data collected for 30% of world production of refined cobalt in 2012 (Table 1). A more detailed review of the literature on the environmental impacts of raw materials can be found in the supplementary file.

There are two origins of lithium: brines and hard rocks. Brines are pumped to solar evaporation ponds before being purified, precipitated and dried to obtain lithium carbonate. Current lithium carbonate production from brines impact is between 2.02 kgCO₂eq/kg (Stamp et al., 2012) and 3.97 kgCO₂eq/kg (Ambrose and Kendall, 2019). After mining spodumene, the ore is calcinated at a temperature above 1000 °C and then sulfuric acid digestion can be used to concentrate the ore (Meshram et al., 2014). The discrepancy between studies including lithium carbonate is high: 1.66 kgCO₂eq/kg (Ambrose and Kendall, 2019), and 20.4 kgCO₂eq/kg (Kelly et al., 2021) (Table 1).

Nickel is produced mostly from sulfide ores and in a smaller amount, from laterite ores (Schmidt et al., 2016). The impact on CC of producing nickel is between 6.5 kgCO₂eq/kg (Nuss and Eckelman, 2014) and 22 kgCO₂eq/kg (Van der Voet et al., 2019) (Table 1). Nickel sulfate can be produced from nickel matte during the nickel metal processing route. Secondary data from literature lead to impacts of nickel sulfate between 2.5 kgCO₂eq/kg (Abdelbaky et al., 2023) and 98 kgCO₂eq/kgNi in nickel sulfate hexahydrate (Tijsseling and Whattoff, 2023). There is also a large variability in the results from databases, due to the feedstock composition of primary nickel, the energy mix used in nickel sulfate production and the usage of recycled nickel (Ali et al., 2023).

Silica is extracted from various minerals, such as quartzite (U.S. Geological Survey, 2024). Refining silicon metal is energy-intensive (Carrara et al., 2023) and in batteries, the use of silicon nanomaterials may lead to higher GHG emissions, compared to bulk materials (Ellingsen et al., 2016). The impact on CC of silicon, metallurgical grade (purity of 99%) in Ecoinvent is 10.9 kgCO₂eq/kg, but for nanomaterials, no LCA study providing absolute results was found (Deng et al., 2019; Li et al., 2014; Salieri et al., 2021). Several processes exist to produce silicon nanoparticles: ball milling, chemical/electrochemical etching, low-pressure nonthermal plasma, solution-phase synthesis, laser-induced chemical vapor deposition method and gaseous silane (SiH4) (Kim et al., 2014; Maeng et al., 2021; Nanostructured & Amorphous Materials Inc, 2023). Silicon nanoparticles produced via ball milling from bulk silicon cannot be used alone as anode active material,

## Page 3

Table 1

Overview of the literature on environmental impacts of several raw materials.

| Material          | Source type                  | Location                  | Impact on climate change (GWP100) (kgCO₂eq/kg) | Reference |
|--------------------|-----------------------------|---------------------------|----------------------------------------|-----------|
| Cobalt            | Ecoinvent 3.6 datasets modified | Global                    | 4.3 to 5.3                                | van der Meide et al. (2022) |
| Cobalt            | Primary industrial data       | Mining: Canada, Cuba, Democratic Republic of Congo (DRC), New Caledonia, and Philippines. Refining: Belgium, Canada, DRC, Finland, France, Japan, and Zambia. | 38 | Cobalt Development Institute (2016) |
| Copper            | Primary industrial data collected from sustainability reports. | Australia, Chile, Peru, Argentina, Laos, Papua New Guinea, South Africa, Turkey, Finland, the USA and Canada | 1.1 for hydro-metallurgy to 8.5 for pyrometallurgy | Northey et al. (2013) |
| Copper            | Secondary data from literature   | Global                    | 3.3 to 8.4 for pyrometallurgy 6.2 to 19.5 for hydrometallurgy 2.02 from brine 2.27 from hard rock 3.06 to 5.28 from brine 1.66 to 3.32 from hard rock 2.7 to 3.1 from brine 20.4 from hard rock 6.5 | Giurco et al. (2001) Stamp et al. (2012) Ambrose and Kendall (2019) Kelly et al. (2021) Nuss and Eckelman (2014) Van der Voet et al. (2019) Abdelbaky et al. (2023) Tjisseling and Whattoff (2023) |
| Lithium carbonate | Environmental reports for brine and modified Ecoinvent datasets for ore | Chile, Bolivia, Australia, China | 22 in 2010 | Nuss and Eckelman (2014) |
| Lithium carbonate | Environmental reports, patents and literature | Not mentioned | 2.5 to 19.4 | Van der Voet et al. (2019) Abdelbaky et al. (2023) Tjisseling and Whattoff (2023) |
| Lithium carbonate | Primary industrial data for brines | Chile for brine | 1.66 to 3.32 from hard rock | Nuss and Eckelman (2014) |
| Nickel            | Environmental reports for hard rock | Mining in Australia and refining in China | 2.7 to 3.1 from brine | Kelly et al. (2021) |
| Nickel            | Secondary data from literature   | Global                    | 3.3 to 8.4 for pyrometallurgy 6.2 to 19.5 for hydrometallurgy 2.02 from brine 2.27 from hard rock 3.06 to 5.28 from brine 1.66 to 3.32 from hard rock 2.7 to 3.1 from brine 20.4 from hard rock 6.5 | Giurco et al. (2001) Stamp et al. (2012) Ambrose and Kendall (2019) Kelly et al. (2021) Nuss and Eckelman (2014) |
| Nickel sulfate   | Secondary data from literature   | Global                    | 22 in 2010 | Van der Voet et al. (2019) Abdelbaky et al. (2023) Tjisseling and Whattoff (2023) |
| Nickel sulfate   | Secondary data from literature and own internal database | Canada, Indonesia and China | 2.5 to 19.4 | Nuss and Eckelman (2014) |

Copper is mined from sulfide ores which are processed through pyrometallurgy or oxide ores processed through hydrometallurgy (Northey et al., 2013). According to the processing route, the ore grade and mining country, producing and refining copper emits 1-19.5 kg CO₂eq/kg (Beylot and Villeneuve, 2017; Northey et al., 2013).

due to the volume changes during cycling (Yang et al., 2023).

The differences in environmental impacts of manufacturing battery materials highlight the importance of responsible sourcing, as different processing routes and manufacturing countries may lead to quite different results. Scientific literature is starting to include the variability of the environmental impacts of supply routes of battery materials (Kallitsis et al., 2024; Kelly et al., 2019; Winjobi et al., 2022) but on the anode side, only graphite has been included. Furthermore, trade-offs between impact categories have not been assessed, nor the battery use stage. Finally, cobalt ASM has not yet been investigated.

The main objective of this study is to assess the environmental impacts of a smartphone SH battery, based on data collected from a project developing such a battery. Additionally, a sensitivity analysis is performed including 10 supply routes for: cobalt sulfate, copper, lithium hydroxide, nickel sulfate, and silicon nanoparticles. These routes were chosen to account for different technologies, representing the current or future main supplies, whenever data was available. The goal is to understand the influence of those supply routes on the total life cycle impacts of this battery. The specificity of smartphone batteries is their EoL, which is studied in detail with the European statistics on waste electrical and electronic equipment (WEEE).

2. Materials and method

2.1. Goal and scope

This study is a cradle-to-grave attributional LCA of a 2Ah smartphone SH battery manufactured, used and disposed in Europe. The charger is included in the system boundaries (Fig. 1), as for smartphones, it is provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end-user. Phone assembly, dismantling and EoL are provided to the end

## Page 4

excluded as the focus is on the battery. The use stage includes an extended second use stage, less demanding than the first use stage. This second use stage is assumed to be a change of owner, leading to a change in the usage pattern.

Regarding the EoL, only battery landfilling, incineration and recycling are studied. Recycling includes the avoided production of primary raw materials. Hibernating phones are excluded from the study, due to the uncertainty in their final treatment.

The product environmental footprint categories rules (PEFCR) for batteries recommend an energy-based functional unit (FU). The FU is defined as 1 kWh of electric energy delivered over the battery lifetime. To perform this LCA, brightway 2.4.4, and Ecoinvent cutoff version 3.9.1 are used (Mute1, 2017; Wernet et al., 2016). For transparency and reproducibility reasons, the full life cycle inventory (LCI) is available in a repository (Lavigne Philippot et al., 2024) and in the supplementary file, and can be directly imported into brightway 2. The 16 impact categories from the Environmental Footprint 3.1 are evaluated (Bassi et al., 2023). The SH materials and cell manufacturing are based on the project partners' data.

To evaluate the benefits of SH material, a break-even point is calculated. The delivered energy increase necessary to compensate for the impacts of the additional material E\textsubscript{additional use} is calculated for all categories by solving Equation (1).

\[
I_{\text{SHbat}} + I_{\text{base use}} + I_{\text{additional use}} \leq \frac{I_{\text{notSHbat}} + I_{\text{base use}}}{E_{\text{base}}} \tag{1}
\]

Where \( I_{\text{SHbat}} \) is the environmental impact of the manufacturing and EoL of the SH battery, \( I_{\text{base use}} \) is the environmental impact of the base case use, \( I_{\text{additional use}} \) is the environmental impact of the prolonged use, \( E_{\text{base}} \) is the energy delivered by the battery for the base case, \( E_{\text{additional use}} \) is the energy delivered by the battery during the prolonged use, and \( I_{\text{notSHbat}} \) is the environmental impact of the manufacturing and EoL of the same battery but without SH materials. For this not SH battery, the same manufacturing energy is assumed.

2.2. Life cycle inventory

2.2.1. Materials

The base case materials included in the study use Ecoinvent markets but, for the other supply routes, specific LCIs are drawn or adapted from the literature.

There is no available LCI for cobalt ASM. An LCI for gold ASM is used as a proxy (Valdivia and Ugaya, 2011). Dust emission and ore content are corrected to match the composition of Banza et al. (2018) in the DRC. The following processing steps are retrieved from GREET model (Dai et al., 2018): hydrometallurgical ore processing in the DRC, and cobalt sulfate production in China, and large-scale mining.

Hydrometallurgical and pyrometallurgical production routes for copper from Kuipers et al. (2018) are used.

The inventory from Kelly et al. (2021) is used for the production of lithium hydroxide from brine in Chile and from spodumene mined in Australia and processed in China.

High-pressure acid leaching (HPAL) in Indonesia is modeled from Abdelbaky et al. (2023) and the inventory released in 2021 by the Nickel Institute is used for nickel sulfate, assuming the process is used in Canada (Boonzaier and Gediga, 2021).

The silicon nanoparticles used in this project are manufactured by laser-induced chemical vapor deposition method (Nanostructured & Amorphous Materials Inc, 2023). The manufacturing process is modeled according to Kim et al. (2014), using sulfur hexafluoride (SF\textsubscript{6}) as a photosensitizer. The global warming potential of this gas is one of the highest (25,200 kgCO\textsubscript{2}eq/kg for 100-year time horizon). The 2023 European regulation on fluorinated GHG would only allow the use of fluorinated gases in some sectors (Simões, 2023). Therefore, it is assumed that instead of SF\textsubscript{6} gas, ethylene (C\textsubscript{2}H\textsubscript{4}) is used (D'Amato et al., 2010). The ethylene dataset used has a carbon footprint of 8.6391e-1 kgCO\textsubscript{2}eq/kg (Wernet et al., 2016).

2.2.2. Battery cell manufacturing

In Europe, the expected average factory size is 16 GWh in 2025 and 36 GWh in 2030 (Booekey and Heimes, 2023; Gifford and Howard, 2022; Oritz and Aja, 2023). It is assumed that the cell is manufactured in a 16 GWh facility, with European average electricity mix, and manufacturing energy from a study of a 16 GWh facility is used (Chordia et al., 2021).

The battery under study has a 2Ah capacity and thanks to the high energy density of the anode, the cell contains almost 4 times more cathode slurry than anode slurry (Table 2). The anode consists of silicon nanoparticles, mixed with carbon nanotubes (CNT), polyvinylpyrrolidone and polyaniline/poly(vinyl alcohol) (PANI/PVA)-borax SH polymer. The cathode contains NMC core/shell cathode powder, CNT, polyvinylidene difluoride (PVDF), SH polymer mixed in N-methyl-2-pyrrolidone solvent. The cathode powder is composed of an NMC811 core, coated with an NMC631 shell. The SH polymer heals the cracks of silicon and NMC core/shell cathode. SH polymer forms a thin film on the electrodes for the SH effect, which also reduces the dissolution of transition metal ions from the cathode to the electrolyte. The separator is a Celgard 2500. The electrolyte is LiPF\textsubscript{6} in ethylene carbonate–diethyl carbonate. The charger included in this study is based on the European Power Tool Association study provided in the Annex of the PEFCR.

2.2.3. Use stage

Studies in developed countries show that the first lifetime of smartphones is increasing (Cordella et al., 2020; Proske, 2022; Rizos et al., 2019; Schischke et al., 2021). The maximum was found for France: 4 years (FNAC Darty, 2023). As this study focuses on a technology not on the market yet, it is assumed that for the base use in Equation (1), lifetime is 4 years. For the SH battery, no battery failure is expected, so the lifetime is increased by 58%, based on failure rates previously mentioned (Cordella et al., 2020). As a result, the total lifetime is assumed to be 6.32 years for the SH battery.

The energy use during the lifetime depends on the user's behavior. As the 2Ah capacity is the minimum for current smartphones, it is assumed that the batteries are charged every day with an 80% depth of discharge during the first life, with a 95% charging efficiency, leading to 5.69 kWh/year (Equation (2)). For a less intense use (243 recharges per year), during the second life, the consumption is 3.79 kWh/year. Those values are in the range of the literature: between 2 kWh/year and 7.74 kWh/year, depending on the user profile (Andrae, 2016; Cordella et al., 2021; Ercan et al., 2016; Manhart et al., 2016; Proske, 2022; Proske et al., 2020). As the focus of the study is the battery only, the energy for communication services is excluded. It is assumed that the phone is charged with the current European average mix with a carbon intensity of 362 gCO\textsubscript{2}eq/kWh (Wernet et al., 2016).

| Name | Amount | Unit | Mass share |
|------|--------|------|------------|
| Negative copper current collector | 6.57E-03 | kg | 14.4% |
| Positive aluminum current collector | 2.78E-03 | kg | 6.1% |
| SH cathode slurry | 2.09E-02 | kg | 45.7% |
| SH Si anode slurry | 5.57E-03 | kg | 12.2% |
| Electrolyte | 5.74E-03 | kg | 12.5% |
| Separator | 1.12E-03 | kg | 2.4% |
| Nickel tab | 2.21E-04 | kg | 0.5% |
| Multilayer pouch | 3.10E-03 | kg | 6.8% |
| Market group for electricity, medium voltage | 7.55E-01 | kWh | |
| Market for heat, district or industrial, natural gas | 1.95E-02 | MJ | |
| Market for cooling energy | 1.05E+00 | MJ | |
| scraps of 2Ah SH NMC811-Si pouch cell in >2GWh factory | 4.57E-

## Page 5

### 2.2.4. End of life
Phones that are collected as WEEE and not treated or recovered are assumed to be landfilled (they may be exported to developing countries where they may be landfilled (Rizos et al., 2019)). The landfill rate (LR) is calculated thanks to Equation (3) and statistics on WEEE of small IT and telecommunications equipment (no external dimension more than 50 cm) (Eurostat, 2023).

\[
LR = \frac{C_{2021} - RECO_{2021}}{POM_{2019-2021}}
\]  

(3)

Where \(C_{2021}\) is the mass of WEEE collected in 2021 (t), \(RECO_{2021}\) is the mass of WEEE recovered in 2021 (t), and POM \(2019-2021\) is the average mass of EEE put on the market between 2019 and 2021 (t).

Phones not reported as recovered but not reused or recycled in the WEEE statistics are assumed to be incinerated (Equation (4)). The landfill (9%) and incineration (7%) rates may be high, as between 2% and 5% of users in France and Germany have thrown phones in general waste, but the rates may also reflect the exported phones in developing countries.

\[
IR = \frac{RECO_{2021} - RECY_{2021} - REUSE_{2021}}{POM_{2019-2021}}
\]  

(4)

Where \(RECY_{2021}\) is the mass of WEEE recycled in 2021 (t), and \(REUSE_{2021}\) is the mass of WEEE prepared for reuse in 2021 (t).

The obtained recycling rate (RR) is 52% for Europe (Equation (5)), in line with Rizos et al. (2019) and Ercan et al. (2016).

\[
RR = \frac{RECY_{2021}}{POM_{2019-2021}}
\]  

(5)

The cell is assumed to be recycled through hydrometallurgy, based on the Everbatt 2020 tool (Dai et al., 2019a). Nickel, cobalt and manganese are assumed to be recovered at 98%, copper, aluminum, and lithium at 90%, electrolyte solvents at 50% and silicon at 0%. Those recovery rates are based on commercial process rates retrieved by Dai et al. (2019b). The recovered materials are modeled as avoided primary materials.

### 2.3. Sensitivity
For the raw materials, 10 sensitivity cases are studied for: cobalt sulfate, copper, lithium hydroxide, nickel sulfate and silicon nanoparticles (Table 3). For cell manufacturing and use stage, the manufacturing energy and the charging electricity amount vary by ±10%. For the EoL, the recycling rate is modified, and the landfill and incineration rates are balanced: when the recycling rate is increased by 10%, the landfill and incineration rates are decreased by the same amount.

### 4. Results and discussion
#### 4.1. Base case
All the results are available in the supplementary file. The CC impact in the base case is 0.559 kgCO₂eq/kWhdelivered (Fig. 2), which is more than twice higher than in Lavigne Philippot et al. (2023) which uses the same FU for a silicon-based battery with different system boundaries and application. Comparability with this study is low but no study assessing the impact on CC of a phone battery was found.

| Table 3 | Sensitivity cases | Comp. | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route | Supply route

## Page 6

Regarding cell manufacturing, the anode paste is the major contributor to the impact on CC, even though its weight is lower than the cathode. Silicon production is the main source of the impacts of the anode on CC, abiotic depletion of fossil resources (ADF), freshwater eutrophication (FEU), land use (LU), and particulate matter (PM). It has been observed that nanoscale silicon has a high influence on environmental impacts of batteries (Deng et al., 2019; Li et al., 2014). Oxalic acid used in the NMC active material production is the main hotspot in the manufacturing stage for acidification, marine eutrophication (MEU), terrestrial eutrophication (TEU), ozone depletion (OD), and photochemical ozone formation (POF), but silicon is still relevant. For OD, PVDF used in the cathode is a hotspot. PVDF can be considered as a per- and polyfluoroalkyl substance (PFAS), which impact is still unclear (Rensmo et al., 2023). The future use of these materials is uncertain, due to the proposed European restriction of use (ECHA, 2023). Carbon tetrachloride is the main contributing substance to the manufacturing OD. Although it is a controlled substance by the Montreal Protocol, its use as chemical feedstock is exempt, potentially leading to unanticipated leakages (UNEP, 2023). Freshwater ecotoxicity (FEC) and human toxicity (carcinogenic effects) (HTC) are driven by cathode precursors, mainly nickel acetate. Copper mining and refining dominate HTC. However, non-carcinogenic human toxicity (HTNC) of silicon nanoparticles may be underestimated, as ca. 25% of the impact of 40 nm silicon nanoparticles is due to the direct impact of the nanoparticles (Salieri et al., 2021). This is not accounted in this study, due to the unavailability of characterization factors. Abiotic depletion of minerals and metals (ADmm) is linked with copper, nickel and cobalt mainly at the cell level, nevertheless, the charger has the highest contribution due to the presence of gold in integrated circuits. This result should be put in perspective because the data quality for this component is lower, being only secondary data.

In general, the SH polymer is responsible for 0.3%–8.3% (average 2.4%) of the total impacts (Table 4). Most of the polymer impacts on CC, ADF, FEU, and ionizing radiation (IR) are due to the mixture of PVA and poly(aniline-co-3-aminophenylboronic acid). In the PVA production, the vinyl acetate monomer causes most of these impacts. Regarding acidification, PM, and POF: not only poly(vinyl acetate), but also peroxy-disulfuric acid are hotspots. The use of ethanol is relevant for FEC, MEU, TEU, HTC, HTNC, LU, and water use (WU). To compensate for all the impacts of the additional material with the SH function, the battery would need to deliver 12% more energy over its full lifetime.

Most of the impact on CC, ADF, FEU, MEU and TEU, and POF originates from the use stage, due to fossil based energy in the European mix. With a future mix integrating more renewable energies, those impacts are expected to decrease. WU is linked with electricity production from hydropower and nuclear power. LU is influenced by energy from biomass. The production of refrigerant R134a from the background system is the main substance contributing to the impact on OD. This refrigerant being a hydrofluorocarbon, its production and consumption are being phased out (Van Den Oever et al., 2024).

## Page 7

Table 4 Contribution of the self-healing polymer and break-even point in additional energy delivered (relative to the base case).

| Impact category                  | Contribution | Break-even point |
|-----------------------------------|-------------|------------------|
| Acidification                    | 1.8%        | 3.2%             |
| Climate change                   | 2.2%        | 5.7%             |
| Ecotoxicity: freshwater          | 8.3%        | 12.0%            |
| Energy resources: non-renewable | 1.5%        | 6.0%             |
| Eutrophication: freshwater       | 0.6%        | 3.3%             |
| Eutrophication: marine          | 2.0%        | 2.9%             |
| Eutrophication: terrestrial      | 1.7%        | 2.4%             |
| Human toxicity: carcinogenic     | 2.7%        | 2.7%             |
| Human toxicity: non-carcinogenic | 1.9%        | 4.3%             |
| Ionizing radiation: human health | 0.3%        | 2.5%             |
| Land use                         | 3.6%        | 7.3%             |
| Material resources: metals/minerals | 0.4%        | 1.2%             |
| Ozone depletion                  | 2.5%        | 4.6%             |
| Particulate matter formation   | 3.3%        | 4.8%             |
| Photochemical oxidant formation: human health | 1.9% | 3.0% |
| Water use                         | 3.4%        | 5.6%             |

The total benefits from EoL are one order of magnitude lower than the manufacturing impacts. The benefits of avoiding the production of raw nickel sulfate, cobalt sulfate, lithium carbonate, copper and aluminum are balanced by the impacts of chemical inputs necessary for hydrometallurgical treatment. As silicon is not recycled, in the categories where it contributes more (CC, ADI, FEU, LU and PM), the recycling benefits are between -0.4% and -1.9%. Silicon is not targeted as a material for compulsory recovery in the 2023 European waste batteries regulation (European Parliament council of the European Union, 2023).

4.2. Sensitivity cases

Switching the cobalt sulfate supply route increases all the impacts except HTC and WU (Fig. 3). Cobalt sulfate produced from ASM has an impact on CC 2.7 times higher than the same chemical from large-scale mine, which increases the total impacts of the cell life cycle by 6%. The ore grade of the large-scale cobalt ore is 0.47% (Dai et al., 2018), while it is 0.26% in the artisanal scale dataset (Banza et al., 2018), which explains the difference. Blasting appears to be the main contributor for large-scale mining and diesel for small-scale. As observed by Valdivia and Ugaya (2011), in ASM, diesel consumption is higher than in large-scale mines. The impact of large-scale mining is 15%-96% lower than ASM for ADI, LU, OD, and PM. Nevertheless, this dataset on ASM is a proxy based on gold artisanal excavation, drilling, explosion and extraction which may not fully reflect the local processes in the DRC.

The influence of the copper supply route is lower than cobalt sulfate, as the relative difference with the base case is between -16% and 8%. The tendency is not the same for all categories. The hydrometallurgical route is the worst in 11 categories. The impact of the hydrometallurgical route is driven by the mining stage (blasting and diesel) and the impact of the pyrometallurgical route is driven by the beneficiation step.

Lithium hydroxide supply route from brine can increase the impact on ADmm by 11% but for the other categories, the relative changes to the impacts of the cell life cycle are between -1% and 2%. The impact on CC of lithium hydroxide from brine is 25% lower than from spodumene, as confirmed by Kelly et al. (2021). In all categories except ADmm, the brine route performs better. The brine route process is less energy-intensive than the spodumene route. Most of the impact of the brine route occurs during the lithium carbonate processing and the addition of soda ash to remove magnesium from the brine. In the spodumene route, heat produced from hard coal is the main contributor. This heat is used as fuel for an acid-roasting kiln and steam production. Other energy sources could be used instead of coal to reduce the environmental impacts of lithium hydroxide.

Nickel sulfate is the material that mostly influences the results of acidification, HTC, PM and WU. It is noteworthy that the influence is either positive or negative but, in most categories, nickel sulfate refined in Canada performs better than the Indonesian supply route. Sulfuric acid used in HPAL process is the main source of the impact on acidification, FEC, HTC, ADmm, PM, and POF. While for CC, ADI, HTC, FEU, MEU, TEU, IR, and WU, the use of magnesia, and fossil-based Indonesian electricity mix are also relevant. LU is more influenced by mining wastes (non-sulfidic overburden).

Using silicon nanoparticles instead of metallurgical grade silicon increases the impact on CC by 8%-27%, depending on the photosensitizer used in the process, which is coherent with the literature (Ellingsen et al., 2016). However, the use of ethylene as a photosensitizer can reduce the impacts on FEC, HTC, LU, and OD. The impact on WU is mostly due to silicon tetrahydride, which process of hydrochlorination requires a large amount of cooling water.

A change of 10% in manufacturing energy only changes the total life cycle impacts by less than 1%. This parameter is the least influencing one in the tested sensitivity cases, while it has been seen that the energy mix used to power the cell manufacturing facility is of paramount importance (Winjobi et al., 2022).

The sensitivity case on battery lifetime leads to similar results for all the categories: with a 10% increased lifetime, all the indicators are improved by 1%-9%, compared to the base case. On the other hand, a 10% shorter lifetime, worsens all the indicators by 1%-11%. As the FU is defined as 1 kWh of energy delivered over the product lifetime, the increase in lifetime has a high influence, as it induces an increase in energy delivered. These results highlight the need for long use of products.

A 10% increase in the recycling rate is beneficial for all indicators except OD. However, the effect is much lower than the previous sensitivity case (less than 1% relative change to the base case). The hierarchy

## Page 8

of circular strategies is here confirmed: longer use provides better results than recycling. This conclusion has already been seen for smartphones (Pamminer et al., 2021; Proske, 2022). In this regard, the work on perceived product obsolescence is very relevant (Guillard et al., 2023). Guillard et al. showed that one of the five dimensions of perceived obsolescence is technology, where SH batteries could play a role.

5. Conclusion

This study aims to evaluate the environmental impacts of a smartphone SH battery, based on primary data. The battery under study contains an NMC core/shell cathode active material and silicon nanoparticles in the anode. Both electrodes were prepared with SH polymer to mitigate degradation mechanisms.

Ten supply routes for cobalt sulfate, copper, lithium hydroxide, nickel sulfate, and silicon nanoparticles are included in a sensitivity analysis. Additionally, the sensitivity of the cell manufacturing energy, the use stage and the EoL stage are analyzed.

The results of the 16 impact categories show different contributions, highlighting one of the strengths of LCA: going beyond CC by considering also others impacts. The silicon active material is significant for several categories, and modeling choice of the LCI is important. Nevertheless, the use stage is the primary contributor to the impact on CC, ADf, FEU, MEU and TEU, and POF. The contribution of the SH polymer to the overall environmental impacts is below 3.6% for all the impacts except FEC. This low contribution is promising in terms of potential environmental benefits from prolonging the lifetime of batteries by adding an SH polymer. The cell phone battery industry's interest is to focus on SH batteries and carefully choose raw materials sources through vertical integration of the supply chain, but traceability is a challenge.

The sensitivity cases show that changing the supply route of only one material at a time can have an influence over the full life cycle impacts by up to a factor of 4. This finding raises the question of the use of database market average of raw materials modelling, to capture fully the environmental impacts of batteries. The sensitivity analysis highlights the benefits of increasing the lifetime of the battery for all categories. The battery lifetime is therefore underlined as a paramount parameter. This goes in the opposite direction to the business-as-usual cell phone industry's tendency to release new models yearly. The duration of the software-supporting period offered by manufacturers should also increase. To increase the lifetime of smartphones, design for repairability is of utmost importance. The current EoL treatments do not bring many environmental benefits, due to the recycling rate calculated at 52% for the EU. There is a high uncertainty about the future of hibernating phones, which should be tackled in a separate study. Even though for supply risk reasons increasing collection and recycling rates is essential, on an environmental level, however, it is not the first point to focus on.

CRediT authorship contribution statement

Maeva Lavigne Philippot: Writing – original draft, Methodology, Investigation, Conceptualization. Emre Guney: Writing – original draft, Investigation. Pradeep Kumar Dammala: Investigation. Kamil Burak Dermenci: Writing – original draft. Neslihan Yuca: Supervision. Joeri Van Mierlo: Supervision, Conceptualization. Maitane Berecibar: Supervision, Conceptualization. Maarten Messagie: Supervision.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This project has received funding from the European Union's Horizon 2020 research and innovation programme under grant agreement No 957225.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.144645.

Data availability

The life cycle inventory is available in a repository. DOI: 10.5281/zenodo.12724732.

References

Abdelbaky, M., Schwich, L., Henriques, J., Friedrich, B., Peeters, J.R., Dewulf, W., 2023. Global warming potential of lithium-ion battery cell production: determining influential primary and secondary raw material supply routes. Clean. Logist. Supply Chain 9. https://doi.org/10.1016/j.clscn.2023.100130.

Ali, A.R., Lackner, J., Cerdas, F., Herrmann, C., 2023. Analysis of nickel sulphate datasets used in lithium-ion batteries. Procedia CIRP 116, 348–353. https://doi.org/10.1016/j.procir.2023.02.059.

Ambrose, H., Kendall, A., 2019. Understanding the future of lithium: Part 2, temporally and spatially resolved life-cycle assessment modeling. J. Ind. Ecol. 1–11. https://doi.org/10.1111/jiec.12942.

Amnesty International, 2017. Time to recharge - corporate action and inaction to tackle abuses in the cobalt supply chain.

Andrae, A.S.G., 2016. Life-cycle assessment of consumer electronics A review of methodological approaches. IEEE Consum. Electron. Mag. 5, 51–60. https://doi.org/10.1109/MCE.2015.2484639.

Banza, C., Nkulu, L., Casas, L., Hauifrod, V., De Putter, T., Saenen, N.D., Kayembe-Kitenge, T., Musa Obadia, P., Kyanika, D., Mukoma, W., Lunda Ilunga, J.-M., Nawrot, T.S., Numbi, O.L., Smolders, E., Nemery, B., 2018. Sustainability of artisanal mining of cobalt in DR Congo. Nat. Sustain. 1, 495–504. https://doi.org/10.1038/s41893-018-0139-4.

Bassi, A., Biganzoli, S., Ferrara, F., Amadei, N., Valente, A., Sala, S., Ardente, F., 2023. Updated characterisation and normalisation factors for the Environmental Footprint 3. 1 method. https://doi.org/10.2760/798894.

Belkhir, L., Elmeligi, A., 2018. Assessing ICT global emissions footprint: trends to 2040 & recommendations. J. Clean. Prod. 177, 448–463. https://doi.org/10.1016/J.JCLEPRO.2017.12.239.

Beylot, A., Villeneuve, J., 2017. Accounting for the environmental impacts of sulfide tailings storage in the Life Cycle Assessment of copper production: a case study. J. Clean. Prod. 153, 139–145. https://doi.org/10.1016/j.jclepro.2017.03.129.

Bielewski, M., Pfrang, A., Bobba, S., Kronberga, A., Georgakaki, A., Letout, S., Kuokkanen, A., Mountraki, A., Ince, E., Shtjefni, D., Joanny, G., Eulaerts, O., Grabowska, M., 2022. Clean Energy Technology Observatory: Batteries for Energy Storage in the European Union - 2022 Status Report on Technology Development, Trends, Value Chains and Markets. Publications Office of the European Union, Luxembourg. https://doi.org/10.2760/808352.

Boockey, G., Heimes, H., 2023. Battery cell production [WWW Document]. Batter. News. URL. https://battery-news.de/en/europe-battery-cell-production/.

Boonzaier, S., Gediga, J., 2021. Summary life cycle assessment report: nickel sulphate hexahydrate.

Carrara, S., Bobba, S., Blagoeva, D., Alves Dias, P., Cavalli, A., Georgitzikis, K., Grohol, M., Itul, A., Kuzov, T., Latunussa, C., Lyons, L., Malano, G., Maury, T., Prior Arce, A., Somers, J., Telsnig, T., Veeh, C., Wittmer, D., Black, C., Pennington, D., Christou, M., 2023. Supply Chain Analysis and Material Demand Forecast in Strategic Technologies and Sectors in the EU: A Foresight Study. Publications Office of the European Union, Luxembourg. https://doi.org/10.2760/334074.

Chordia, M., Nordelof, A., Ellingsen, L.A.W., 2021. Environmental life cycle implications of upscaling lithium-ion battery production. Int. J. Life Cycle Assess. 1, 1–16. https://doi.org/10.1007/S11367-021-01976-0.

Cobalt Development Institute, 2016. The environmental performance of refined cobalt. Cordella, M., Alfieri, F., Sanfelix, J., 2020. Guidance for the assessment of material efficiency: application to smartphones. https://doi.org/10.2760/037522.

Cordella, M., Alfieri, F., Sanfelix, J., 2021. Reducing the carbon footprint of ICT products through material efficiency strategies: a life cycle analysis of smartphones. J. Ind. Ecol. 25, 448–464. https://doi.org/10.1111/JIEC.13119.

Crenna, E., Ga

## Page 9

Table 1: Summary of the study's findings on the impact of the COVID-19 pandemic on the global economy and the environment.

## Page 10

energy lithium-ion batteries. Nat. Chem. 5, 1042-1048. https://doi.org/10.1038/NCHEM.1802. Werner, G., Bauer, C., Steubing, B., Reinhard, J., Moreno-Ruiz, E., Weidema, B., 2016. The ecoinvent database version 3 (part I): overview and methodology. Int. J. Life Cycle Assess. 21, 1218-1230. https://doi.org/10.1007/s11367-016-1087-8. Winjobi, O., Kelly, J.C., Dai, Q., 2022. Life-cycle analysis, by global region, of automotive lithium-ion nickel manganese cobalt batteries of varying nickel content. Sustain. Mater. Technol. 32, e00415. https://doi.org/10.1016/j.susmat.2022.e00415. Yang, H., Lin, S., Cheng, A., He, F., Wang, Z., Wu, Y., Zhang, Y., Liu, X., 2023. Recent advances in ball-milling-based silicon anodes for lithium-ion batteries. Energies 16. https://doi.org/10.3390/en16073099. Yuca, N., Kalafat, I., Guney, E., Cetin, B., Taskin, O.S., 2022. Self-healing systems in silicon anodes for Li-ion batteries. Materials 15. https://doi.org/10.3390/MA15072392, 2392 15, 2392.

