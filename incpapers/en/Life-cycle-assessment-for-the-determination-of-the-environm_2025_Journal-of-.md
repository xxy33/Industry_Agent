## Page 1

Life cycle assessment for the determination of the environmental impacts of an advanced large-scale hydrogen storage system from HyCARE EU project

E.S. Alves\textsuperscript{a}, M. Costamagna\textsuperscript{a}, J. Bellosta von Colbe\textsuperscript{b}, J. Barale\textsuperscript{a,c}, E.M. Dematteis\textsuperscript{a,d}, H. Stühff\textsuperscript{d}, T. Stühff\textsuperscript{d}, M. Ante\textsuperscript{e}, R. Bellahcene\textsuperscript{f}, Q. Nouvelot\textsuperscript{f}, C. Luetto\textsuperscript{c}, M. Baricco\textsuperscript{a,1,*} P. Rizzi\textsuperscript{a}

\textsuperscript{a} Department of Chemistry and NIS-INSTM, University of Turin, Via P.Giuria 7, Turin, 10125, Italy
\textsuperscript{b} Institute of Hydrogen Technology, Helmholtz-Zentrum Hereon, Max-Planck-Straße 1, 21502, Geesthacht, Germany
\textsuperscript{c} Tecnodelta S.r.l., Via Francesco Parigi 5H, Chivasso, 10034, Italy
\textsuperscript{d} Stühff Maschinen- und Anlagenbau GmbH, Mercatorstraße 53, 21502, Geesthacht, Germany
\textsuperscript{e} GKN Hydrogen GmbH, Pennefeldsweg 11-15, 53179, Bonn, Germany
\textsuperscript{f} ENGIE Lab CRIGEN, 4 Rue José epine Baker, Stains, 93240, France

ABSTRACT

The urgency to reduce carbon emissions and combat climate change has accelerated the development of renewable energies. Hydrogen can be considered an effective vector for the storage of renewable energies but it still faces challenges for the storage at the solid state in large scale systems. The HyCARE European project proposed the development of a prototype at the solid-state using TiFe0.85Mn0.05 alloy as H₂ carrier. The prototype also presents an innovative thermal energy storage system using phase change material (PCM) that is integrated with the metal hydride tanks. This study evaluates the environmental impacts of prototype's construction, use and End-of-Life (EOL) and propose possible solutions to reduce the environmental impacts. A life cycle assessment (LCA) was performed using a functional unit of storing 46 kg of hydrogen over 50 years. To evaluate the system's environmental impacts, different comparisons were done: i) the Hycare integrated system; ii) the system without the integration of the PCM; iii) a simple reference system for storing gaseous H₂ in tubes. The assessment of the HyCARE system identified the metal hydrides powders, particularly titanium, as primary contributors of the system environmental impacts. Energy necessary to operate the prototype accounts for less than 7% in all impacts, except in 'Resource use (fossil)'. The EOL phase, modelled with recycling and incineration, reduce impacts, primarily in 'Resource use (minerals and metals)'. The LCA assessment indicates that the storing solution with the lower environmental impacts lies in adopting the HyCARE system without the integration of the PCM.

1. Introduction

The increase in global temperature is already causing more frequent and intense extreme meteorological phenomena, endangering not only nature, but also human lives (IPCC, 2023). This highlights the urgency of implementing renewable energies such as solar and wind energy. However, their intermittent production remains a challenge that can be solved by addressing efficient storage solutions. In this perspective, hydrogen offers a clear advantage in that it allows the energy storage without directly contributing to global CO₂ emissions (Holladay et al., 2009). For practical applications, hydrogen storage can take various forms: either under high pressure in its gaseous state or in the liquid state, within high-pressure or cryogenic containers, or in the solid state through specific alloys, known as metal hydrides (MH) (Zhangi et al., 2015). MH-based hydrogen storage systems operate on the principle that certain metals, alloys and compounds can absorb gaseous hydrogen (Reilly and Wiswall, 1974). Moreover, MH provide a high volumetric energy density and a safe way to store hydrogen compared to the gas and liquid (Dematteis et al., 2021; Dornheim et al., 2022; Messa et al., 2023; Osman et al., 2022).

\textsuperscript{*} Corresponding author.
\textsuperscript{1} Current address: Dept. of Chemistry and NIS-INSTM, University of Turin, Via P.Giuria 7 Turin, 10125, Italy.

https://doi.org/10.1016/j.jclepro.2025.145836
Received 22 May 2024; Received in revised form 8 December 2024; Accepted 25 May 2025
Available online 26 May 2025
0959-6526/© 2025 The Authors. Published by Elsevier Ltd. This is an open access article under the CC BY license (http://creativecommons.org/licenses/by/4.0/).

## Page 2

For an efficient uptake and release of hydrogen in solid-state storage systems, it is important to control the heat flow to and from the hydrogen storage tank. During absorption (exothermic reaction), the reaction heat needs to be continuously discharged from the hydride bed to avoid the increase of the temperature of the tank, which would limit the reaction rate (Afzal et al., 2017; Nam et al., 2012). To tackle this problem, the use of heat exchangers for controlling heat flow has been extensively studied (Feng et al., 2018; Li et al., 2015; Wang et al., 2019). However, with this temperature control technology alone, the heat generated during absorption is not recovered, and there is also a need for heat to allow the desorption of hydrogen, resulting in a low energy utilization efficiency in the hydrogen storage system. An alternative method for a more efficient thermal management of the MH system is the use of Phase Change Materials. A PCM is a substance capable of liberating or absorbing a significant amount of heat during its phase transition, providing suitable heat storage (Sharma et al., 2009). Typically, this transition occurs between the solid and the liquid state (Riffat et al., 2015).

Studies that use PCM as a thermal exchange for MH-based hydrogen storage systems demonstrate an improvement in heat flow control (El Mghari et al., 2019; Nguyen et al., 2022; Ye et al., 2022) and practical tests have demonstrated a significant enhancement in the total amount of hydrogen absorbed. This is attributed to the maintenance of MH absorption/release rates over an extended period (Nguyen et al., 2022). Another test involved a tank equipped with a concentric straight tube heat exchanger and a surrounding PCM, facilitating heat transfer during the reaction (Ye et al., 2022) and reducing hydrogen absorption time by 60.2% (El Mghari et al., 2019). Neglecting heat losses, in one case PCM effectively recovers 41.1% of the reaction heat, providing an energy-efficient means of reducing energy consumption in the hydrogen storage system (Ye et al., 2022).

The integrated prototype for stationary energy storage, on which the LCA will be performed, was designed in the frame of the HyCARE European project and it integrates a renewable energy source with an electrolyser for the production of hydrogen that is stored in a metal hydride hydrogen storage system coupled with a PCM system (HyCARE Project, 2020). The PCM captures the heat generated during hydrogen absorption by MH and the harvested heat is subsequently delivered to the MH for the hydrogen desorption. The goal of this paper is to determine the environmental impacts of the HyCARE prototype by LCA. In fact, to determine the impact on the environment of new hydrogen storage technologies is fundamental for the development of an environmentally sustainable low-carbon energy matrix. The HyCARE prototype was ideal, because it was directly constructed and tested during the project providing real data necessary for the LCA assessment.

Life Cycle Assessment is widely acknowledged as a comprehensive methodology for assessing the environmental impacts linked to products and processes. The goal of a LCA is measuring emissions, resource consumption, and the associated effects on health, the environment, and resource depletion linked to goods or services ("products") (Wolf et al., 2010). It encompasses the assessment of inputs, such as materials, energy, and utilities, as well as outputs like products, waste, and emissions, to evaluate the overall performance of a system (Rosenbaum et al., 2018). The methodology focuses on the broader environmental impacts of obtaining goods or services, rather than the operational details of the system itself. Consequently, a detailed operational description of the HyCARE system studied is beyond the scope of this work.

The LCA performed in this work is covering from raw material extraction to processing, manufacturing, distribution, use and end-of-life of the storage system to evaluate the environmental impacts generated and identify areas for possible improvements.

2. Materials and methods

The LCA procedure is internationally standardized by ISO 14040 and 14044 (ISO 14040:2006/Amd 1, 2020; ISO 14044:2006/Amd 2, 2020) and is divided into four interconnected phases, (1) goal and scope definition, that will be described in section 2.1; (2) life cycle inventory analysis; (3) environmental impacts assessment and (4) life cycle interpretation. In this work, the LCA was conducted using the specialized software SimaPro 9.5 with the Ecoinvent 3.8.1 database. The approach to LCA analysis was carried out following the guidelines of the International Reference Life Cycle Data System (ILCD) (Wolf et al., 2010).

2.1. Goal and scope definition of the LCA assessment

The main objective of this analysis is to evaluate the environmental impacts associated with the life cycle of a system that allows the storage of 46 kg of hydrogen, i.e. the capacity of the HyCARE system. The technology used in HyCARE for hydrogen storage is to use a TiFe0.85Mn0.05 alloy, which sorption properties are described in literature (Barale et al., 2022), combined with a PCM system, as mentioned above. Following the ILCD scheme, the objectives pursued in this work are.

- assess the environmental impact associated with the production of the HyCARE system, trying to identify the main hotspots among the materials and solutions adopted to build the system;
- in a subsequent phase, consider both the use phase and the end-of-life scenario of the plant itself;
- assess whether the use of PCM actually allows to reduce the overall environmental burdens compared to the use of heat produced by external sources for the H2 desorption phase;
- compare the HyCARE environmental impacts with the burdens generated by an equivalent storage system, able to store the same amount of hydrogen, as a gas at 30 bar, in simple stainless steel pipes, that was taken as reference system for the comparison of the environmental impacts of the HyCARE system.

The environmental analysis was limited to the storage system only (i.e. production of MH and PCM tanks and accessories), being the main technological novelties. In Fig. 1 a scheme of the boundary of the system is reported (box), and it is evident that commercial technologies (i.e. renewable energy, electrolyser and fuel cell) are not considered for the LCA analysis. The environmental burden attributable to the heating system, which will be used to meet the need for heat expended during the hydrogen desorption phase of the alloy, will also be analyzed (this is the single element physically positioned outside the container).

In Fig. 2 an image of the integrated system is reported, in which it is possible to see tanks containing the MH (top) integrated with the PCM tanks (bottom).

The functional unit for the first part of the analysis, related to the assessment of the impacts generated during the production of the systems is: production of a system capable of storing 46 kg of hydrogen, at a maximum pressure of 30 bar. The selected quantity is related to the demonstrated storage capacity of the HyCARE system during the first tests. Despite the system's storage capacity being 46 kg, the amount of hydrogen useable is less than 46 kg. This is because to supply H2 to the fuel cell, a minimum pressure of 2 bar must be guaranteed from the MH tanks, that corresponds to an amount of approximately 0.14 H2 wt.% remaining absorbed at the solid state in the hydride, resulting in a total amount of 5 kg of hydrogen in the whole HyCARE system. These numbers are extrapolated from the sorption properties determined for the solid-state carrier (TiFeMn) employed in the integrated system (Barale et al., 2022).

The environmental impact categories that will be considered in the analysis are shown in Table 1 and the LCIA (Life Cycle Inventory Analysis) method used is the Environmental Footprint (EF 3.1). In the updated version of the EF method (version 3.1), the Ecotoxicity impact in freshwater has been divided into different components (part 1, part 2, inorganics, organics - p.1, and organics - p.2). Results presented in this

## Page 3

study represent the sum of all these contributions.

The environmental impacts have been evaluated at the level of i) characterization and ii) weighting. The characterization phase allows to quantitatively transform the inventory data within each impact category through “characterization factors” to create “impact category indicators” (as shown in Table 1). The weighting phase entails multiplying the normalized results of each of the impact categories by a specific weighting factor. By employing the normalization factor and weighting in line with the EF 3.1 methodology, the LCA results are presented as a single score, which allows to easily compare the environmental impact and expression of the relative importance of each of the impact categories. Weighted results have the same unit (Pt). The “Pt” scoring method serves as a relative indicator based on the European Eco-Indicator methodology of LCA impact scoring (Frazier et al., 2015). One point (1 Pt) corresponds to the annual environmental load of a European person, being the method focused on Europe These results can be aggregated to create a single score for environmental impacts, facilitating decision making, as it is immediately clear whether a product impact is higher, lower or similar to alternatives.

2.2. Life cycle inventory analysis

This phase of the LCA analysis is related to the collection of all data on the actual input and output flows of the different part, processes and subsystems that form the HyCARE system within the functional unit defined above.

2.2.1. Inventory for the production of the integrated system

Table 2 shows the collected input/output data used to create the inventory that allowed to model the production phase of the HyCARE system. To simplify reading, the data have been grouped according to the subsystems that make up the entire HyCARE system. The information previously indicated regarding the Ecoinvent datasets used to model all inventory data is available in the Supplementary Material.

The life span of the HyCARE system has been considered to be approximately 50 years. During this period, some materials and/or subsystems might be replaced due to natural wear or due to legal requirements. Table 3 reports the expected lifetime of each subsystem.

The hydrogen storage modules can be considered to have a lifetime of 20 years. However, at the 10-year mark, it is necessary to conduct a pressure test in accordance with technical standard UNI 11325-12 for equipment under pressure, which mandates their periodic verification. To prevent the MH contained in the tank from oxidation, it is required, during the inspection, to insert into the tank an inert gas. In this case, the MH tank inspection does not involve the replacement of the alloy because it is not exposed to air. Therefore, the alloy lifespan is equivalent to that of the HyCARE system.

Considering the time necessary for a full charging and discharging of the system and assuming a continuous use of the HyCARE system over 50 years, a total number of absorbing/desorbing cycles is estimated to be 1962. Based on results obtained in the HyCARE project, this value is lower than the number of cycles that the alloy can withstand without suffering an appreciable loss of capacity.

2.2.1.1. Inventory related to the activation phase of the integrated system.

![Fig. 1. Scheme of the system boundary: the analyzed systems are contained in the box.](image)

![Fig. 2. Representation of the HyCARE system and sketch of the design of the MH-PCM module.](image)

## Page 4

Table 2LCA inventory of the components used for the production of the HyCARE system.

| HyCARE subsystem | Materials input | Amount | Unit of measurement |
|------------------|----------------|--------|----------------------|
| Container         | Steel          | 3000   | kg                   |
|                  | Stone wool     | 200    | kg                   |
| 12 Hydrogen storage modules (MH modules) | Stainless steel | 2620  | kg                   |
|                  | Steel          | 10     | kg                   |
|                  | Aluminum       | 90     | kg                   |
|                  | TiFeMn         | 4000   | kg                   |
|                  | Energy for compaction with press | 1200 | kWh |
| 12 PCM modules    | Stainless steel | 1140  | kg                   |
|                  | Aluminum       | 3480   | kg                   |
|                  | Insulation foam (polystyrene) | 144 | kg |
| PCM              | Paraffin        | 3180   | kg                   |
| Heat exchanger    | Stainless steel | 64 | kg |
|                  | Copper         | 17     | kg                   |
|                  | Polyurethane foam | 5 | kg |
| Expansion vessel | Steel          | 20     | kg                   |
| Chiller          | Copper         | 7      | kg                   |
|                  | Aluminum       | 3      | kg                   |
| Pumps and control | Copper         | 1      | kg                   |
|                  | Cast iron      | 60     | kg                   |
|                  | Steel          | 15     | kg                   |
|                  | Polyvinylidene Chloride | 0.30 | kg |
| H₂ pipes         | Stainless steel | 75 | kg |
| Thermal vector fluid pipes | Copper | 100 | kg |
| Actuators/meters/valves | Stainless steel | 68.50 | kg |
|                  | Tetrafluoroethylene | 1.10 | kg |
|                  | Stainless steel | 3.75 | kg |
|                  | Nylon 6,6      | 0.50  | kg                   |
|                  | Water          | 288    | l                    |
|                  | Ethylene glycol | 192 | l                    |

Table 3Estimation of the life span of the subsystems analyzed.

| HyCARE subsystem | Lifetime |
|------------------|-----------|
| Container        | 50 years  |
| 12 MH modules    | 20 years  |
| Alloy            | 50 years  |
| 12 PCM modules   | 50 years  |
| PCM              | 10000 cycles |
| Heat exchanger    | 20 years  |
| Expansion vessel | 50 years  |
| Chiller          | 10 years  |
| Pumps and control | 5 years  |
| H₂ pipes         | 50 years  |
| Thermal vector fluid pipes | 50 years |
| Actuators/meters/valves | 25 years |
| Hand valves      | 50 years  |
| Thermal vector fluid Water 480 l | 5 years |

An important aspect, to be taken into account when environmental burdens are calculated for MH, is the modelling of the activation phase of the alloy. In fact, in order to achieve the desired absorption/desorption of hydrogen, the metal hydride must be subjected to an activation treatment. For the considered \(\text{TiFe}_{0.85}\text{Mn}_{0.05}\) alloy, as described in the article from Barale et al. (2022), the activation treatment requires 3 cycles of hydrogen absorption/desorption at 38 bar and 90 °C. Therefore, the total amount of H₂ required for the complete activation of the whole system is 84 kg and the total heat to be transferred to the MH is 80 kWh. Considering a heat loss of about 28 %, the amount of heat generated by an electric heater to be supplied to the hydride is 110 kWh. These values are summarized in Table 4 to define the total amount of resources required for the activation of the metal hydride at the beginning, and the corresponding inventory data to model the activation phase of the HyCARE system.

Table 4Inventory to model the activation of the metal hydride used in the HyCARE system.

| Input | Ecoinvent dataset | Amount | Unit of measurement |
|-------|------------------|--------|----------------------|
| Hydrogen | Hydrogen, gaseous (GLO) | 84 | kg |
|          | market for hydrogen, gaseous | | |
|          | APOS, U | | |
| Heat transferred to MH | Heat, central or small-scale, other than natural gas (RoW) | 80 | kWh |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | 110 | kWh |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|          | Heat, central or small-scale, other than natural gas (RoW) | | |
|          | operation, solar collector system, Cu flat plate collector, multiple dwelling, for hot water | | |
|          | Heat needed overall for activations | | |
|         

## Page 5

Table 6Different scenarios of hydrogen storage.

| Scenarios | Description |
|-----------|-------------|
| HyCARE HyCARE no PCM | Refers to the HyCARE system modelled Refers to the HyCARE system modelled without both the PCM and PCM modules |

2.4. Inventory of a reference system

The two scenarios examined before were also compared with a simple storage system for hydrogen made only of stainless steel pipes. This reference system was modelled assuming a container filled with stainless steel tubes, where hydrogen is stored as a gas at 30 bar. Only the contribution of the amount of stainless steel necessary to build commercial tubes with the volume necessary to store about 46 kg of hydrogen at 30 bar (see Fig. 3) has been taken into account.

The tanks of the reference system, like the HyCARE system, are not completely emptied; a residual pressure of 2 bar is maintained inside the pipes to ensure the proper functioning of the fuel cell that is working at 2 bar. Considering commercial pipes (length: 6.50 m; external diameter: 15.24 cm; thickness: 0.48 cm), the calculated weight of steel needed to store 46 kg of \( H_2 \) is equal to 22.30 ton (i.e. equivalent to 173 tubes). To determine the total volume occupied by the pipes, a space allowance was considered since they cannot be tightly packed together. It was assumed that they occupy the space of a parallelepiped with a square side measuring 18 cm edge and a length of 6.70 m.

The life span of stainless-steel pipes containing hydrogen was set to 20 years, so these tubes should be replaced 2.50 time during the 50 years considered for the service of the system. The amount of steel reported does not include the contribution of an external container to contain the pipes.

The Ecoinvent dataset used to model the stainless steel used to build the pipes is: steel, chromium steel 18/8, hot rolled {RER} production | APOS, U. For the reference system, no energy consumption was considered in LCA assessment because the electrolyser produces hydrogen at 30 bar, filling directly the pipes at this pressure, so it is unnecessary to provide energy to fill the hydrogen pipes and to extract hydrogen from them.

2.5. End of life - modelling

To carry out a comprehensive evaluation of the entire life cycle of the HyCARE and reference systems, the EOL phase was also modelled. Since the system is mainly made up of recyclable materials, it has been assumed that, at the time of its decommissioning, the HyCARE system will be dismantled, and the main constituent materials will be recycled. The EOL phase was modelled assuming the recycling of iron, steel, titanium, aluminum, copper, and glass-based materials, adapting the datasets reported in the Ecoinvent database (more details are reported in Supplementary Material, section B). The EOL of all the remaining materials, which do not fall into the previous categories, was modelled by assuming an incineration process with heat recovery. The modelling of the recycling phase was carried out by reporting the environmental impacts generated during the recycling treatment itself and the environmental credits obtained from the recovery of the materials. In fact, if it is assumed that the recycling treatment of 1 kg of waste aluminum allows to recover about 1 kg of the same material (a small percentage is always lost along the recycling steps), it can be considered that this ≈1 kg of secondary aluminum can replace the production of the same amount of primary aluminum. In this way, all the impacts associated with the extraction and production of primary aluminum can be counted as credits and their value subtracted from the analyzed system.

3.1. Production phase impact assessment

Fig. 4 shows the obtained environmental impacts associated with the production phase of the HyCARE system, without the activation of system. Each column represents a different impact category and the contribution of all the subsystems making up the entire integrated prototype is indicated by different colors.

Results show how, for almost all impact categories, except for the Resource use (minerals and metals), the main environmental burdens are generated by the production of the “alloy” for hydrogen storage. As for the Resource use (minerals and metals) category, significant environmental burdens are also due to the “thermal vector fluid pipes”. In fact, these pipes are mainly made of copper, which, according to the latest versions of the database (e.g., EcoInvent), results in significant environmental impacts during the production phase. For instance, copper (Copper, cathode {GLO} | electrorefining of copper, anode | APOS, U) exhibits a 613 times greater impact in the Resource use (minerals and metals) category compared to steel (Steel, low-alloyed {RER} | steel production, converter, low-alloyed | APOS, U). This highlights an opportunity to improve the environmental performance of the HyCARE system by substituting copper-based thermal vector fluid pipes with alternative materials, that can offer lower environmental impacts, while maintaining comparable heat exchange performance. The second main cause of impact, in this case common to all categories, is represented by the production of the modules containing the PCM. These impacts originate due to the use of a large amount of aluminum required to build the modules. The third main cause of impact, again for all categories, is due to the production of “MH modules” and it is related to the large amount of stainless steel needed to build the tanks. The impacts generated using the PCM (modelled using a generic paraffin) are relevant only on the category Resource use (fossils). In this case, the reason for this impact is due to the fact that the paraffin is obtained by extraction from fossil resources.

The primary impact of the entire system stemmed from the alloy. Upon analyzing the production of the alloy (composed of TiFeMn), the impacts derive mainly from the use of titanium, as illustrated in the networking diagram shown in Fig. 5. Each box of the diagram represents a process, and the arrows present the flows between the processes (note that the thickness of the line represents the environmental load of the flow according to the EF 3.1 weighting score). The red bars indicate the environmental load generated by each process and its upstream processes. The network diagram only shows the significant impacts. As titanium accounts for 96 % of impacts, the other components do not

## Page 6

appear in the image.

It is easy to note that almost 96% of the impact caused by the alloy derives from the use of "Titanium, triple-melt". The associated environmental burdens are primarily linked to "Magnesium, used in titanium sponge production" and "Titanium tetrachloride", both key components in "Titanium sponge {CH, JP, and RoW}" manufacturing. This process follows the Kroll method, where titanium tetrachloride reacts with magnesium (TiCl4(g) + 2 Mg(l) → Ti (s) + 2 MgCl2(s)) (El Khalloufi et al., 2021). The cause of the impacts is the production of metallic titanium.

A comparison of the impacts generated by the production of the HyCARE system and the generic reference system (i.e. stainless steel pipes) is depicted in Fig. 6. It can be observed that the production of the reference system generates lower environmental impacts for all the considered categories. The LCA analysis for the production of these two different hydrogen storage systems highlights how the solution represented by the use of simple stainless steel pipes has limited environmental impacts. However, it should be noted that, because of the very simple design considered, the impacts obtained for the reference system could be slightly underestimated. In addition, the overall volume occupied by the reference system, for the storage of 46 kg of hydrogen at 30 bar, is higher than that of the entire HyCARE system (i.e. 38 m\(^3\) for the reference system vs 34 m\(^3\) of the HyCARE container).

3.2. End of life impact assessment

In an LCA assessment, the EOL stage is vital for understanding the environmental impacts associated with the disposal or treatment of the product after its use phase. Fig. 7 shows the environmental impacts of the HyCARE system considering, in addition to the production phase, also the EOL. The figure reports, for each category, the impacts associated with the production of the HyCARE system in orange and the impacts generated during the EOL phase in blue. As previously mentioned, the EOL phase has been modelled assuming the recycling of the main materials and the incineration, with heat recovery, for the remaining waste.

The "waste scenario" results show a negative sign because they are not really impacts, but environmental repair; this phase, thus modelled, allows to recover materials and energy, which can replace the demand for similar materials and heat.

Ultimately, if the EOL phase is also considered in the analysis of the HyCARE life cycle, the environmental impact is reduced. The category that most benefits from this reduction is Resource use (minerals and metals), thanks to the recovery of large quantities of ferrous materials, aluminum, titanium, copper and glass; the total impact on this category, thanks to the recovery of materials, is reduced by almost 60%. It should be noted that also the impacts of the reference system undergo a similar reduction thanks to the possibility of recycling the steel that makes up the pipes.

3.3. Comparative and scenario analysis

In order to consider the whole life cycle of the system, results must take into account all phases: production, use and end of life (with reduction of impacts). Fig. 8 reports the detail of the environmental impacts of the HyCARE system along its entire life cycle; the number of abs/des cycles in 50 years is 1962 and the corresponding total amount of hydrogen stored is 80 ton. The results are split in three contributions: system (i.e. the physical storage system and the activation, taking into account all replacements of parts and materials over the 50-years life of HyCARE), energy (i.e. the consumption of electricity to operate the system continuously along 50 years) and EOL (i.e. the modelling of the disposal of the system, with environmental credits, as reported in Fig. 7).

Results indicate that the system, including the activation phase, is primarily responsible for the environmental burdens across nearly all impact categories. In fact, apart for the category Resource use (fossils), almost 90% of the impacts are generated by the physical system. These impacts are caused by the great quantity of materials necessary to build the HyCARE system. The only category for which energy causes a high impact is Resource use (fossils). In this case, almost 50% of the environmental impact is indeed attributed to energy consumption, which is an understandable result if we consider that a large part of the electricity still derives from fossil resources.

As already indicated in Fig. 7, the recycling phase of the materials during the end of the life of HyCARE allows to reduce the environmental impacts, especially on the category Resource use (mineral and metals), with a reduction of as much as 60%.

However, when factoring in component replacements over the 50-year period of use and the system's energy consumption, there is a change in profile "waste scenario". In Fig. 8 it is observed there is an increase in the repair impacts associated with all categories, except Resource use (fossils) with a reduction of 2%.

Table 7 details the system impacts, energy use, and end-of-life (EoL) considerations, as illustrated in Fig. 8, comparing the influence of the PCM in HyCARE system. These findings are noteworthy in terms of energy efficiency, showing that energy consumption in both scenarios is relatively minor compared to the impact from system construction. Although PCM integration achieves a 60% reduction in energy required to operate the system, the environmental burden associated with PCM use results in increased impacts across all evaluated environmental

## Page 7

categories, except for Resource use (minerals and metals). Therefore, while PCM contributes to reduce energy use during the operational phase, its increases the environmental impact of the system, even if modestly.

It can be observed that the impacts generated by the HyCARE system without the PCM “HyCARE no PCM” are lower, for all the categories, except for resource use (minerals and metals). This result indicates that the use of the PCM to recover the heat during \( H_2 \) absorption, reduces energy consumption of 60% during system operation. However, despite the energy savings, the use of PCM increases the environmental burden. It is because, during 50 years of life, it has been estimated that the HyCARE system can perform a limited number of absorption and

## Page 8

### Table 7

Influence of advanced thermal management use on System, Energy, and End-of-Life impacts in the HyCARE System.

| Impact category | Unit | HyCARE System | Energy | EOL | System | HyCARE, no PCM | EOL |
|-----------------|------|----------------|-------|-----|--------|----------------|-----|
| Climate change | kg CO2 eq | 183876,28 | 13943,16 | -26445,76 | 152239,66 | 21101,45 | -22264,54 |
| Photochemical ozone formation | kg NMVOC eq | 709,91 | 41,81 | -115,69 | 594,20 | 74,29 | -103,92 |
| Particulate matter | disease inc. | 0,02 | 0,00 | 0,00 | 0,01 | 0,00 | 0,00 |
| Acidification | mol H+ eq | 1268,91 | 8,27 | -226,86 | 1046,40 | 111,70 | -215,96 |
| Eutrophication, freshwater | kg P eq | 89,62 | 4,48 | -14,86 | 79,45 | 12,01 | -14,34 |
| Ecotoxicity, freshwater | CTUe | 1528697,38 | 82582,88 | -306849,16 | 1151145,28 | 335699,93 | -274619,24 |
| Resource use, fossils | MJ | 2332006,60 | 2090169,83 | -344113,54 | 1811224,40 | 2180021,44 | -238991,44 |
| Resource use, minerals and metals | kg Sb eq | 6,16 | 0,27 | -3,77 | 5,48 | 1,94 | -3,77 |

## Page 9

desorption cycles. So, in this case, the use of PCM to optimize thermal management is not significantly favorable if compared to the direct production of heat from external sources. If the HyCARE system could handle a greater number of cycles, the situation could be different. In fact, in this case, the amount of heat needed to desorb all the hydrogen would be greater (i.e. more environmental impacts), while the amount of PCM would remain constant (i.e. same environmental impacts). As depicted in Table 7, the energy used to operate the system makes a limited contribution to environmental impacts, with the materials used to build the storage system being the primary source of these burdens.

Other studies have found that in hydrogen-based energy storage systems, when hydrogen is produced using renewable energy, the primary environmental impact arises from the construction of the system (Fiaschi et al., 2020; Mostert et al., 2018; Peppas et al., 2021). Consequently, extending the lifespan of these systems significantly reduces their overall environmental footprint (Rossi et al., 2020).

Fig. 9 reports the LCA results of the two considered scenario that was described for the HyCARE systems, as well as the impacts generated by the reference system during its life. The reported values refer to the impacts generated, by the different systems, for the storage of 80 tons of \( \text{H}_2 \) over 50 years of use of the systems. For each category the value of 100% is assigned to the most impacting system and the other results are reported as a percentage of it.

Results reported in Fig. 9 show that for the impact categories Photochemical ozone formation, Eutrophication (freshwater) and Resource use (fossils) the greatest impact is related to the HyCARE system with the use of the PCM modules. The reference system does not show lower values in any categories. In contrast, in the categories Climate Change, Particulate matter, Acidification, Ecotoxicity (freshwater) and Resource use (minerals and metals). This is primarily due to the large quantity of stainless steel required to produce the reference system, which significantly contributes to the environmental impacts in these categories.

It is also crucial to note the volume occupied by the HyCARE system in comparison to the reference system. The stainless steel pipes solution, in fact, necessitates a larger volume to store the same quantity of hydrogen compared to HyCARE. The HyCARE volume can be reduced by two thirds when the PCM is not included in the system, i.e. if the solution "HyCARE, no PCM" is taken into account, not only the lowest environmental burden is observed, but also approximately 60% of the volume is occupied with respect to a simple hydrogen storage as a gas. Therefore, being storage space considered a value, the HyCARE system can be proposed as a possible solution with reduced impact on the environment.

Because the trend of the impacts generated by the analyses systems changes between the various categories considered, in order to really understand which is the most impactful scenario, we used the weighting phase of LCA (Single Score) described in 2.1. Thanks to this type of calculation - which involves multiplying the normalized results of each of the impact categories by a weighting factor - the LCA results are presented as a single score, which allows to easily compare the environmental impact and to express the relative importance of each of the impact category. Fig. 10 reports the impact, as single score, of the three systems previously analyzed. The weighted categories, which make up the single score, are the eight environmental impact categories evaluated so far (i.e., Climate change; Photochemical ozone formation; Particulate matter; Acidification; Eutrophication, freshwater; Ecotoxicity, freshwater; Resource use, fossils and Resource use, minerals and metals).

Results in Fig. 10 confirm that the most impacting system is the Reference system. As previously mentioned, the system does not demonstrate lower values in any of the categories and shows a higher impact in five out of the eight categories, particularly in the category of Resource use (minerals and metals). The "HyCare, no PCM" exhibits limited impact, although the difference between the "HyCare" system with and without PCM is minimal, with less than a 2% variation in the single score. However, despite the small differences in environmental impacts, the HyCare system without PCM is less complex and occupies less volume, which is a crucial factor for hydrogen storage.

The choice of advanced thermal management, particularly with PCM, can be seen as a matter of performance due to differences in how the systems operate. Environmentally, both systems show similar impacts, with the use of PCM in hydrogen storage based on metal hydrides (MH) improving heat flow control. This enhancement leads to an increase in the total amount of hydrogen absorbed and reduces the absorption time (El Mghari et al., 2019; Nguyen et al., 2022; Ye et al., 2022). However, this performance improvement comes at the cost of a larger system size, which undermines one of the primary benefits of this hydrogen storage technology.

Given its compactness, a hydrogen storage system of this scale can be utilized as a charging point for small vehicles such as electric bicycles, electric scooters, and others. It can also serve as an energy support source for stationary storage in buildings with intermittent energy generation, allowing excess energy to be stored for later use, such as in buildings equipped with solar power systems. The compact design of this hydrogen storage system makes it more commercially viable, enhancing its potential for widespread adoption.

However, the model presented does have certain limitations and

## Page 10

simplifications that could potentially influence the system's overall performance. These include the exclusion of energy and utilities required for the construction of components in all three scenarios studied. Additionally, a simplified reference system was used, which may result in lower environmental impacts than those produced by a more detailed and realistic model. In the End-of-Life (EoL) model, some materials, particularly titanium, were assumed to be directed for recycling, but not all the impacts associated with their actual recycling were fully accounted for. Titanium, a key component in the metal hydride alloy, plays a significant role in the environmental impact of the HyCARE system. Despite these simplifications, the results still provide valuable insights, demonstrating the system's potential and the overall quality of the analysis.

3.4. Uncertainty analysis (Monte Carlo)

The results of the LCA analysis were enriched by carrying out an uncertainty analysis of the data at the inventory level. The Pedigree matrix was applied to estimate the uncertainty caused by temporal, geographical and technological gaps (Ciroth et al., 2016). This analysis was applied to the scenario named: “HyCARE”. Based on the uncertainty of the inventory data, expressed as a probability distribution, the Monte Carlo function, created thanks to the SimaPro software, was performed with 1000 iterations at a significance level \(\alpha = 0.05\).

Fig. 11 reports the normalized impacts of the system “HyCARE”, for the storage of 80 tons of H₂ over 50 years of use, with the associated uncertainty. The used normalization factors make it possible to compare the value of the impacts generated by the system analyzed with the impacts generated by a European citizen over a year. The normalization makes it possible to view all the impact categories in a single graph and also to have a better perception of which are the categories for which the most marked impacts are generated.

Fig. 11 illustrates that the storage of hydrogen using the HyCARE system generates the most significant impact on categories such as Eutrophication (freshwater), Resource use (fossils), and Resource use (minerals and metals). The categories with the highest uncertainty in results are Particulate Matter, Eutrophication (freshwater), and Ecotoxicity (freshwater). Although the Resource use (minerals and metals) category shows a high impact, resulting in a significantly large uncertainty bar, its uncertainty does not exceed that of the other categories analyzed. The Photochemical Ozone Formation category presents the lowest uncertainty, followed by Resource Use (minerals and metals) and Resource Use (fossils).

4. Conclusions

This study assesses the environmental impacts throughout the life cycle (production, use, disposal) of a hydrogen storage system, focusing on a metal hydride (MH) technology using a TiFeMn alloy as the hydrogen carrier. To optimize heat management, the system is integrated with a thermal storage component utilizing PCM.

The production phase emerges as the primary contributor to environmental impacts, mainly due to the significant raw material needs of the HyCARE system, particularly the alloy. Using PCM for energy conservation does not notably reduce environmental impacts, as the system operates at low energy consumption (30 bar, 55 °C). Additionally, the

![Fig. 10. Single score results of the life cycle of the HyCARE system and comparison of different scenarios for the storage of hydrogen.](image-url)

## Page 11

production of PCM has a larger environmental impact than the system's energy use. The end-of-life (EOL) phase highlights the impact reduction achieved by recycling materials, cutting Resource use (minerals and metals) impacts by up to 60%. Comparative LCA shows that the HyCARE system without PCM slightly outperforms the system with PCM, although both are viable options for hydrogen storage. The choice to use or not use advanced thermal management may be based on technical reasons, rather than environmental performance. The reference system, however, has the highest environmental impacts due to its larger storage volume and greater material requirements. Sensitivity analyses indicate high confidence in most impact categories, except for Eutrophication (freshwater) and Resource use (fossils). Although the findings of the analysis can help in choosing a strategy for hydrogen storage, the scale of hydrogen storage should be expanded, since the implementation of an energy transition based on hydrogen as a low-environmental-impact energy carrier, the prototype studied has insufficient storage volumes to meet real-world demands. Further studies on storage methods and large-scale systems should be conducted to support a more sustainable energy transition.

**CRediT authorship contribution statement**

E.S. Alves: Writing – review & editing, Investigation. M. Costamagna: Writing – original draft, Methodology, Investigation. J. Bellosta von Colbe: Writing – review & editing, Investigation. J. Barale: Investigation. E.M. Dematteis: Writing – review & editing. H. Stühff: Resources. T. Stühff: Resources. M. Ante: Writing – review & editing, Resources. R. Bellahcene: Resources. Q. Nouvelot: Resources. C. Luetto: Resources. M. Baricco: Writing – review & editing, Supervision, Project administration, Funding acquisition. P. Rizzi: Writing – review & editing, Supervision, Conceptualization.

**Declaration of competing interest**

The authors have no competing interest to declare.

**Acknowledgements**

The project leading to this publication has received funding from the Fuel Cells and Hydrogen 2 Joint Undertaking (JU) under grant agreement No 826352, HyCARE project. The JU receives support from the European Union's Horizon 2020 research, Hydrogen Europe, Hydrogen Europe Research, innovation programme and Italy, France, Germany, Norway, which are all thankfully acknowledged. MB and PR acknowledge support from the Project CH4.0 under the MUR program "Dipartimenti di Eccellenza 2023–2027" (CUP: D13C22003520001).

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2025.145836.

**Data availability**

Data will be made available on request.

**References**

Afzal, M., Mane, R., Sharma, P., 2017. Heat transfer techniques in metal hydride hydrogen storage: a review. Int. J. Hydrogen Energy 42, 30661–30682. https://doi.org/10.1016/j.ijhydene.2017.10.166. Barale, J., Dematteis, E.M., Capurso, G., Neuman, B., Deledda, S., Rizzi, P., Cuevas, F., Baricco, M., 2022. TiFe0.85Mn0.05 alloy produced at industrial level for a hydrogen storage plant. Int. J. Hydrogen Energy 47, 29866–29880. https://doi.org/10.1016/j.ijhydene.2022.06.295.

Ciroth, A., Muller, S., Weidema, B., Lesage, P., 2016. Empirically based uncertainty factors for the pedigree matrix in ecoinvent. Int. J. Life Cycle Assess. 21, 1338–1348. https://doi.org/10.1007/s11367-013-0670-5. Dematteis, E.M., Barale, J., Corno, M., Sciullo, A., Baricco, M., Rizzi, P., 2021. Solid-state hydrogen storage systems and the relevance of a gender perspective. Energies 14, 6158. https://doi.org/10.3390/en14196158. Dornheim, M., Baetcke, L., Akiba, E., Ares, J.-R., Autrey, T., Barale, J., Baricco, M., Brooks, K., Chalkiadakis, N., Charbonnier, V., Christensen, S., Bellosta von Colbe, J., Costamagna, M., Dematteis, E., Fernández, J.-F., Gennett, T., Grant, D., Heo, T.W., Hirscher, M., Hurst, K., Lototskyy, M., Metz, O., Rizzi, P., Sakaki, K., Sartori, S., Stamatakis, E., Stuart, A., Stubos, A., Walker, G., Webb, C.J., Wood, B., Yartys, V., Zoulias, E., 2022. Research and development of hydrogen carrier based solutions for hydrogen compression and storage. Progress in Energy 4, 042005. https://doi.org/10.1088/2516-1083/ac7cb7. El Khalloufi, M., Drevelle, O., Soucy, G., 2021. Titanium: an overview of resources and production methods. Minerals 11, 1425. https://doi.org/10.3390/min11121425. El Mghari, H., Huot, J., Xiao, J., 2019. Analysis of hydrogen storage performance of metal hydride reactor with phase change materials. Int. J. Hydrogen Energy 44, 28893–28908. https://doi.org/10.1016/j.ijhydene.2019.09.090. Feng, P., Wu, Z., Zhang, Y., Yang, F., Wang, Y., Zhang, Z., 2018. Multi-level configuration and optimization of a thermal energy storage system using a metal hydride pair. Appl. Energy 217, 25–36. https://doi.org/10.1016/j.apenergy.2018.02.138. Fiaschi, D., Manfrida, G., Petela, K., Rossi, F., Sinicropi, A., Talluri, L., 2020. Exergoeconomic and environmental analysis of a solar integrated thermo-electric storage. Energies 13, 3484. https://doi.org/10.3390/en13133484. Frazier, R., Jin, E., Kumar, A., 2015. Life cycle assessment of biochar versus metal catalysts used in syngas cleaning. Energies 8, 621–644. https://doi.org/10.3390/en8010621. Holladay, J.D., Hu, J., King, D.L., Wang, Y., 2009. An overview of hydrogen production technologies. Catal. Today. https://doi.org/10.1016/j.cattod.2008.08.039. HyCARE Project, 2020. HyCARE project hydrogen CArrier for renewable energy storage. https://hycare-project.eu/ accessed 4.9.24. IPCC, 2023. Climate Change 2023: Synthesis Report. Contribution of Working Groups I, II and III to the Sixth Assessment Report of the. Intergovernmental Panel on Climate Change, Geneva. https://doi.org/10.59327/IPCC/AR6-9789291691647. ISO 14040:2006/Amd 1, 2020. Environmental Management E life Cycle Assessment and Principles and Framework - Amendment 1. ISO 14044:2006/Amd 2, 2020. Environmental Management - Life Cycle Assessment - Requirements and Guidelines. Li, H., Wang, Y., He, C., Chen, X., Zhang, Q., Zheng, L., Yang, F., Zhang, Z., 2015. Design and performance simulation of the spiral mini-channel reactor during H2 absorption. Int. J. Hydrogen Energy 40, 13490–13505. https://doi.org/10.1016/j.ijhydene.2015.08.066. Messa, A.R., Quesnel, S., Bellosta, J.M., Mirko, A., Stühff, H.H., Luetto, C., Baricco, M., 2023. Risk management in a containerized metal hydride storage system. In: Carcassi, N., Bénard, P. (Eds.), 10th INTERNATIONAL CONFERENCE ON HYDROGEN SAFETY (ICHS 2023). HySafe and the RQEI, Quebec, pp. 1468–1479. Mostert, C., Ostrander, B., Bringezu, S., Kneiske, T.M., 2018. Comparing electrical energy storage technologies regarding their material and carbon footprint. Energies 11, 3386. https://doi.org/10.3390/en11123386. Nam, J., Ko, J., Ju, H., 2012. Three-dimensional modeling and simulation of hydrogen absorption in metal hydride hydrogen storage vessels. Appl. Energy 89, 164–175. https://doi.org/10.1016/j.apenergy.2011.06.015. Nguyen, H.Q., Mourshed, M., Paul, B., Shabani, B., 2022. An experimental study of employing organic phase change material for thermal

## Page 12

Data System (ILCD) Handbook - General Guide for Life Cycle Assessment - Detailed Guidance. Luxembourg. Ye, Y., Lu, J., Ding, J., Wang, W., Yan, J., 2022. Performance improvement of metal hydride hydrogen storage tanks by using phase change materials. Appl. Energy 320, 119290. https://doi.org/10.1016/j.apenergy.2022.119290.

