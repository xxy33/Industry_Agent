## Page 1

A comparative life cycle assessment on four waste-to-energy scenarios for food waste generated in eateries

Huanhuan Tong\textsuperscript{a}, Ye Shen\textsuperscript{a,b}, Jingxin Zhang\textsuperscript{a}, Chi-Hwa Wang\textsuperscript{a,b}, Tian Shu Ge\textsuperscript{c}, Yen Wah Tong\textsuperscript{a,b,}

\textsuperscript{a} NUS Environmental Research Institute, National University of Singapore, 1 Create Way, Create Tower, #15-02, Singapore 138602, Singapore
\textsuperscript{b} Department of Chemical and Biomolecular Engineering, National University of Singapore, 4 Engineering Drive 4, Singapore 117585, Singapore
\textsuperscript{c} Institute of Refrigeration and Cryogenics, Shanghai Jiao Tong University, Key Laboratory of Power Mechanical Engineering, 800 Dongchuan Road, Shanghai 200240, China

H I G H L I G H T S

• Table FW has more putrescible fraction and fewer impurities than kitchen FW.
• Three anaerobic digestion scenarios are compared with incineration practice.
• AD followed by composting digestate is best in most of the impact categories.
• AD followed by gasifying digestate outputs the largest electricity.
• Gas engine emission, and water consumption should be lowered.

A R T I C L E I N F O

Keywords:
Food waste
LCA
Incineration
AD
Gasification

A B S T R A C T

A life cycle assessment (LCA) was conducted to determine the best solution for dealing with the food waste (FW) generated in Singapore eateries. Since the representativeness of the life cycle inventory (LCI) data determined the overall quality of the LCA, this study made a significant endeavor to capture the local specificities, such as waste composition, water supply and treatment plant operation. Characterization data showed that eatery FW from Singapore contained 16% non-biodegradable impurities (such as plastic and metal) and a higher methane generation potential was found in FW from the dining table than in FW from the kitchen. Based on the FW chemical element composition, mass balances were established for the four examined scenarios, including incineration (Inci), anaerobic digestion (AD) followed by composting (ADcom), AD followed by incineration (ADinci) and AD followed by gasification (ADgas). Because of the environmental benefits from compost production in addition to electricity generation, ADcom outperformed other scenarios in all impact categories except \textit{Eutro} (eutrophication), \textit{GW} (global warming) and \textit{POC} (photochemical ozone creation). The best score of \textit{GW} was observed in ADgas, mainly ascribed to the highest electricity output and the carbon sequestration of biochar. The disadvantages of the AD scenarios in \textit{Eutro} and \textit{POC} were associated with NOx and CO emissions from the biogas engine. Finally, the sensitivity analysis demonstrated that better environmental profiles could be achieved if improvements can be made by minimizing water usage, mitigating gas engine pollution, and diverting as much FW as possible from incineration plants to AD plants. However, based on the local context, source separation was not an urgent issue for improving the sustainability of eatery FW management.

1. Introduction

The shortage of fossil fuel and the growing concern of global warming have sparked a great development of renewable biofuel applications worldwide. The first-generation biofuels (biodiesel, bioethanol and biogas from food crops) have been criticized for their threat to biodiversity and competition with the food industry [1]. To overcome these disadvantages, the second-generation biofuels source the feedstock from cheap and abundant nonfood biomass, such as agricultural and forest residues, aquatic biomass and urban biowaste [2]. Among the plethora of urban biowaste (such as animal manure and horticulture waste), food waste (FW) is of paramount importance, because it is generated in significant quantities at the relatively stable rate year-round, thus making it a reliable renewable energy source.

\textsuperscript{a} Corresponding author at: Department of Chemical and Biomolecular Engineering, National University of Singapore, 4 Engineering Drive 4, Singapore 117585, Singapore.
\textsuperscript{b} E-mail address: chetyw@nus.edu.sg (Y.W. Tong).

https://doi.org/10.1016/j.apen.2018.05.062
Received 16 January 2018; Received in revised form 9 May 2018; Accepted 15 May 2018
Available online 31 May 2018
0306-2619/ © 2018 Elsevier Ltd. All rights reserved.

## Page 2

In view of environmental and economic performances, anaerobic digestion (AD) is a more sustainable treatment method for FW, which is putrescible and high in water content. Previous studies have demonstrated that FW converted by AD outputs 1–2 times more electricity than incineration [3], occupies much less land space than landfilling [4], and significantly reduces acidification and eutrophication impacts compared to composting [5]. The produced biogas after cleaning can be used directly as gaseous fuel to produce heat and/or electricity [6,7], or be upgraded to biomethane for injection to the gas network serving as a transport fuel [8]. After digestion, there is still a considerable amount of organic matter left in the residue (digestate), which contains both undegraded and nondegradable organic compounds as well as nutrients. To further stabilize the residue and recover the nitrogen, phosphate and potassium (NPK) nutrients, one option is to separate the digestate into a liquid and a solid fraction, the latter being composted to obtain a stable and nuisance-free soil conditioner [9]. In addition to traditional thermal conversion by incineration, digestate gasification has been recently promoted as a promising biomass treatment technology [10,11]. On the one hand, gasification could harvest the remaining energy embedded in the carbonaceous digestate in the form of the combustible syngas that mainly consists of \(CO_2\), \(H_2\), \(CO\), and \(CH_4\) [7,12]. On the other hand, gasification reserves the nutrient content left in the digestate in its solid byproduct – biochar, which in agricultural application is proven to increase crop productivity by improving the soil quality [13,14]. Although successful operation has been reported for gasifying the digestate of the FW-AD system [10,15], there is only a limited side-by-side comparison between gasification and other digestate treatment options from the life cycle perspective.

The life cycle perspective seeks to extend the focus beyond the physical boundaries of a waste treatment facility and takes into account the upstream and downstream processes to avoid problem shifting from a waste area to other environmental aspects (such as air or water). The life cycle assessment (LCA) is widely accepted international tool to transpose life cycle perspective principles into a quantitative framework [16]. It seeks to quantify all relevant emissions, consumed/depleted resources, and the related environmental and health impacts associated with the full waste management cycle [17]. The LCA results complement techno-economic measurements and help decision makers determine which strategy to use to achieve a high level of sustainability and identify the weak points and main areas needing potential improvements [18,19]. The reliability of LCA depends on the robustness of the inventory data [20]. Instead of relying on generic or average secondary data, researchers make great efforts to collect and develop the location and process specific data [2,21]. For FW specific LCA, the basic step in data collection is to quantify the target waste stream and identify its intrinsic properties (such as heating value, element content and biogas generation potential), which have strong influences on determining the optimal strategy. Compared with household FW, eatery FW has a higher level of purity, which reduces the stress on pre-treatment and creates fewer challenges for the following treatment process [22]. Thus, higher priority should be given to eatery FW for diversion from incineration/landfills to an AD plant for better energy and resource production. Eatery FW could be classified into two types. One is table FW, referring to the food residue (organic fraction) left on the food plate and other food-related impurity fractions, such as disposable chopsticks, source dip dishes, tissues, wet wrappers, straws, glass bottles, and plastic bags. The other type is kitchen FW, representing food-related pre-consumer waste that inevitably occurs during the food preparation process, such as non-edible food portions (e.g., peels, roots of vegetables, chicken bones) and food-related impurities (e.g., wrapping paper, plastic, can, and carton). These two types of FW have different features, which may lead to different environmental impacts and benefits during treatment. However, to our knowledge, few studies have characterized the details of these two types of FW and investigated their influences on the choice of treatment technology.

Using Singapore context as an example, the current study conducted FW-specific LCA to determine the extent to which the proposed integration of AD and gasification is environmentally friendly and sustainable by comparing it with direct incineration and other AD strategies (AD followed by compost or incineration). First, the waste samples from two food courts were collected to capture the properties of table and kitchen FW. Then, a mass balance was established for each scenario. Substantial data were collected in this study to thoroughly model the complex treatment system and, at the same time, reflect the local specificities. The full dataset available in the 25-page Supplementary Materials provides not only a highly clear and reliable report of this LCA work but also a great reference for other similar LCA studies. The results were interpreted in a way to assist the local waste manager to identify ways of minimizing the adverse impacts and maximizing the sustainability of waste management. Thus, this work adds to and extends existing LCA practices in several ways: (1) quantifying the environmental profile of gasifying AD digestate and identifying the main environmental bottlenecks for large-scale application; (2) characterizing the compositional differences between kitchen FW and table FW.

## Page 3

and assessing whether the separate handling of these two FW streams is more environmentally appreciated; and (3) illustrating how the LCA results help decision makers understand the effects of site- and technology-specific factors on the environmental contribution of the waste-to-energy systems so that they can be implemented sustainably.

2. Materials and methodologies

With limited natural resources, Singapore relies heavily on imported fuels and according to national energy statistics more than 95% of the grid electricity was generated from imported natural gas in 2015 [23]. To diversify the fuel mix and increase energy independence, Singapore is seeking more indigenous sustainable energy sources. Leading a busy life, more than half of the Singapore residents choose to eat out on a regular basis at local eateries (including food courts, hawker centers, eating houses, canteens and restaurants) [24]. These eateries are the major sources of cooked FW (table FW) and food preparation waste (kitchen FW). Therefore, the Singapore national environmental agency (NEA) would like to divert earty FW from incineration to an AD plant as an important step to increase the share of renewable energy in the national power supply. Prior to making this large-scale shift, this LCA study was conducted to understand the environmental advantages and disadvantages of the different AD strategies and to provide guidance on the selection and implementation of the management strategies.

2.1. Characterization of food waste from eatery places

FW was sampled from two eating houses in the Singapore high-rise public housing area. Sample collection was conducted during the working hours (6 am to 11 pm) over one day for each place. Researchers recovered all wastes generated on the dining table and in the kitchens separately. Over one sampling day, approximately 1000 people were served meals at each place, including the number of people who ate there and those who packed their food away. The exact number was continuously counted by members of the author's research team.

For each place, approximately 60 kg of table FW and 90 kg of kitchen FW were transferred back to the lab and subsequently manually separated into an organic putrescible fraction, plastic, metal, milk-carton or similar materials, wood, glass and others (mainly textiles). The wet weight and water content were recorded for each type of substance. The manual separation of table FW and kitchen FW was conducted separately for each eating house. Moreover, a representative sample was obtained for the organic putrescible fraction of each kitchen waste and table waste sample. The resulting four organic samples were subject to freeze-drying to evaporate the moisture before grinding in the ball mill. Element (such as CHNOS and heavy metal) and component (such as carbohydrate and lipid) analyses were conducted on the four dried sample powders. The average values for the samples from the two eating houses were reported under the categories of kitchen and table FW.

2.2. Goal and scope definition of the LCA study

The goal of this LCA was to evaluate the environmental performances of 3 AD scenarios with various digestate treatments for disposing FW generated in Singapore eateries. The target audiences were governmental-level organizations that requested the identification of a less impactful waste management system.

In this study, the functional unit (FU) was defined as the treatment of the amount of waste produced by food eateries daily in Singapore: 1000 tonnes of FW estimated in Section 3.1. The evaluated system consisted of all the activities required to manage the waste from the time it was sent out for collection to the final disposal of all solid residues. The following four waste conversion scenarios were assessed: incineration (Inci), AD followed by digestate composting (ADcom), AD followed by digestate incineration (ADinci), and AD followed by digestate gasification (ADgas).

2.3. Life cycle inventory

The description of each scenario is presented in this section, and the calculation details could be found in the Supplementary materials. For illustration purpose, Fig. 1 drafts the system boundary of the Inci and AD scenarios, and Fig. 2 shows the mass flow of the AD process. The main input and output flows are tabulated in Table 1 for easy comparison.

2.3.1. Business-as-usual scenario: incineration (Inci)

The waste from eateries was disposed in plastic bags, collected and transported together with other municipal solid waste (MSW) to incineration plants. This scenario corresponded to the current management in Singapore. The estimated distance travelled by the collection truck from the waste generation point to incineration plant was 25 km [25,26], and the average garbage load was 5.0 t based on the record

Fig. 1. System boundaries for incineration scenario (a) and AD scenarios (b).

## Page 4

Table 1 Summary of data inventory in incineration and anaerobic digestion scenarios for treating 1000 t earty FW.

|                        | Incineration | Digestion | Rejects | Digestate treatment | Composting | Incineration | Gasification |
|------------------------|--------------|-----------|---------|---------------------|------------|--------------|---------------|
| **Input**              |              |           |         |                     |            |              |               |
| Resource (t)          | 16.78 t Lime | 296 t Water | 4.01 t Lime | 0.60 t Diesel | 12.67 t Lime | 4.22 t Lime |               |
| Parasitic Electricity (GJ) | 266.00 | 142.60 | 71.34 | 9.56 | 142.56 | 84.38 |               |
| **Air emission (kg)** |              |           |         |                     |            |              |               |
| CO (kg)               | 52.99       | 439.46    | 18.17  | –                 | 18.72      | 88.79      |               |
| Dioxin (kg)           | 3.05E-07    | 1.65E-09  | 1.05E-07 | –                 | 1.08E-07   | 8.21E-10   |               |
| NOx (kg)              | 153.30      | 347.82    | 44.52  | –                 | 63.95      | 83.55      |               |
| N₂O (kg)              | 7.60        | 2.76      | 0.85   | 82.21             | 4.82       | 1.30       |               |
| NMVOC (kg)            | 0.89        | 17.22     | 0.12   | 3.08              | 0.64       | 0.97       |               |
| PAH (kg)              | 5.89E-05    | 7.23E-06  | 8.01E-06 | 0                 | 4.25E-05   | 2.37E-06   |               |
| SO₂ (kg)              | 5.00        | 32.72     | 0.73   | –                 | 3.39       | 0.92       |               |
| NH₃ (kg)              | 4.75        | –         | 0.53   | 53.66             | 3.01       | –          |               |
| CH₄ (kg)              | –           | 747.30    | –       | 1528.52            | –          | 6.28       |               |
| Benzene (kg)           | –           | –         | –       | –                 | –          | 1.77       |               |
| **Output**            |              |           |         |                     |            |              |               |
| Gross Electricity (GJ) | 722.38 | 688.76 | 274.14 | –                 | 136.40     | 193.19     |               |
| Others               | 97.77 t Ash | 396 t Digestate | 45.34 t Ash | 225 t Compost | 51.14 t Ash | 17.71 t Ash |               |
| Carbon fixation (t CO₂) | – | – | – | 15.36 | – | 29.04 |               |

a It refers to the incineration of rejects.  
b It includes the activities of pretreatment, digester bioconversion and dewatering of digestate in AD plants.

## Page 5

from local plant [27]. Emissions from transportation vehicle were calculated according to Euro IV emission standard [28].

The environmental burdens from incineration of FW were mainly associated with the following four outputs: bunker leachate, air emission, bottom ash, and fly ash. MSW was usually stored in the bunker for 3–5 days before feeding into the incinerator. During storage, the 263 L bunker leachate was assumed to be generated for 1 tonne eatery FW, as it has been found in literature that 313 L leachate could be produced for 1 tonne organic fraction (details shown in Table S2). Before discharged into the environmental water body, the bunker leachate was subjected to onsite treatment followed by further purification in local wastewater treatment plant (WTTP). Since no data was available on wastewater treatment from local incineration plant, the bunker leachate treatment was just modelled following the typical treatment in local WTTP as described by Ng et al. [29]. The flue gas was passed into an electrostatic precipitator for fly ash separation and then dry scrubber where lime powder was injected to remove acidic gas (such as HCl and SOx) and some heavy metal. The lime usage of 16.8 kg per tonne FW was calculated based on the amount of element precipitated into fly ash in local operating condition. The catalytic bag filter was installed at the end for the control of dioxin/furan before the exhaust gas was discharged into the atmosphere. Waste-specific air emissions were calculated by multiplication of waste composition data (Table S1) and transfer coefficients to air [30]. For the process-specific air emissions (e.g. dioxins, CO, and particles), site-specific data from local plant were given the first priority.

Apart from partitioning into bunker leachate and exhaust gas, the left portion of elements in the incoming waste were transferred to solid residues, including bottom ash, boiler and economizer ash, and air pollution control (APC) residues. The solid residues were either quenched or sprayed with water to end up with the water content around 17% by weight [31]. The wetted solid residues were transferred by truck with a carrying capacity of 20 t [27] for a distance of 10.9 km (average distance from four Singapore incineration plant) to Tuas Marine Transfer Station (TMTS) and then delivered to the offshore Semakau landfill by diesel-powered barge with a carrying capacity of 8000 t for a distance of 30 km [32]. Emissions from barge were calculated according to Ecoinvent dataset of “the waterway freight transport by barge” [28]. The amount of metal dissipated into leachate was calculated based on leaching test acceptance criteria for landfill disposal of industrial waste set by NEA [32]. As the floating wastewater treatment plant in Semakau landfill phase II was estimated to be able to remove 70% of metal from the leachate [32], only 30% of the metal initially dissolved in the leachate would be discharged into the sea water.

2.3.2. Scenario 1-AD followed by digestate composting (ADcom)

Eatery FW was collected separately by the same type of garbage compactor trucks in scenario Inci and transported to a centralized AD plant with a daily treatment capacity of 1000 tonnes. The AD process followed the procedures adopted by the Singapore-based company IuT Global Pte. Ltd., which operated from 2007 to 2011. Once delivered to the plant, the FW was first fed into a bag breaker to release the bagged waste. The following screener could reject large piece of plastic and non-biodegradable materials, such as glass bottle and metal can. Thereafter, the anaerobic digestion of organic slurry (ADOS) mill, a patented wet mill of IuT, was employed to reduce particle size of the waste. The slurry with the water content around 92% [33] leaving the ADOS mill (water addition was conducted) was moved to the sedimentation tank, in which 3 layers were formed. The floating layer (mainly containing plastic) and the bottom layer (including glass, metal and heavy bones) were sent to the nearest incineration plant. The rejection rate for inorganic impurities and organic fraction was assumed to be 95% and 8% [34], respectively. The middle layer with the highest content of putrescible material was pumped to the anaerobic digester for average 21-day thermophilic (55–57 °C) fermentation. As shown in Eq. (1), the volume of biogas with 60% of methane was determined by the multiplication of biological methane potential per kg of volatile solid (VS) and the weight of the putrescible VS entering into the digester. Moreover, a realistic output coefficient of 0.7 was taken into account [35], as the real AD plant can seldom reach 100% of the methane yield like that under laboratory condition due to the limited solid retention time and unoptimized operating conditions. Biogas, with a heating value of 23 MJ/m³ was combusted in a Combined Heat & Power (CHP) unit to generate energy with electrical conversion efficiency of 40% [36], while heat was channeled to the digester to help maintain the thermophilic condition.

Biogas volume (m³) = \(W_{org} \times TS\% \times VS\% \times BMP \div 60\% \times 0.7\) (1)

where \(W_{org}\) is the wet weight of the organic fraction of FW (t); TS% is the percentage of total solid in organic fraction (22.91%), VS% is the percentage of volatile solid in the total solid (78.57%), and BMP is the biological methane potential (465.18 m³/t VS).

The digestion residue passed through a dewatering system, after which liquid fraction was reused on-site and drained to the nearby wastewater treatment plant. The dewatered digestate with a water content of 74% was co-composted with horticultural waste (tree trunks, branches and leaves) for an average 30-day maturation treatment. The gas emission during compost was sucked and purified through biofilter, with 97% removal of \(NH_3\), 67% removal of \(CH_4\) [34], 82% removal of volatile organic compounds (VOCs) [37] and no removal on \(N_2O\) [38]. The compost product can be commercially sold as topsoil or soil amendment for landscaping. The N, P, K content of the compost was assumed to replace mineral fertilizers with the following substitution coefficient: 20% for N, 100% for P, and 100% for K [34]. Emissions (such as \(NH_3\) evaporation, \(N_2O\) formation and \(NO_3^-\) leaching) after compost application to land were calculated according to the coefficients reported in [38]. A carbon storage factor of 0.15 kg C per kg C content of compost was adopted, as this part of carbon was expected to be sequestered in the soil and not released to the atmosphere during the considered timeframe of 100 year [39].

2.3.3. Scenario 2-AD followed by digestate incineration (ADinci)

Analogous to ADcom but the dewatered digestate from AD process was treated in nearby incineration plant rather than co-composting with wood chips on site. The dewatered digestate was transported to incineration plant by trucks, and the emission associated with digestate incineration was calculated following the methodology described in Scenario 0 – Inci. Regarding the calculation of element content in the digestate, the amount of carbon degraded during digestion was equal to the carbon content in the biogas, and additional 6% of carbon was lost during dewatering [36]. Similarly, 30% of nitrogen in the processed FW organic fraction was considered to be dissolved in the liquid fraction and enter the WTTP process [36]. The amount of hydrogen remained in the digestate was linked to carbon content with a C/H mass ratio of 8 [40]. A transfer coefficient from feedstock organic fraction to biogas (22.3%) was adopted for sulfur, and all the metal elements were assumed to be entirely transferred to dewatered digestate without emitting in the gas and liquid phase [9].

2.3.4. Scenario 3-AD followed by digestate gasification (ADgas)

Analogous to ADcom, the dewatered digestate (74% water content) from the AD process was not composted on site; instead it was sent out for co-gasification with waste wood in a fixed-bed downdraft gasifier. Once loaded into the gasifier, the feedstock passes through four consecutive zones (i.e., drying, pyrolysis, combustion, and reduction zones) from the top to the bottom [41]. In the drying zone, the free and bound water within the biomass particles was evaporated using the heat generated in the zones below. The thermal decomposition took place in the pyrolysis zone to produce volatiles with various molecular weights and biochar (a solid residue mainly containing carbon). The controlled amount of air was introduced into combustion zone, where partial

## Page 6

volatiles were oxidized to \(CO_2\) and \(H_2O\), while also generating heat. In the reduction zone, the hot gases from the upper zones were reduced by the biochar to form the \(H_2\) and CO rich gas [42].

Although the high moisture and ash content of the digestate interfered with the steady operation of the gasifier, our research team found that co-gasification with wood chips could mitigate the above-mentioned negative impact and improve the exploitation of the energy embedded in these AD residues [10,41]. Waste wood could be collected from unwanted pallets, crates, boxes, furniture, wood planks used in construction, as well as tree trunks and branches generated during the pruning of trees and plants all over Singapore. Before feeding into the gasifier, the dewatered digestate was assumed to be predried to a water content of 30% of the wet weight, which was considered as the maximum allowable moisture level for steady state gasifier operation [41]. Thus, for 1 kg of dewatered digestate, 0.6 kg of water needed to be further evaporated before feeding. The gasifier was assumed to be located beside the power plant, which made it possible to utilize the flue gas from the power plant as the energy source to dry the dewatered digestate in a rotary dryer reported by Ma et al. [43]. The drying process consumed electricity at a rate of 0.09 kWh per kg of water evaporated based on the literature review (Table S5). The optimal mixing ratio between the wood chips and digestate was proven to be 8:2 based on the wet weight, which yielded the largest energy efficiency [10]. The gasifier had a capacity of 729 t, which could treat 145.8 t of predried digestate (30% moisture content) and 583.2 t of dried waste wood (10% moisture content).

The syngas production rate and composition were sourced from our previous study [10], which is presented and compared with other studies in Table S6. It was assumed that the addition of dried digestate did not intervene with the gasification process of wood chips. This assumption was derived from the observation that the composition of produced syngas had no significant difference when the mass ratios of AD residue in the feedstock varied between 0% and 20% during co-gasification with wood chips [10]. Based on the results of our group, the carbon conversion rate of 76% was used, while the remaining 24% of carbon, which was not gasified, entered into biochar [12]. When the gasification biochar is used as a soil amendment, it improves soil structure, and serves as a carbon sink, with a sequestration rate of 80% of the total carbon contained in the biochar [18]. The metal fraction in the digestate was assumed to be transferred into gasifier fly ash following the similar pattern with the combustion process [30], and the fly ash was disposed in the Semakau landfill.

The low-temperature wet gas cleaning system removed contaminants (such as particulates, aromatic compounds, alkali compounds, \(H_2S\), HCl, \(NH_3\) and HCN) before downstream syngas utilization, by applying catalytic steam reforming, cyclone separation, gas cooling, and water scrubbing [44]. Syngas was fed into the syngas engine at the highest documented electrical efficiency of 40% [45]. The engine was equipped with a catalytic converter for the abatement of \(CH_4\), \(VOCs\), \(CO\) and \(NOx\). The pollutant amounts in the engine exhaust gas were calculated according to the emissions factor reported by Nielsen et al. [46], except for the CO and benzene content (detailed explanation in Section 4.2).

In addition to treating earty FW, the systems considered in this study also provided additional co-functions (energy and/or compost production) [47]. This multi-functionality issue was solved by system expansion, assuming that compost and electricity could substitute the Singapore grid mix and chemical fertilizer, respectively. For the life cycle impact assessment and interpretation, the CML 2001 method was selected because of its comprehensiveness in terms of environmental issues covered and its scientific soundness [1,11]. The impact categories include abiotic depletion element (Adep-E), abiotic depletion fossil fuel (Adep-F). acidification (Acid), eutrophication (Eutro), freshwater aquatic ecotoxicity (FAETox), global warming (GW), human toxicity (HumTox), marine aquatic ecotoxicity (MariTox), ozone layer depletion (Odeplet), photochemical ozone creation (POC), and terrestric ecotoxicity (TerrTox). Gabi software 2017 was used to consolidate the data and calculate the impact scores, while the Ecoinvent version 3.4 database was used for the background system [28]. Sensitivity analysis was conducted to assess the influences of assumptions over critical parameters and variables, such as the substitution of a compost product for a chemical fertilizer, the emission of gaseous pollutants from a biogas/syngas engine, the water consumption during digestion, the impurity level of the FW stream, and the treatment strategy of kitchen FW and table FW. During sensitivity analysis, ADinc was used as a reference, as there was still vacant capacity in local incineration plants and therefore, the incineration of the digestate was more practical due to the avoidance of constructing additional treatment facilities such as composting plants and gasifiers.

3. Results and discussion

3.1. Waste characterization

In Singapore, one eatery (hawker center, eating house, and food courts) accommodates several or dozens of different stalls, which generally include the Western, Chinese, Indonesian, Indian, Japanese, and local cuisine. Given the similar setting of these eateries, the FW sample from the two eating houses was considered as representative of the FW properties of Singapore eateries. Based on the measurement, it was calculated that 118 g of table FW were generated per person per meal after food consumption and 91 g of kitchen FW were produced per person per meal during food preparation. Singapore had a total population (> 4-year-old) of 5.29 million. According to the Singapore 2010 national nutrition survey [24], 70.4% of people obtained their lunch at eateries, while 32.2% obtained dinner there. The calculated waste generation rates were multiplied by the number of people served during a day to yield an estimation of the total table waste (365 tonnes) and kitchen waste (494 tonnes), assuming 43% of people packed their food away (observed from the two eateries). Moreover, during a year, 15.2 million visitors came to Singapore and, on average, spent 3.6 days per stay. Assuming 100% of visitors ate at eateries, table FW (35 tonnes) and kitchen FW (27 tonnes) were produced each day. In total, 921 t of FW (400 tonnes of table FW and 521 tonnes of kitchen FW) was generated daily; therefore, the function unit of this LCA was set as treating 1000 tonnes of Singapore eatery FW, consisting of 566 tonnes kitchen FW and 434 tonnes table FW.

Table 2 shows the wet weight distribution of the 7 material fractions identified in table FW and kitchen FW. Apart from 93% of the putrescible organic biodegradable fraction, the table waste contained 7% of inert impurities, dominated by plastic (3.6%) and food/beverage (1.7%) cartons. Compared with table FW, kitchen FW contained higher levels of impurities (23%), also with plastic (12%) and food/beverage cartons (5%) as the major contributors. Plastic in table FW mainly consisted of disposable utensils, while in kitchen FW they primarily came from the carrier and packaging materials for food ingredients. The carton was ascribed to the bottle container for cooking broth, cream, milk, juice, etc.

Table 2 also summarizes part of the characterization results of the organic putrescible fraction separated from table and kitchen FW. In the table putrescible organic fraction, carbohydrate was the most abundant composition (41% dry weight) followed by lipid (23% dry weight), corresponding to high amounts of unconsumed staple foods (such as rice and noodles) and cooking oil. Conversely, there was high content of lignin in the kitchen putrescible organic fraction (11% dry weight), which was three times that in the table putrescible organic fraction. This could be explained by the large percentage of lignocellulosic materials in the kitchen waste, such as unwanted parts of vegetables during food preparation. According to Bushwell's formula [49], the table organic fraction had a larger biological methane generation potential (BMPth = 615.07 L/kg VS) because of its richness in the easily biodegradable compounds such as carbohydrates, lipids and proteins.

## Page 7

Table 2Mass distribution of material fractions in Table FW and Kitchen FW and characteristics of the putrescible organic fraction separated from Table FW and Kitchen FW.

| Total waste | Amount (g/person/meal) | Kitchen FW | Eatery FW | 
|-------------|------------------------|------------|-----------|
|             | Organic fraction (%) |            |           |
|             | Plastic (%)            | 3.64      | 12.29    |
|             | Metal (%)              | 0.16      | 3.23     |
|             | Food/beverage carton (%) | 1.71      | 4.72     |
|             | Wood (%)               | 0.20      | 0.05     |
|             | Glass (%)               | 0.00      | 2.13     |
|             | Textile (%)             | 1.55      | 0.25     |
| Putrescible organic fraction | pH | 5.40 | 6.10 | 
|             | TS (%)                | 23.22     | 22.63    |
|             | VS/TS (%)              | 81.73     | 75.65    |
|             | COD/VS (kg/kg)          | 1.97      | 1.85     |
|             | Carbohydrate (g/kg)     | 408.21    | 262.74   |
|             | TS)                   |            |           |
|             | Lipid (g/kg TS)         | 228.72    | 131.26   |
|             | Protein (g/kg TS)       | 204.38    | 204.22   |
|             | Lignin (g/kg TS)        | 30.16     | 111.64   |
|             | BMP<sub>th</sub> (L/kg TS)  | 502.70    | 343.42   |
|             | BMP<sub>th</sub> (L/kg VS)  | 615.07    | 453.96   |
|             | BMP<sup>d</sup> (L/kg VS)   | 535.11    | 394.95   |
|             | HHV (MJ/kg TS)          | 20.70     | 18.73    |
|             | LH<sub>dry</sub> (MJ/kg TS) | 19.01     | 17.32    |
|             | LH<sub>wet</sub> (MJ/wet kg) | 2.53 | 2.05 | 2.27 |

a Eatery FW refers to the mixture of Table FW and Kitchen FW. The numbers are the weighted average value, considering that 434 t of table FW and 556 t of kitchen FW are included in the function unit.

b BMP<sub>th</sub>: Theoretical biological methane potential = 415 × %carbohydrates + 496 × %proteins + 1014 × %lipids.

c BMP<sub>th</sub> = BMP<sub>th</sub> + VS/TS (%).

d BMP = BMP<sub>th</sub> × 87% (It is assumed that 87% of the calculated theoretical methane potential can be realized under optimized laboratory condition [48]).

e LH<sub>dry</sub> = HHV – 2.4418 × (9 × H/100).

f LH<sub>wet</sub> = LH<sub>dry</sub> × TS% – 2.447 × (1 – TS%).

The BMP<sub>th</sub> based on component composition was always higher than the experimental version, as the calculation formula simply assumes that the considered organic fraction was fully degraded and does not take into account that the part of the biodegradable organic matter used by the bacteria to grow did not contribute to the BMP<sub>th</sub>. A correction factor of 87% was applied for a proper adjustment based on the data reported by Davidsson [48].

3.2. Life cycle impact analysis

Table 3 lists the environmental impact scores for treating 1000 tonnes of eatery FW for the four considered scenarios. The value in the bracket represents the percentage change compared with the business-as-usual Inci scenario (positive value: increased environmental burden; negative value: decreased environmental burden or increased environmental benefits). From the results, it is clear that ADcom leads to the largest environmental improvement in all impact categories except Eutro, GW and POC, while the lowest contribution to GW is found in ADgas. However, none of the three alternative scenarios shows a lower contribution to Eutro and POC compared with Inci. Six of the total 11 impact categories are discussed in detail in this section, while the results of the other five impact categories are presented and analysed in the Supplementary materials in order to save space in the main text.

Each treatment system is divided into twelve processes. The activities covered by each process are listed in Table S9, and the environmental contribution of each process is delineated in Fig. 3. The results in the positive direction indicate environmental burdens, while the results in the negative direction are environmental gains. For example, each scenario is charged with the used ancillary materials and the emitted pollutants (positive direction), and at the same time is credited for the net electricity output (electricity generated from steam turbine/engine – parasitic electricity consumed in the plant) for replacing the equal quantity of grid mix (negative direction). The overall net score in the Fig. 3 is notated by a black rectangle. The negative net score shows that the environmental gains are higher than the induced burdens and vice versa.

3.2.1. Abiotic depletion (fossil fuel)

AdeP-F refers to the usage of non-renewable fossil fuels. Fig. 3 shows that a negative aggregated score is achieved in all the scenarios, indicating the savings on fossil fuels. The lowest saving is found in Inci with a net avoidance of 656 GJ fossil fuel/FU. Inci utilizes 163 of GJ fossil fuel, of which 59% and 41% are associated with lime production (for flue gas cleaning) and transportation (waste collection and ash transfer), respectively. After deducting the plant parasitic power consumption, incinerating FW could output 456 GJ of electricity (being equivalent to 820 GJ of fossil fuel in Singapore context), of which 58% and 42% are harvested from the organic fraction and inorganic impurities, respectively. Compared with Inci, AD has a higher electricity output of 749 GJ/FU, of which 73% originates from biogas conversion and 27% is achieved from the incineration of AD rejects. Digestate incineration is a net electricity consumption process (6.2 GJ/FU), because the high water content lowers the heating value of the digestate and therefore, the recovered electricity cannot compensate the power usage during the digestate treatment. To sum up all the consumed and

Table 3Total environmental impacts of the four scenarios considered (impact per functional unit) and the percentage change (%) of a particular scenario compared with baseline scenario.

| Impact category | Unit | Inci | ADcom | ADinci | ADgas |
|------------------|------|------|-------|-------|------|
| Abiotic Depletion Element (Adep-E) | kg Sb-Eq. | 1.21E-02 | -1.95E-01 (-1,707) | 1.07E-02 (-11) | 9.81E-03 (-19) |
| Abiotic Depletion Fossil Fuel (Adep-F) | MJ | -6.56E+05 | -1.49E+06 (-127) | -1.16E+06 (-77) | -1.42E+06 (-116) |
| Acidification (Acid) | kg SO<sub>2</sub>-Eq. | -8.64E+01 | -1.69E+02 (-96) | -2.61E+01 (70) | -9.01E+01 (-4) |
| Eutrophication (Eutro) | kg PO<sub>4</sub>-Eq. | 3.53E+01 | 4.00E+01 (13) | 7.31E+01 (107) | 6.86E+01 (94) |
| Freshwater Aquatic Ecotoxicity (FAETox) | kg DCB-Eq. | -8.87E+02 | -1.13E+04 (-1,171) | -1.96E+03 (-121) | -2.75E+03 (-210) |
| Global Warming (GW) | kg CO<sub>2</sub>-Eq. | 1.07E+05 | 9.41E+04 (-12) | 9.25E+04 (-13) | 3.85E+04 (-64) |
| Human Toxicity (HumTox) | kg DCB-Eq. | -1.31E+02 | -2.55E+04 (-19,408) | -4.47E+03 (-3,315) | -4.57E+03 (-3,393) |
| Marine Aquatic Ecotoxicity (MariTox) | kg DCB-Eq. | -3.97E+06 | -4.09E+07 (-931) | -9.36E+06 (-136) | -1.31E+07 (-229) |
| Ozone Layer Depletion (Odeplet) | kg R11-Eq. | 3.86E-04 | -4.17E-

## Page 8

generated energy, ADinci ends with a net saving of -1163 GJ fossil fuel/FU. ADgas performs better than ADinci, mainly because ADgas increases the output electricity to 858 GJ/FU with 109 GJ obtained from digestate gasification. Although electricity is consumed during digestate predrying, the gasification of dried digestate could produce more electricity to compensate for the demand. The composting process utilizes 9.6 GJ of electricity and 0.6 t diesel, and earns benefits of -292 GJ fossil fuel/FU from fertilizer substitution. Because of the obvious advantage of compost products, ADcom performs best in this category, with a score of -1488 GJ fossil fuel/FU.

3.2.2. Eutrophication (Eutro)
Eutro covers the impact of additional nutrient inputs into the environment. Nitrogen containing inorganic compounds are the dominant contributor to Eutro in all the scenarios. NOx and N₂O forms in the reaction of atmospheric N₂ and O₂ at elevated temperatures, which is a by-product of the combustion process in either the incinerator or the gas engine. Fifty-one percent of the burden in the Inci scenario comes from NOx and N₂O emissions, with an equivalence of 22.0 kg PO₄–eq/FU. By contrast, the biogas engine in the AD scenarios releases two times more NOx, corresponding to 45.2 kg PO₄–eq/FU. This is the major reason why all the AD scenarios perform worse than the Inci scenario. NOx and N₂O are also released during the direct combustion of the digestate and the conversion of syngas, representing 9.6 kg PO₄–eq/FU and 11.3 kg PO₄–eq/FU in the ADinci and ADgas scenarios, respectively. In ADcom, N₂O formation (22.2 PO₄–eq/FU) during composting.

Fig. 3. Environmental impacts of each scenario with process contributions (per functional unit).

## Page 9

and the land application of the compost product is an another big concern followed by the \(\text{NH}_3\) evaporation during the same process (18.8 kg \(\text{PO}_4-\text{eq.}/\text{FU}\)). In all the scenarios, the credits are received from electricity substitution in terms of the avoidance of NOx formation in the power plants. ADcom obtains extra benefits associated with the replacement of chemical fertilizers, which largely avoids the discharge of phosphate containing wastewater during ammonium nitrate phosphate production. However, these substitutions cannot fully compensate the emissions from the waste treatment steps, and the net environmental burden is observed in all the scenarios. Regarding \(\text{Eutro}\), the most favorable option is \(\text{Inci}\) (35.3 kg \(\text{PO}_4-\text{eq.}/\text{FU}\)), followed by ADcom (40.0 kg \(\text{PO}_4-\text{eq.}/\text{FU}\)), ADgas (68.6 kg \(\text{PO}_4-\text{eq.}/\text{FU}\)), and ADinci (73.1 kg \(\text{PO}_4-\text{eq.}/\text{FU}\)).

3.2.3. Global warming (GW)

The impact category of GW quantifies the emissions of greenhouse gases (GHG), which warm the Earth by absorbing energy and result in adverse effects on the ecosystem, human health and material welfare. In this category, ADgas (38.5 t \(\text{CO}_2-\text{eq.}/\text{FU}\)) performs best against all the other options. ADinci (92.5 t \(\text{CO}_2-\text{eq.}/\text{FU}\)) is the next best alternative, followed by ADcom (94.1 t \(\text{CO}_2-\text{eq.}/\text{FU}\)) and Inci (106.5 t \(\text{CO}_2-\text{eq.}/\text{FU}\)). Carbon dioxide emissions from the incineration of organic waste or through the combustion of biogas are considered as biogenic and not assumed to contribute to GW impacts. The GHG emissions of incinerating the organic fraction are caused by the lime usage (14.4 t \(\text{CO}_2-\text{eq.}/\text{FU}\)) and \(\text{N}_2\text{O}\) emission (2.2 t \(\text{CO}_2-\text{eq.}/\text{FU}\)) during the combustion, which together make up 10% of the total burden in Inci. While 3% of the GW burden in Inci derives from the waste collection process, the remaining 87% of the GW contribution, corresponding to 139.2 t \(\text{CO}_2-\text{eq.}/\text{FU}\), comes from the incineration of the inorganic impurities that are not picked out during FW collection. Even in AD scenarios, 95% of the inorganic substances in the collected waste, after sorting, are still transported to a WtE plant for disposal, accounting for 132.2 t \(\text{CO}_2-\text{eq.}/\text{FU}\) (not taking into account the credits connected to the substitution of electricity).

Regarding the AD digestate treatment process, composting has the largest GW emissions (66.4 t \(\text{CO}_2-\text{eq.}/\text{FU}\)), with 94% of the burden from the discharge of \(\text{CH}_4\) and \(\text{N}_2\text{O}\) gas during the composting process and land application. The emissions from the digestate incineration are 22.4 t \(\text{CO}_2-\text{eq.}/\text{FU}\), and 59% are attributed to the production of lime, which is used for flue gas purification. Gasification technique has the least environmental burden of 4.5 t \(\text{CO}_2-\text{eq.}/\text{FU}\), which is one order of magnitude lower than that of composting and incineration. The higher generation of electricity in the AD process is a great environmental advantage, and it offsets the GW burdens to a larger extent and leads to lower net impacts compared with Inci. In addition, carbon sequestration by compost product and biochar receive the credit of -15.4 t \(\text{CO}_2-\text{eq.}/\text{FU}\) and -29.0 t \(\text{CO}_2-\text{eq.}/\text{FU}\), which further alleviate the overall GW impact in ADcom and ADgas, respectively.

3.2.4. Human toxicity (HumTox)

HumTox concerns the effects of toxic substances on the humans. The dominant polluting processes in Inci are incineration and transportation, representing 68% (5.2 t \(\text{DCB}-\text{eq.}/\text{FU}\)) and 31% (2.4 t \(\text{DCB}-\text{eq.}/\text{FU}\)) of the HumTox emissions, respectively. The main contributor is heavy metal. For example, the heavy metals in the exhaust gas from an incineration stack cause a HumTox impact up to 1.5 t \(\text{DCB}-\text{eq.}/\text{FU}\). In contrast, the toxin of the public concern, Dioxin, only renders a burden of 0.6 t \(\text{DCB}-\text{eq.}/\text{FU}\) due to the advanced Dioxin control technology and the stringent standards. By exporting electricity equivalent to -7.7 t \(\text{DCB}-\text{eq.}/\text{FU}\) HumTox, Inci gains the net environmental savings in total (-0.13 t \(\text{DCB}-\text{eq.}/\text{FU}\)). Benzene in gasification flue gas is a significant burden in the ADgas scenario, causing a HumTox impact of 3.4 t \(\text{DCB}-\text{eq.}\) which is significantly higher than the HumTox emissions in the other two digestate treatment methods (composting: 1.0 t \(\text{DCB}-\text{eq.}/\text{FU}\), incineration: 2.6 t \(\text{DCB}-\text{eq.}/\text{FU}\)). Taking advantage of the high electricity production from biogas, better performances than Inci are observed in ADgas (-4.6 t \(\text{DCB}-\text{eq.}/\text{FU}\)) and ADinci (-4.5 t \(\text{DCB}-\text{eq.}/\text{FU}\)), which are still far below the performance of ADcom (-25.5 t \(\text{DCB}-\text{eq.}/\text{FU}\)). In ADcom, tremendous benefits (-19.3 t \(\text{DCB}-\text{eq.}/\text{FU}\)) are received for displacing chemical fertilizer. The main HumTox burden of the chemical fertilizer industry lies in the ore processing, which results in the release of heavy metal contents into the environment.

3.2.5. Ozone layer depletion (ODeplet)

ODeplet assesses the emissions of ozone-depleting substances, which decrease the stratospheric ozone concentration and increase the amount of UV-B radiation reaching the surface of the Earth. In all four scenarios, the pollutant comes mainly from the background systems such as the production of lime (1.2 g \(\text{R11}-\text{eq.}/\text{FU}\)) in the Inci scenario and tap water (2.6 g \(\text{R11}-\text{eq.}/\text{FU}\)) in the AD scenarios. The substitution of electricity (-2.6 g \(\text{R11}-\text{eq.}/\text{FU}\)) and fertilizer (-2.0 g \(\text{R11}-\text{eq.}/\text{FU}\)) allows an appreciable contribution to the reduction in emissions of the ODeplet compound, causing the net environmental benefits for ADcom (-0.4 g \(\text{R11}-\text{eq.}/\text{FU}\)). Higher ODeplet burden is found in Inci (0.4 g \(\text{R11}-\text{eq.}/\text{FU}\)), ADgas (1.1 g \(\text{R11}-\text{eq.}/\text{FU}\)), and ADinci (2.0 g \(\text{R11}-\text{eq.}/\text{FU}\)). The digestion process is responsible for most of ODeplet burden in the AD scenarios, mainly due to the large water demand in fermentation. In Singapore, where freshwater is scarce, 42% of the water in AD plant is supplied by sea water desalination (detailed explanation in Table S8). Therefore, ninety-nine percent of the ODeplet impacts of fresh water production is derived from the emission of CFC-113 (1,1,2-Trichloro-1,2,2-trifluoroethane), which serves as an organic solvent during membrane fabrication.

3.2.6. Photochemical ozone creation (POC)

POC refers to the formation of reactive substances (mainly ozone) through the reaction of airborne anthropogenic pollutants with sunlight, leading to an increase in the ground level ozone concentration causing chemical compound smog, which is hazardous to ecosystems, human health and crop growth. In all scenarios, the exhaust gas emissions account for the major share of the impact. The aggregated POC emissions of Inci are 11.6 kg Ethene- \(\text{Eq.}/\text{FU}\). Thirty-three percent of the impact (3.9 kg Ethene- \(\text{Eq.}/\text{FU}\)) is associated with the lime usage in flue gas cleaning, while 51% (5.9 kg Ethene- \(\text{Eq.}/\text{FU}\)) is caused by the discharge of air pollutants in the flue gas with NOx (4.3 kg Ethene- \(\text{Eq.}/\text{FU}\)) and CO (1.4 kg Ethene- \(\text{Eq.}/\text{FU}\)) as

## Page 10

Table 4
Comparison of impact scores per treating 1 tonne waste from this and other similar LCA studies.

| Impact category | Unit | ADcom This study | ADinci This study | ADinc-L<sup>a</sup> Jin et al. [50] | ADcom-L<sup>b</sup> Maria et al. [51] | ADsoil-L<sup>c</sup> Evangelisti et al. [39] |
|-----------------|------|------------------|------------------|-----------------------------------|-----------------------------------|-----------------------------------|
| Acidification (Acid) | kg SO<sub>2</sub>-Eq. | -0.169 | -0.026 | -0.30 | 0.17 | -0.016 |
| Eutrophication (Eutro) | kg PO<sub>4</sub>-Eq. | 0.040 | 0.073 | 0.02 | 0.63 | 0.304 |
| Freshwater Aquatic Ecotoxicity (FAETox) | kg DCB-Eq. | -11.27 | -1.96 | 4.89 | - | - |
| Global Warming (GW) | kg CO<sub>2</sub>-Eq. | 94.12 | 92.48 | 96.97 | 180.9 | -64.7 |
| Human Toxicity (HumTox) | kg DCB-Eq. | -25.50 | -4.47 | -0.34 | -12.86 | - |
| Ozone Layer Depletion (Odeplet) | kg R11-Eq. | -4.17E-07 | 1.98E-06 | - | -3.08E-06 | - |
| Photochem. Ozone Creation (POC) | kg Ethene-Eq. | 0.012 | 0.017 | - | 0.054 | 0.102 |
| Terrestrial Ecotoxicity (TerrTox) | kg DCB-Eq. | -0.34 | 0.045 | - | -0.004 | - |

<sup>a</sup> ADinci-L denotes the ADinci scenario in the literature [50].  
<sup>b</sup> ADcom-L denotes the ADcom scenario in the literature [51].  
<sup>c</sup> ADsoil-L denotes the AD followed by direct soil application of digestate in literature [39].

order of magnitude for all the impact categories. Variances stem from the setting of system boundaries, the configuration of treatment facilities, the performance of specific plants, the properties of feedstock and the allocation or substitution methods. Jin et al. [50] investigated the environmental impacts of a biogas plant, which also recycled the grease in the FW for bio-diesel production. Jin's system (ADinci-L) performed better than ADinci of this study in Acid and Eutro, mainly because the NOx and SO<sub>2</sub> emissions from the biogas engine were not taken into account by Jin et al. [50]. A higher contribution of Maria et al.'s scenario (ADcom-L) [51] in Acid and Eutro could be attributed to the conservative assumption of the nutrient value of the composted digestate, which resulted in almost unnoticeable environmental savings from fertilizer substitution. Conversely, the nurturing merits of the composted digestate are highly appreciated by the current study and other similar work [34,52]. Compared to ADcom-L [51], ADcom achieved 86% less Odeplet savings mainly due to the involvement of the membrane in desalination for freshwater production in Singapore. In the Evangelisti et al. study [39], ADsoil-L based on the UK situation achieved a net reduction in GW in contrast to the net emissions of the AD scenarios of this study, because both heat and electricity from biogas CHP were recovered as products in the UK. Since there was no request on district heating in Singapore, the superfluous heat from biogas CHP was not captured, leading to the incomplete exploration of the advantages of biogas. As discussed above, the results of an LCA on a waste management system are unique and depend strongly on the assumptions and local constraints [53]. The detailed documentation of the assumptions and the full dataset are therefore necessary to provide the high transparency and credibility of the LCA studies.

4.2. Fertilizer offset of compost and carbon sequestration of biochar

With the exception of Eutro, GW and POC, ADcom has the lowest impact values for treating 1000 tonnes of eatery FW. This is because unlike ADinci and ADgas, which only receive credits from electricity substitution, ADcom attains extra environmental benefits from offsetting chemical fertilizers. Given the high pollution emissions from mineral fertilizer production, the avoided burdens from using compost as soil conditioner have a significant positive influence on the impact profile of the ADcom scenario [54,55]. However, this environmental gain is not granted if the local fertilizer market is already saturated and unable to accept compost supply or if the farmers are unaware of the fertilizing value of these compost products and do not reduce the usage of chemical fertilizer [56]. Fig. 3 shows that if produced compost cannot displace the mineral fertilizer, the environmental profile worsens in all the studied environmental categories. These findings reiterate the importance of material recycling, which can not only offer the value-added products but also benefit the environment by avoiding the manufacturing process and related upstream activities of producing similar products.

Windrow composting requires much less energy input due to its low level of mechanical automation [57]. As presented in Fig. 3, even without the credits of compost products, ADcom can still keep its superiority to ADinci in all the impact categories except for Acid, Eutro, GW and POC. In these four categories, ADcom performs 31–169% worse, mainly ascribed to the CH<sub>4</sub>, NH<sub>3</sub> and N<sub>2</sub>O emissions during composting of the digestate. In ADcom, the exhaust gas is assumed to be sucked and purified through a biofilter at the reduction efficiency of 97% for NH<sub>3</sub> and 67% for CH<sub>4</sub>. Finally, only 1.6% of the nitrogen and 3% of the carbon entering the composting process escapes into the atmosphere in the form of NH<sub>3</sub>, N<sub>2</sub>O and CH<sub>4</sub>, which still seems to be a concern for the abovementioned four impact categories and suggests additional removal devices. In the other seven impact categories, the worse performance of ADinci is mainly attributed to the lime usage and the emission of gaseous pollutants during thermal combustion.

A previous study on biomass gasification demonstrated a significant reduction in GHG emissions due to carbon sequestration by biochar, being equivalent to 20–50% of the GW savings stemming from electricity production [18,58]. Similar results were obtained for ADgas. The GW benefit of biochar is −29.0 t CO<sub>2</sub>-eq./FU, even larger than the contribution from syngas power generation (−12.8 t CO<sub>2</sub>-eq./FU). The reversed ranking of power and biochar is because the parasitic electricity demand for drying feedstock takes up 44% of the gross power output from syngas, much higher than 10% in traditional biomass gasification plants [59].

It is worthy to highlight other merits of biochar/compost which are not well reflected here due to the unavailable of quantitative data. First and foremost, the generation and field application of biochar/compost could reduce the amount of solid residue being sent to landfill and therefore release landfill space from ash containment, which is an urgent need for land scarce city like Singapore. Second, the biochar/compost has been proved to be able to improve the plantation yield, which can be translated to the reduced demanding on the chemical fertilizer and land area [13].

4.3. Emissions from gas engines

A notable point that emerges from this study is that although biogas and syngas are widely accepted as renewable sources of energy which could preserve fossil fuels and reduce the CO<sub>2</sub> emissions from burning fossil fuels, it cannot be considered as a clean energy unless the pollutants present in the biogas and syngas are properly controlled.

The emission factors for a biogas engine in this study were based on the average emissions data measured in Danish biogas plants [46], and consistent with the concentration reported for biogas engines not equipped with catalytic converters in similar studies [54,60]. Table 5 reveals that these emissions levels are below the Singapore standard for gas turbines (no specific standard for gas engines) and the US EPA emission standard for stationary landfill/disgester gas lean burn engine [61]. However, some of them do not meet the Hong Kong regulation, which has more stringent requirements on CO and SO<sub>2</sub>. With reference

## Page 11

Table 5
Comparison of gaseous emissions from biogas engine with/without a catalytic converter (g/Nm\(^3\) biogas).

| Data source | CO   | CH\(_4\) | NOx | VOC | N\(_2\)O | SO\(_2\) | Catalytic converter |
|-------------|------|---------|-----|-----|--------|--------|------------------|
| This study\(^a\) (Nielsen [46]) | 5.87 | 9.98   | 4.65 | 0.23 | 0.037  | 0.44   | No              |
| Singapore standard, 2015\(^b\) | 5.87 | -      | 9.39 | -   | -       | 39.90  | -              |
| US EPA standard, 2008\(^c\) [61] | 16.67 | -      | 6.73 | 3.44 | -       | -       | -              |
| Hong Kong Standard, 2009\(^d\) [64] | 1.93 | N.A.   | N.A  | 2.44 | N.A.   | 0.15   | -              |
| Righi et al.\(^e\) [54] | 4.71 | N.A.   | 3.53 | 3.53 | N.A.   | 0.012  | No              |
| Fruegaard and Astrup\(^f\) [60] | 2.63 | 10.65  | 3.39 | 2.40 | N.A.   | N.A.   | No              |
| Orellana\(^g\) [65] | 0.21 | N.A.   | 0.32 | 0.16 | N.A.   | N.A.   | Yes             |
| Ecoinvent V3.4, 2017\(^h\) | 1.09 | 0.53   | 0.34 | 0.045 | 0.057  | 0.568  | Yes             |

\(^a\) Danish 2006/2007 emission factors based on the site measurement in Danish biogas plants. The original CO emission factor (7.13 g/Nm\(^3\)) was changed to 5.87 g/Nm\(^3\) to meet the Singapore standard [46].

\(^b\) Singapore Standards on concentration of air impurities discharged from gas turbines.

\(^c\) EPA emission standard for landfill/disgster gas lean burn engine manufactured after 2010 [61].

\(^d\) Hong Kong emissions standards of organic waste treatment facilities [64].

\(^e\) Measured emission data from biogas pilot plant [54].

\(^f\) Compiled emission data from literature [60].

\(^g\) Measured emission data from a pilot biogas plant in Orange County Sanitation District [65].

\(^h\) Emission data for biogas engine with catalytic converters [27].

Figure 4. Influence of compost substitution and biogas engine catalytic converter. The negative value indicates a decreased environmental burden with the reference of ADinci scenario, and vice versa.

Table 6
Comparison of water consumption in wet AD (FW only) and co-digestion system (FW & sludge).

| AD type | Water intake m\(^3\)/t feedstock | Source |
|---------|-------------------------------|--------|
| Wet AD  | 0.296                         | This study |
| Wet AD  | 0.6                           | [36]    |
| Wet AD  | 0.6                           | [74]    |
| Wet AD  | 1.1                           | [74]    |
| Wet AD  | 0.37                          | [55]    |
| Wet AD  | 0.379                         | [75]    |
| Co-digestion | 0                          | [76]    |
| Co-digestion | 0.066                        | [54]    |

to treating one tonne of FW, 0.439 kg CO, 0.747 kg CH\(_4\), 0.348 kg NOx and 0.0172 kg VOCs are discharged in the exhaust gas from the biogas engine in the current study. By contrast, the emissions factors of CO, CH\(_4\), NOx and VOCs for the incineration plant are 0.053 kg, 0 kg (only trace amounts of CH\(_4\) detected in flue gas), 0.153 kg and 0.00089 kg VOCs, respectively. The remarkably higher emission factors for the biogas engine are due to the intrinsic traits of the biogas, which roughly consists of 60% CH\(_4\), 40% CO\(_2\) and trace amounts of NH\(_3\) and VOCs. Methane, if it is unburnt in gas engine, becomes an air pollutant in exhaust gas, while CO\(_2\) gas suppresses the combustion process and increases the content of CO in exhaust gas [62]. Some VOCs discharge is derived from the unburnt organic compounds in the biogas, while the others are formed by incomplete combustion of methane and by reactions of biogas combustion products. The high load of NOx could be partially explained by the oxidation of NH\(_3\). Although the AD scenario could generate more electricity, the high emissions of CO and especially CH\(_4\) from the biogas engine is the noticeable disadvantage. This observation is consistent with the results of Nguyen and Hermansen [63], stating that emissions of CO, NOx and especially CH\(_4\) from biogas combined heat and power engines are considerably high compared to those from other biomass-based combined heat and power plants e.g., straw- and wood-fired CHP.

These concerned pollutants in exhaust gas could be controlled through catalyst technologies. VOCs can be transformed into CO\(_2\) and water with the presence of O\(_2\). While CO and CH\(_4\) can be converted to CO\(_2\) by a catalytic oxidizer, NOx can be reduced to N\(_2\) in the presence of a reducing agent through selective catalytic reduction. The data set in Ecoinvent V3.4 demonstrated that catalytic converters can mitigate the emission level to 1.09 g CO, 0.53 g CH\(_4\), 0.34 g NOx, and 0.045 g VOCs for burning 1 m\(^3\) biogas, achieving a reduction rate of 80–95% compared with the biogas engine without a catalytic converter. If the mitigated emissions (as indicated in Ecoinvent V3.4) were realized in the ADinci scenario, it could improve the impact score by 573% for Acid, 57% for Euro, 19% for GW, 9% for HumTox and 146% for POC (Fig. 4). However, these catalytic post-combustion controls are expensive to install and operate, which may impede their application. Thus researchers and engineers spend significant efforts on exploring other viable engine operation technologies (such as H\(_2\) assisted lean operation) as well as alternative technologies to internal combustion engines (such as fuel cell).

The emissions factors (NOx, CH\(_4\), VOCs, N\(_2\)O, SO\(_2\), dioxin, and polycyclic aromatic hydrocarbon) for syngas engines are adopted from Nielsen et al.'s report [46], while the Singapore emissions standards are

## Page 12

referred for CO (0.956 g/m\(^3\) syngas) and benzene (0.0191 g/m\(^3\) syngas). To meet the local regulation, a catalytic converter is indispensable, because without its help, the CO and benzene concentration in the exhaust gas can reach 3.047 g/m\(^3\) syngas [46] and 0.0861 g/m\(^3\) syngas [66], respectively. If a catalytic controller is not equipped, the HumTox of ADgas shifts from a net savings (−4566 kg DCB\(_{eq}\)/FU) to a net burden (7503 kg DCB\(_{eq}\)/FU) due to the large contribution of benzene (15,441 kg DCB\(_{eq}\)/FU). Benzene unavoidably forms under thermal and partial-oxidation conditions in the gasifier. The organic feedstock first undergoes thermal decomposition and releases gases with small molecules as well as volatiles with various molecular weights. Part of the volatile is subsequently oxidized into CO\(_2\), CO and H\(_2\), while those, containing highly reactive free radicals combine to form more stable aromatic compounds with one or more benzene rings [67]. Among all the aromatic compounds, benzene is dominant in syngas produced from various types of gasifiers [44,68,69]. There has been a large focus on the removal of polyaromatic compounds with high molecular weights and high boiling points, as their condensation causes clogging problems in downstream filters, heat exchangers, as well as gas mixing sections and inlet valves in the gas engine [66]. Unlike polyaromatic compounds, benzene does not create a high fouling risk due to the straight condensation. Thus, economically the specific system for benzene removal (such as catalytic steam reforming) is seldom installed in gasification plants if syngas is only used for power generation. However, the current study demonstrates that although high benzene concentrations have no obvious negative effects on the smooth operation of the syngas engine, it presents a large environmental and health problem.

4.4. Water consumption during AD

Based on the TS content maintained in the digester, AD process can be classified into three types: dry AD, with a TS higher than 15%, semi-dry AD with a TS ranging between 15% and 10%, and wet digestion characterized by a TS lower than 10%. Wet AD is considered as an efficient and stable way to treat FW, which is featured with a high

## Page 13

Table 7. Comparison of the requirement of reject transport, parasitic electricity and tap water among the ADinci scenarios with different impurity levels.

| Impurity level | 5% | 10% | 16% |
|----------------|----|-----|-----|
| Reject transport (tkm) | 436 | 620 | 876 |
| Parasitic electricity (MJ) | 131,681 | 136,398 | 142,604 |
| Tap water (t) | 290 | 292 | 296 |

solubilisation and rapid acid production. Researchers showed that the added water could help to transport the volatile fatty acid (VFAs) produced by acidogenic bacteria to methanogens [70]. This not only avoids the pH drop and the potential inhibition on the methanogenic microbes caused by VFAs accumulation, but also accelerates the hydrolysis process, leading to a better methane yield and VS reduction rate [71]. Moreover, the water is involved in the pre-treatment to reject the inorganic impurities through wet density separation. Last but not least, slurry of FW with water lowers the viscosity of the substrate flow and allows the usage of inexpensive centrifugal pumps for transporting and handling [72]. All these reasons explain why the wet AD system was adopted by the local company (IuT).

One drawback of ecological significance for wet AD is the relatively high process water consumption necessary to achieve the low solid condition. Literature reviewing shows that the water intake for wet AD plant varies in the range of 0.37 to 1.1 m³ per tonne of organic waste (Table 6). By contrast, dry AD consumes less water. However, Angelonidi and Smith [73] commented that occasionally dry AD processes were also supplied with high water addition, which may be equivalent to 15 and 40% of the total mass of the digester feed. In this LCA study, considering that 80% of water demand is assumed to be supplied by recycled water from the digester, the fresh water demand for 1 tonne of incoming waste is 0.296 m³, which is lower than the volume found in the literature. However, this water usage in AD system is still identified as the potential environmental hotspot in current study as causing large contribution to ODeplet, which is the result of the intensive usage of membrane to produce tap water in Singapore context.

Co-digestion of FW with sludge from WTP is a promising way to reduce the emission of ozone depleting substances (up to 53%) and decreases the demanding on the stressed Singapore water supply system. For example, in Ulu Pandan Water Reclamation Plant, the second largest municipal wastewater treatment plant in Singapore, the TS content in the primary sludge is 2% and the TS content in the thickened active sludge is 4% [77]. Co-digestion of food waste with these two type sludge in the existing digester would require little or no supplementary water addition. Furthermore, extra benefits could be achieved, such as improved methane yield and accelerated methane production rate, because co-digestion allow the utilization of the nutrients and microbe in both substrate to optimise the digestion process and take the advantage of synergistic effect of microorganisms [78].

4.5. Separated handling of kitchen and table waste

Two factors determine the success of the AD plants. One is the biogas generation potential of the feedstocks, as the high biogas yield raises the economic efficiency as well as the environmental benefits of the treatment plant. The other is the impurity level of the incoming waste, since the high percentage of impurities in the feedstock can cause technical problems in the AD facility (e.g., clogging of the anaerobic digestion reactor due to inert materials). Compared with table FW, kitchen FW has a 30% lower biogas yield and 2 times higher impurity content. Thus, it is intuitive to exclude the less ideal feedstock (kitchen FW) from the AD process. The scenario "ADinci-separate" models the disposal strategy, which sends the kitchen FW to an incineration plant and only treats the table FW in an AD plant. This strategy is practically feasible in Singapore eateries, which employs working staffs dedicated to cleaning the dining table and collecting the unfinished meals for disposal. The kitchen FW was carried separately to the garbage bin by the cooking staff for each stall. The mass flow for this scenario is presented in Fig. 5(a) and more detailed information could be found in Supplementary materials (Fig. S2).

Fig. 6 demonstrates that the ADinci-separate scenario performs worse than ADinci (table and kitchen waste disposed together in an AD plant) by 6% to 144% in all the impact categories except for Eutro, Odeplet and POC. ADinci-separate has fewer burdens in these three impact categories owing to lower water consumption and less exhaust gas from the biogas engine for digesting table FW only. The better environmental profile of ADinci in other categories is because bioconversion of one tonne of kitchen FW in an AD plant can export 706 MJ of electricity compared with the output electricity of 469 MJ during the incineration of kitchen FW. Therefore, the implications are as follows: the more biodegradable waste can be diverted away from incineration, the more environmental benefits that can be attained.

4.6. Sorting efficiency

At the time of the waste sample collection, no source separation activities were being conducted at the two sample eateries. The analysis of the waste fraction showed that table waste contained 7% impurities, and kitchen waste contained 23% impurities, resulting in a weighted average of 16%. This study attempted to explore the changes in the environmental profile if source segregation was promoted and the impurity level could be reduced to 10% or even 5%. The mass flow for these two sorting scenarios is presented in Fig. 5(b), (c) and more detailed information could be found in Supplementary Materials. Fig. 6 shows that all the impact scores improve with the decrease in the impurity level. The largest change is observed in Acid, with the impact score improved by 16% and 27% if a 10% and 5% impurity degree can be achieved, respectively. The influence of sorting on the other impact categories is within 6%. These results are in line with the results from Jin et al. [50], who also observed variances up to 3% if the impurity level was lowered from 9.4% to 6.8%.

Table 7 demonstrates that the changes in this study are mainly due to the savings on electricity, water and transportation by sorting. Compared with the scenario with 5% impurity level, additional 8% electricity and 2% water under non-sorting conditions are consumed to reject the contaminant during pretreatment and handle the unremoved impurities in the following biological process. The reject transportation

## Page 14

distance could also be reduced up to 50% by sorting, as less non-biodegradable waste is transported to an AD plant, and, consequently, less reject is retransferred to an incineration plant. However, the benefits from the transportation reduction play a detectable but limited role due to the short distance (4 km) between the AD and incineration plants assumed in this study as well as the general small impact of the transportation in environmental impacts. This observation agrees well with the findings from other studies, which also reveal the small importance of transports to the overall environmental impact [34-35]. The minor influence of source sorting in this study could be also attributed to two other possible reasons. First, unlike the impurity level of approximately 50% or above reported by other researchers for separately collected organic fractions of municipal solid waste [33,53,79], the impurity level (16%) considered here is much lower, which may not be able to manifest the importance of sorting. Second, due to the lack of reliable data, the technical failures induced by impurities are not quantified by this work, such as pipe clogging, inefficient mixing, and explosion by the pressure build up under the thick floating layer [79].

5. Conclusions

A transparent and comprehensive environmental evaluation was conducted on four waste-to-energy options for the treatment of FW generated in Singapore eateries. Significant efforts have been spent to guarantee the quality of LCA data to accurately reflect the local context by characterizing local FW, scrutinizing site process specifications and testing reports, and reviewing previous publications. The investigation on two eateries revealed that on average local residence generated 118 g of table FW and 91 g of kitchen FW per person per meal. Together with the national population data, it was estimated that approximately 1000 tonnes of FW with an impurity level of 16% were produced in local eateries daily.

LCA results showed that compared to incineration, AD scenarios exported more electricity and achieved significant improvement in all the impact categories except for Eutro and POC, while the poorer performance of AD in Eutro and POC was caused by high NOx and CO emissions from the biogas engine. The treatment method of digestate also influenced the environmental profile. As the compost product can substitute the chemical fertilizer, the combination of digestate composting with AD received the best scores except for GW. The gasification of digestate emitted the least GHG gases because of the additional electricity generated to replace the grid mix and the carbon storage in the produced biochar.

Analysis of the LCA results provides the following suggestions for the decision maker: (1) ADcom and ADgas not only recover renewable energy from FW but also save natural resources and reduce ash disposal due to the production of compost or biochar. (2) Considering the high ODP burdens of local freshwater production, the co-digestion of sewage sludge and FW is a promising way to reduce the water consumption as well as the associated negative impacts on the ozone layer. (3) Stricter local regulations of biogas engines are recommended for NOx and CO, which at the current limit level are found to largely contribute to Eutro and POC in the AD process and reduce the competitiveness of AD as a sustainable solution for FW conversion. (4) Although source segregation is a possible way to increase the environmental performance of the AD system, its impacts are limited by the current system setting. (5) Collecting only table FW can be a practical way to reduce the impurity level and increase the biodegradability of AD feedstock. However, treating kitchen FW together with table FW in AD is more preferred, as it provides larger environmental benefits compared to incineration.

Acknowledgement

This research/project is supported by the National Research Foundation, Prime Minister's Office, Singapore under its Campus for Research Excellence and Technological Enterprise (CREATE) programme. The authors would also like to thank Dr. Weiyi Wu for his great contribution in the FW collection and characterization.

Appendix A. Supplementary material

Supplementary data associated with this article can be found, in the online version, at http://dx.doi.org/10.1016/j.aperng.2018.05.062.

References

[1] Yang J, Chen B. Global warming impact assessment of a crop residue gasification project-A dynamic LCA perspective. Appl Energy 2014;122:269-79.
[2] Dias GM, Ayer NW, Kariyapperuma K, Thevathasan N, Gordon A, Sidders D, et al. Life cycle assessment of thermal energy production from short-rotation willow biomass in Southern Ontario, Canada. Appl Energy 2017;204:343-52.
[3] Li W, Loh KC, Zhang J, Tong YW, Dai Y. Two-stage anaerobic digestion of food waste and horticultural waste in high-solid system. Appl Energy 2016;209:400-8.
[4] Ho WS, Hashim H, Lim JS, Lee CT, Sam KC, Tan ST. Waste Management Pinch Analysis (WAMPA): application of Pinch Analysis for greenhouse gas (GHG) emission reduction in municipal solid waste management. Appl Energy 2017;185:1481-9.
[5] Zhao Y, Deng W. Environmental impacts of different food waste resource technologies and the effects of energy mix. Resour Conserv Recycl 2014;92:214-21.
[6] Esen M, Yuksel T. Experimental evaluation of using various renewable energy sources for heating a greenhouse. Energy Build 2013;65:340-51.
[7] Kan X, Zhou D, Yang W, Zhai X, Wang C-H. An investigation on utilization of biogas and syngas produced from biomass waste in premixed spark ignition engine. Appl Energy 2018;212:210-22.
[8] Hakawati R, Smyth BM, McCullough G, De Rosa F, Rooney D. What is the most energy efficient route for biogas utilization: heat, electricity or transport? Appl Energy 2017;206:1076-87.
[9] Moretti M, Van Dael M, Malina R, Van Passel S. Environmental assessment of waste feedstock mono-dimensional and bio-refinery systems: combining manure co-digestion and municipal waste anaerobic digestion. J Cleaner Prod 2018;171:954-61.
[10] Yao Z, Li W, Kan X, Dai Y, Tong YW, Wang CH. Anaerobic digestion and gasification hybrid system for potential energy recovery from yard waste and woody biomass. Energy 2017;124:133-45.
[11] Dussan K, Monaghan RFD. Integrated thermal conversion and anaerobic digestion for sludge management in wastewater treatment plants. Waste Biomass Valorization 2018;9:65-85.
[12] Yao Z, You S, Ge T, Wang CH. Biomass gasification for syngas and biochar coproduction: energy application and economic evaluation. Appl Energy 2018;209:43-55.
[13] Yang Z, Koh SK, Ng WC, Lim RCJ, Tan HTW, Tong YW, et al. Potential application of gasification to recycle food waste and rehabilitate acidic soil from secondary forests on degraded land in Southeast Asia. J Environ Manage 2016;172:40-8.
[14] Jia R, Qu Z, You P, Qu D. Effect of biochar on photosynthetic microorganism growth and iron cycling in paddy soil under different phosphate levels. Sci Total Environ 2018;612:223-30.
[15] Kan X, Yao Z, Zhang J, Tong YW, Yang W, Dai Y, et al. Energy performance of an integrated bio-and-thermal hybrid system for lignocellulosic biomass waste treatment. Bioresour Technol 2017;228:77-88.
[16] Simone M, Rana P. Supporting environmentally sound decisions for waste management-A technical guide to Life Cycle Thinking (LCT) and Life Cycle Assessment (LCA) for waste experts and LCA practitioners, Publications Office of the European Union; 2011.
[17] Iso.org, ISO 14044:2006 - Environmental management - Life cycle assessment - Requirements and guidelines. Available at: < http://www.iso.org/iso/catalogue_detail?csnumber=38498 > ; 2010.
[18] You S, Tong H, Armin-Hoiland J, Tong YW, Wang CH. Techno-economic and greenhouse gas savings assessment of decentralized biomass gasification for electrifying the rural areas of Indonesia. Appl Energy 2017;208:495-510.
[19] Usack JG, Gerber Van Doren L, Posmanik R, Labatut RA, Tester JW, Angenent LT. An evaluation of anaerobic co-digestion implementation on New York State dairy farms using an environmental and economic life-cycle framework. Appl Energy 2018;211:28-40.
[20] Zhao K, Ng TS, Kua HW, Tang M. Modeling environmental impacts and risk under data uncertainties. IISE Trans 2017;49:1150-9.
[21] Pérez-López P, de Vree JH, Feijoo G, Bosma R, Barbosa MJ, Moreira MT, et al. Comparative life cycle assessment of real pilot reactors for microalgae cultivation in different seasons. Appl Energy 2017;205:1151-64.
[22] Hansen TL, Jansen J, Davidsson A, Christensen TH. Effects of pre-treatment technologies on quantity and quality of source-sorted municipal organic waste for biogas recovery. Waste Manage (Oxford) 2007;27:398-405.
[23] Energy Market Authority, Singapore Energy Statistics 2016. Available at: < https://www.ema.gov.sg/Singapore_Energy_Statistics.aspx > ; 2016.
[24] Singapore Health Promotion Board,

## Page 15

Table 1: Summary of the study's findings on the impact of various factors on the success of online learning.

