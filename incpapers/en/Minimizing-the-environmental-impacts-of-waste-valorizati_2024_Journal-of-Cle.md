## Page 1

Minimizing the environmental impacts of waste valorization systems using multi-criteria life cycle optimization

Mohamed Abdallah \(^{a,b,*}\), Zakiya Rahmat-Ullah \(^{a,b}\), Mariam Hosny \(^{a,c}\), Sara Alsamadi \(^{a}\)

\(^{a}\) Department of Civil and Environmental Engineering, University of Sharjah, United Arab Emirates
\(^{b}\) Department of Civil Engineering, University of Ottawa, Ontario, Canada
\(^{c}\) Department of Civil Engineering, McGill University, Montreal, Canada

A R T I C L E I N F O

Handling Editor: Jing Meng

Keywords:
Life cycle assessment
Linear programming
Analytical hierarchy process
Multi-objective optimization
Waste to energy

A B S T R A C T

Unsustainable waste management practices impose severe environmental hazards, health risks, and financial burdens. Waste valorization systems have emerged to mitigate the negative impacts of landfilling while recovering finite materials and renewable energy. This study aims to develop a life cycle assessment (LCA)-based multi-criteria framework using linear programming to optimize municipal waste allocation to multiple valorization facilities. The developed optimization model minimizes the life cycle impacts of integrated waste management on several life cycle impact categories. A multi-criteria decision-making analysis is implemented to account for the relative importance of the examined environmental categories, and a sensitivity analysis is conducted to study the effect of varying the importance weights. The variation between different LCA methods, IMPACT, CML, and ReCiPe, is also investigated. The proposed framework is applied to Egypt based on local conditions and strategic priorities. The LCA findings reveal that processing recyclables in material recovery facilities enhances the environmental performance in all impact categories except ozone layer depletion. To achieve minimum environmental effects on the assessed impact categories, single objective models suggest the diversion of recyclables to material recovery facilities and non-recyclables to gasifiers. The Pareto front of IMPACT involves anaerobic digesters and incinerators, CML comprises composting facilities, and ReCiPe includes incinerators. Overall, this study provides a lifecycle-based decision-making guide for the planning and optimization of sustainable waste management systems, and highlights the potential variations in the outcomes of different LCA methods adopted.

1. Introduction

Global waste generation is projected to triple by 2050 (World Bank, 2020). In 2018, only 30% of the two billion tons of waste generated worldwide was managed through valorization systems, while the rest was disposed of in open dumps or landfills (World Bank, 2018). Current waste management practices contribute to 1.6 billion tons CO\(_{2}\)-eq per annum and are expected to increase by 49% in 2050 if no improvement occurs in the waste sector (World Bank, 2020; Sarkar et al., 2022). On the other hand, global energy demand is exponentially increasing, where 80% is supplied by the combustion of fossil fuels (Habib et al., 2021; IEA, 2022). In light of this, waste valorization, including recycling, composting, and waste to energy (WTE) systems, has drawn significant attention to mitigating the adverse environmental impacts while recovering the resource value of the waste. Life cycle assessment (LCA) has emerged as a powerful tool to thoroughly examine the environmental performance of waste valorization technologies. LCA identifies, quantifies, and evaluates the environmental impacts of the utilized resources and process products on human health and the environment (Feo and Malvano, 2009). To enhance the assessment further, multi-criteria optimization models have proven to be an efficient method in the planning, design, and operation of waste management systems. Such a framework incorporates constraints such as local conditions and uncertainties to customize integrated solid waste management (ISWM) strategies (Abdallah et al., 2021b).

1.1. Research gap

The existing literature has not addressed the variations associated with the different standard LCA methods, which could highly impact the outcomes of the LCA models. There is a lack of LCA-based optimization

## Page 2

Table 1. List of acronyms

| Acronym | Abbreviation |
|---------|--------------|
| AD      | Anaerobic digestion |
| AE      | Aquatic ecotoxicity |
| AHP     | Analytic hierarchy process |
| AP      | Acidification potential |
| COMP    | Composting |
| EP      | Eutrophication potential |
| ERM     | Environmental resource management |
| GAS     | Gasification |
| GHG     | Greenhouse gas |
| GW      | Global warming |
| GWP     | Global warming potential |
| HT      | Human toxicity |
| INC     | Incineration |
| IPCC    | Intergovernmental Panel on Climate Change |

studies to determine and compare the optimum waste management plan for each life cycle impact assessment (LCIA) category. Moreover, the literature did not account for the different weights of various environmental impact categories while framing the multi-objective optimization model. Such customized weights are critical as the relative importance of those categories would significantly affect the findings of the optimization models presented in previous studies. Each country has different challenges and environmental burdens that prioritize specific impact categories over others. For example, as per the Intergovernmental Panel on Climate Change (IPCC) classification, an annex country is committed to lowering its carbon emissions, which would increase the importance of minimizing the global warming potential (GWP) compared to other environmental categories. On the other hand, densely populated developing countries would prioritize human toxicity (HT) over other categories due to the severe health risks imposed by improper waste disposal and industrial pollution.

1.2. Research contribution

This research aims to establish an LCA-based optimization framework to allocate the different waste streams to various valorization systems towards minimum impact categories. To address one of the critical topics in LCA studies that has not been addressed before in the waste management sector, this research articulates the variation and limitations of different LCIA standard methods. The specific objectives of this study are to 1) determine the life-cycle impact of the examined ISWM strategies, 2) establish single criterion optimization models to minimize the adverse effects on each of the examined impact categories, 3) integrate the findings of single-objective optimization and local importance weights using analytic hierarchy process (AHP) into a multi-criteria framework to determine the optimum ISWM compromising all the objectives, and 4) compare the selected standard LCIA methods based on the assessment and optimization results. The examined waste management systems include recycling, composting, anaerobic digestion (AD), incineration, gasification, pyrolysis, and landfill gas (LFG) utilization. The waste streams comprise recyclables, biodegradable organics, non-recyclables, and waste processing by-products. Three LCIA methods, including CML, IMPACT, and ReCiPe, are utilized to determine the life-cycle environmental impacts of the waste valorization systems on acidification potential (AP), aquatic ecotoxicity (AE), GWP, HT, ozone layer depletion (OLD), and terrestrial eutrophication (TE). Subsequently, single- and multi-criteria optimization models are developed to determine the most environmentally viable ISWM plan. The proposed framework is validated on Egypt as an example of an emerging developing country. This paper provides a comprehensive environmental guide for decision-makers to improve the sustainability performance of ISWM, considering the local constraints and national strategic priorities. It can also aid policy makers in allocating resources more efficiently through prioritizing investments that have lower environmental impacts.

2. Literature review

Multiple studies have evaluated the environmental performance of waste management strategies involving valorization systems. Yao et al. (2019) studied the potential reduction of greenhouse gas (GHG) emissions from incineration plants in Beijing, China. It was found that replacing the power generated from fossil fuels with incinerators can reduce annual emissions by \(\approx 3000 \text{ Gg CO}_2\text{-eq (Yao et al., 2019)}\). Liu et al. (2021) also found that incineration of municipal solid waste (MSW) could emit 69% less GHG than landfilling (Liu et al., 2021). The environmental analysis conducted by Tan et al. (2015) in Malaysia showed that individual WTE systems, including LFG recovery, incineration, AD, and gasification, can reduce the carbon footprint by 58, 76, 79, and 83%, respectively compared to landfills. The study also examined the emissions of LFG recovery combined with incineration, AD, or gasification as part of ISWM strategies. The results showed more than a 65% reduction in the environmental impacts of all ISWM scenarios, which would be even greater if the avoided emissions from fossil fuel replacement were considered (Tan et al., 2015). Yaman (2020) investigated three ISWM strategies with waste valorization systems in Turkey and found that combining material recovery facilities (MRFs) and incinerators would significantly reduce the impacts of climate change (Yaman, 2020). Similarly, Yaman et al. (2020) concluded that a combination of recycling, composting, and incineration could lead to substantial environmental improvements in Saudi Arabia compared to landfilling (Yaman et al., 2020). Moreover, accounting for the waste processing by-product streams within the environmental analysis of ISWM strategies would lead to more accurate and realistic decision-making plans; this was studied by Abdallah and Elfeky (2021), who found that combusting the MRF rejects and the AD digestate can reduce the overall global warming (GW) impacts by 29 and 77%, respectively, compared to landfilling (Abdallah and Elfeky, 2021).

In the last decade, many studies have adopted an LCA approach to evaluate the environmental performance of waste management scenarios in the short and long term. Table 1 summarizes the LCA-based studies that investigated the environmental performance of waste valorization systems. The reviewed literature shown in Table 1 reveals considerable variation in findings among studies, even those assessing similar valorization systems, which reflects the strong effect of the local conditions and LCA methods employed in each case. Overall, it was found that the WTE systems can significantly cause various

## Page 3

Table 1
Life cycle assessment studies of municipal waste management systems.

| Country | Impact Method | Impact Category | Valorization System | Results | Reference |
|---------|---------------|----------------|----------------------|---------|------------|
| Egypt   | CML, IMPACT, ReCiPe | AP, AE, GWP, HT, OLD, TE | Material recovery, composting, AD, incineration, gasification, pyrolysis, landfilling with gas utilization | - Single objective optimization suggested material recovery and gasification of non-recyclables<br>- Multi-objective optimization results showed significant variation among the examined methods<br>- Integration of composting and landfill yielded the lowest impacts<br>- Incineration decreased the environmental impacts by 110%-900% compared to landfilling | Current study |
| Nepal   | -             | GWP, AP, EP     | Material recovery, composting, landfilling | - | Dangi et al. (2023) |
| China   | ReCiPe        | GWP, terrestrial AP, fossil resource scarcity, freshwater ecotoxicity potential | Incineration, composting, AD, landfilling | - | Liao et al. (2023) |
| India   | CML-1A       | GWP, EP, AP, ADP, POF | Material recovery, composting, landfilling | - Landfilling imposes detrimental impacts on GWP and EP<br>- Increasing the recycling rate could significantly decrease the adverse impacts on the environment<br>- Integrating material recovery, composting, and landfilling can reduce the impacts on GWP, EP, ADP, HT, and POF by 43, 11, 37, 22, and 42%, respectively, compared to only landfilling | Mandpe et al. (2022) |
| India   | CML-1A       | GWP, AP, EP, ADP, HT, POF | Material recovery, composting, AD, landfilling | - | Khandelwal et al. (2019) |
| Europe   | EDIP          | GWP, AP, TE, POF, HT via air, HT via solid, ecotoxicity via solid | Pyrolysis, gasification, gasification-melting, incineration | - Pyrolysis and gasification could reduce the impacts on TE, POF, HT via air, and AP<br>- Incineration was preferred over pyrolysis and gasification-melting towards GWP, AP, TE, and POF<br>- Installing MRFs before WTE plants and combining composting with AD would lower the overall life cycle environmental impacts<br>- Incineration significantly improved the overall impacts on GWP, AP, EP, and POF by more than 62% on average compared to landfilling | Dong et al. (2018) |
| Italy    | CML 2         | GWP, HT, AP, POF, ADP, EP | Material recovery, mechanical biological treatment, composting, incineration | - | Cremiato et al. (2018) |
| China   | EDIP 97       | GWP, AP, EP, POF | Incineration, AD, landfilling | - | Zhou et al. (2018) |
| Nigeria  | Eco-indicator 99 | Electricity generation potential, GWP, AP, dioxin/furan emission potential | Incineration, AD, landfilling with/without gas utilization | - A hybrid strategy of incineration and AD was favored in terms of GWP and AP | Ayodele et al. (2017) |

Where AD, MRF, GWP, AP, EP, ADP, POF, HT, OLD, and TE stand for anaerobic digestion, material recovery facility, global warming potential, acidification potential, eutrophication potential, abiotic depletion potential, photochemical ozone formation, human toxicity, ozone layer depletion, and terrestrial eutrophication, respectively.

environmental burdens in different parts of the world depending on the energy source being substituted, among other local conditions (Andreasi Bassi et al., 2017). The main goal of the reviewed studies was to assess the environmental footprint of different WTE systems. However, a more effective approach is to utilize those environmental assessments to decide the optimal and most sustainable technologies for each case. This would help decision-makers prioritize their plans and strategic investments accordingly. In this regard, Milutinović et al. (2017) evaluated the LCA of four ISWM plans in Niš, Serbia, and used an AHP to rank the strategies based on the importance weights assigned to different impact categories. That multi-criteria analysis concluded that processing recyclables in MRFs and organics in AD plants would minimize the environmental impacts (Milutinović et al., 2017).

Recently, optimization techniques have been widely applied to find efficient waste management solutions tailored to the specific needs and local constraints of case studies. However, only a few studies have adopted such models to obtain the optimum combination of waste management technologies toward achieving minimum environmental impacts. Maalouf and El-Fadel (2020) developed a software to optimize the environmental emissions and carbon credits of waste management strategies. The findings showed that combining material recovery, composting, and incineration can potentially reduce the emissions of developing and developed economies by 96 and 93%, the carbon credits by 26 and 4%, respectively, compared to the base scenario (Maalouf and El-Fadel, 2020). Similarly, Abdallah et al. (2021a) proposed an optimization framework to minimize the environmental footprint of ISWM in the United Arab Emirates. The optimum strategy reduced the GHG emissions by 98%, and involved processing recyclables in MRFs, biodegradable, and non-recyclables in incinerators, and disposing of the MRF rejects and ash in landfills (Abdallah et al., 2021a). Moreover, the genetic algorithm optimization model developed by Abdallah et al. (2021b) minimized GHG emissions by more than 78% compared to conventional landfilling (Abdallah et al., 2021b). Using a life-cycle approach, the environmental optimization results of Movahed et al. (2020) showed that the integration of recycling, composting, AD, incineration, and composting to manage the MSW in Tehran, Iran, could reduce emissions by up to 9675 Gg CO₂-eq (Movahed et al., 2020). Similarly, Lin et al. (2022) modelled an LCA-based optimization framework to address the trade-offs between human health, environment, and economic dimensions. The findings revealed that anaerobically digesting food waste reduced the impact on human health and ecosystem by 146 and 161%, respectively (Lin et al., 2022). Furthermore, the outcomes of the LCA-based mathematical optimization model, developed by Xu et al. (2022), proposed increasing gasification toward minimum GHG emissions.

Few studies established multi-objective optimization of different LCIA categories in the waste management sector. Komly et al. (2012) presented a multi-objective model to optimize the allocation of polyethylene terephthalate bottles towards minimum GWP, AP, and abiotic depletion. The findings revealed that the optimum strategy in France could be achieved at collection and incineration rates of 85 and 87%, respectively (Komly et al., 2012). Tasconie et al. (2016) proposed a multi-objective LCA-based optimization framework for waste allocation to MRFs, composting facilities, incinerators, and landfills towards minimum LCIA categories. The optimal strategy in Abruzzo, Italy, with respect to GWP, AP, HT, AE, and photochemical ozone formation (POF), included recycling glass and plastics while combusting the organic and commingled wastes (Tasconie et al., 2016).

3. Methodology

Fig. 1 depicts the methodology followed within the proposed framework, highlighting the significance of this study and leading to its ultimate goal, multi-objective optimization. This study presented an

## Page 4

Previous Studies (Current Literature)

Fig. 1. Methodological framework adopted in this study.

LCA of multiple waste valorization systems using three standard LCIA methods. The environmental impact categories under each method are evaluated and compared. Next, single- and multi-objective optimization models are developed to obtain the optimum combination of management facilities toward minimum environmental impacts. An AHP is carried out to incorporate the local importance weights of different impact categories in the multi-criteria optimization process. Hence, this generalized research methodology is based on quantitative computations of the LCA and multi-criteria optimization, which can be applied to any study area to derive its specific optimum waste management strategies.

3.1. Waste valorization

This study evaluated several ISWM strategies to identify the optimum scenario with minimum environmental implications. Waste valorization systems harvest the resource value of MSW through material or energy recovery, which reduces the environmental footprint. Table 2 demonstrates the flow of raw wastes and processing by-products through the examined facilities. This study divides the waste streams into 1) organics: food and yard wastes; 2) recyclables: paper, plastic, glass, and metal; and 3) non-recyclables: all other materials. The examined ISWM scenarios constituted landfilling (LF) along with various valorization techniques such as material recovery, composting (COMP), gasification (GAS), pyrolysis (PYR), incineration (INC), and anaerobic digestion (AD).

3.2. Life cycle assessment

The International Standard Organization (ISO) defined the framework to carry out an LCA in (ISO 14040-14044) (ISO, 2006). The methodology includes four phases: goal and scope definition, life cycle inventory analysis, life cycle impact assessment, and interpretation.

3.2.1. Goal and scope

This study aims to conduct a comparative LCA using different LCIA methods, IMPACT, CML-IA (baseline), and ReCiPe 2016, to evaluate the environmental impacts of processing various waste streams in the different valorization systems. The following mid-point impact categories were assessed: AP, AE, GW, HT, OLD, and TE. The management of 1 ton of produced MSW was selected as the functional unit to which all raw materials and products of the study are referenced. The system boundary included three waste streams (organics, recyclables, and non-recyclables) and seven waste management facilities (MRF, COMP, AD, GAS, PYR, INC, and LF). Table S1 lists the design capacity defined for each of those facilities. The scope of the study excluded the collection and transfer of MSW streams or by-products to their processing facilities.

3.2.2. Life cycle inventory

The waste and resources assessment tool for the environment, WRATE V4 software, was used to carry out the LCA (Gentil, 2006). WRATE utilizes the Ecoinvent database along with data compiled by the environmental resource management (ERM) in the United Kingdom. The software has built-in waste management facilities for collection, recovery, and disposal, with their process inputs and outputs acquired from Ecoinvent/ERM and customized to the actual waste quantity/ composition processed in each scenario. In the present study, the inventory of all materials, energy flows, and processes was extracted from the software to be utilized in the LCIA computations using three different impact assessment methods. The unique characterization and normalization factors of each LCIA method were obtained from SimaPro software and used to compute the life cycle impacts of the waste management scenarios; refer to the supplementary files for a full list of the compiled inventories and used factors.

3.2.3. Life cycle impact assessment

The LCIA is carried out using one midpoint method (CML) and two combined midpoint and endpoint methods (IMPACT and ReCiPe).

## Page 5

M迪point-oriented approaches use mechanisms that stop modeling in the early stages of the cause-effect chain before reaching endpoint categories. On the other hand, endpoint-oriented methods study the impacts up to the endpoint of the cause-chain covering all the environmental areas of protection, i.e., human health, ecosystem quality, climate change, and natural resources. CML contains 11 categories, while IMPACT and ReCiPe cover 14 and 18 midpoint categories, respectively (Menoufi, 2011). Table 3 summarizes the midpoint categories and the environmental protection areas of the selected LCIA methods (European Union, 2010; Jolliet et al., 2003; Menoufi, 2011). In this study, six common midpoint impact categories were selected for further analysis, including AP, AE, GWP, HT, OLD, and TE.

GWP impact category is an indication of climate change, which IPCC defines as “a change in the state of the climate that can be identified by changes in the mean and/or the variability of its properties, and that persists for an extended period, typically decades or longer”. Around 21% of solar radiation is absorbed by GHGs in addition to a fraction of the reflected infrared radiation from the planet surface; hence, atmospheric temperature depends on the amount of GHGs. Anthropogenic sources of \(CO_2\), \(O_3\), \(CH_4\), and \(N_2O\) are among the highest GHG contributors worldwide. OLD impact category indicates the observed reduction in the concentration of stratospheric ozone since the late 1970s. It causes a reduction in the absorbed solar radiation, which increases the UV radiation reaching the Earth’s surface. Meteorological factors such as strong stratospheric winds and low temperatures, in addition to the persistence of ozone-depleting chemicals, e.g., refrigerants and fire extinguishers, contribute to the annual cycle of ozone destruction over the poles. AP impact category is an indication of a fall in the system’s acid-neutralizing capacity by the addition of hydrogen ions or the uptake of cations by biomass. Examples of anthropogenic acidifying compounds include acidic anhydrides, such as sulfur and nitrogen oxides, ammonia mineralization to nitrate, and strong acids. Ecotoxicity is caused by the emission of a toxic substance into the terrestrial, freshwater, marine, or aerial environment. The toxic impact of a substance is determined by various driving factors, including emitted quantity, mobility, persistence, exposure patterns, bioavailability, and toxicity of emitted substances to aquatic and terrestrial environments, respectively. AE and TE impact categories may cause increased mortality, decreased mobility, growth, and reproduction rate, mutations, and variations in behavior, biomass, and activity. HT impact category is based on the same driving factors as ecotoxicity, while being specific for human toxicity. Chemical emissions may result in non-cancer diseases and/or an increased risk for cancer.

All methods apply the ozone depletion characterization model by the World Meteorological Organization to compute the OLD impact, whereas the GWP is calculated using the IPCC characterization model. The GWP computations use the 100-year horizon for CML and ReCiPe, and the 500-year horizon for IMPACT. Each LCIA method adapts a different characterization model for HT, AE, and TE; the CML, IMPACT, and ReCiPe follow Huijbregts et al. (2000), Pennington et al. (2005), and van Zelm et al. (2009) methodologies, respectively (M. A.J. Huijbregts et al., 2000; Pennington et al., 2005; Van Zelm et al., 2009). The CML and ReCiPe consider the effective dose affecting 50% of tested individuals in the HT category, whereas, IMPACT accounts for 10% only. Moreover, CML and IMPACT utilize Huijbregts et al. (2001) characterization model to determine the AP, while ReCiPe employs that of van Zelm et al. (2009) (Mark A.J. Huijbregts et al., 2000; Van Zelm et al., 2009).

Various assumptions were applied to facilitate the comparison among the studied LCIA methods, such as: (1) the human carcinogens toxicity and human non-carcinogens toxicity were merged to describe the HT impact in ReCiPe and IMPACT, (2) the freshwater aquatic ecotoxicity and marine aquatic ecotoxicity were combined to express the AE impact in CML and ReCiPe, and (3) terrestrial and aquatic acidification were joined to make up the AP in IMPACT. Each elementary flow in the obtained inventory was multiplied by its respective characterization factor, and the overall impact was determined by the following equation (Senitková and Bednárová, 2015):

\[
IS_{mj} = \sum_i \sum_k \sum_l (Q_{i,k,l} \times CF_{m,j,i,k,l}) \tag{1}
\]

Where \(IS\) is the impact score that determines the contribution of impact \(j\) in method \(m\), \(Q_{i,k,l}\) is the quantity of elementary flow \(i\) extracted at location \(k\) or emitted to compartment \(l\) at location \(k\), and \(CF_{m,j,i,k,l}\) is the characterization factor under impact category \(j\) in method \(m\) for elementary flow \(i\) extracted at location \(k\) or emitted to compartment \(l\) at location \(k\). Next, the overall impact of each method was determined by multiplying each impact score by its respective normalization factor as demonstrated below (Senitková and Bednárová, 2015):

\[
NS_{mj} = IS_{mj} \times NF_{mj} \tag{2}
\]

Where \(NS\) is the normalization score of impact category \(j\) in method \(m\) and \(NF\) is the normalization factor for impact category \(j\) in method \(m\). The obtained normalized scores for each waste valorization facility were normalized to a value from \(-1\) to \(1\) with respect to each impact category and method by applying the following equation:

\[
FS_{mj,f} = 1 - \left( \frac{abs \max NS_{mj} - NS_{mj,f}}{abs \max NS_{mj}} \right) \tag{3}
\]

Where \(FS\) is the final score of impact category \(j\) in method \(m\) for facility \(f\). This normalization was performed to facilitate the comparison between the LCIA methods as they apply normalization factors with significantly different ranges.

## Page 6

Optimization is a functional approach used to evaluate all possible combinations of waste management systems and propose an optimum strategy that satisfies the local constraints. Such a framework requires various input parameters, including waste characteristics, systems technologies, and local features. This study proposed an optimization model to allocate three waste streams, biodegradable, recyclables, and non-recyclables, to the selected management facilities towards minimum environmental impacts on various LCIA categories. To build a comprehensive framework, the three streams included the waste processing by-products, as follows.

1) MRF1: Recyclables are processed in MRF, recycling rejects are sent to the gasifier, and ash is landfilled.
2) MRF2: Recyclables are processed in MRF, recycling rejects are sent to the pyrolysis plant, and biochar is landfilled.
3) MRF3: Recyclables are processed in MRF, recycling rejects are sent to the incinerator, and ash is landfilled.
4) MRF4: Recyclables are processed in MRF, and recycling rejects are landfilled.
5) COMP1: Biodegradables are processed in a composting facility, and compost is marketed.
6) COMP2: Biodegradables are processed in a composting facility, and compost is landfilled.
7) AD1: Biodegradables are processed in AD, and digestate is marketed.
8) AD2: Biodegradables are processed in AD, and digestate is landfilled.
9) GAS: All waste streams are processed in the gasifier, and ash is landfilled.
10) PYR: All waste streams are processed in the pyrolysis plant, and biochar is landfilled.
11) INC: All waste streams are incinerated, and ash is landfilled.
12) LF: All waste streams are landfilled.

The baled materials from MRF are sold in the market. The following subsections presented single and multi-objective optimization models and multi-criteria decision-making frameworks. The input parameters of the developed models are characterized based on 1) \( F \): set of all the abovementioned scenarios where \( f \in [1, 12] \) and 2) \( M \): set of all MSW streams where \( m \in \{1, 2, 3\} \); 1: biodegradable. 2: recyclables, and 3: non-recyclables. The decision variables are represented in terms of \( x_i^m \), where \( f \in F \) and \( m \in M \), and donating the waste quantity of material \( m \) allocated to facility \( f \).

3.3.1. Single-objective optimization

To mitigate the environmental impacts on AP, AE, GWP, HT, OLD, and TE individually, an optimization model was developed, as follows:

\[
\begin{align*}
I_{i}^{MRF1} &= E_{i,MRF1}^2 \times x_1^2 \\
I_{i}^{MRF2} &= E_{i,MRF2}^2 \times x_2^2 \\
I_{i}^{MRF3} &= E_{i,MRF3}^2 \times x_3^2 \\
I_{i}^{MRF4} &= E_{i,MRF4}^2 \times x_4^2 \\
I_{i}^{COMP1} &= E_{i,COMP1}^1 \times x_5^1 \\
I_{i}^{COMP2} &= E_{i,COMP2}^1 \times x_6^1 \\
I_{i}^{AD1} &= E_{i,AD1}^1 \times x_7^1 \\
I_{i}^{AD2} &= E_{i,AD2}^1 \times x_8^1
\end{align*}
\]

(10)

\[
I_{i}^{GAS} = \sum_{m \in M} \left[ E_{i, GAS}^m \times x_9^m \right] \\
I_{i}^{PYR} = \sum_{m \in M} \left[ E_{i, PYR}^m \times x_{10}^m \right] \\
I_{i}^{INC} = \sum_{m \in M} \left[ E_{i, INC}^m \times x_{11}^m \right] \\
I_{i}^{LF} = \sum_{m \in M} \left[ E_{i, LF}^m \right] \times x_{12}^m
\]

(15)

\[
Min. \ I_{i} = I_{i}^{MRF1} + I_{i}^{MRF2} + I_{i}^{MRF3} + I_{i}^{MRF4} + I_{i}^{COMP} + I_{i}^{COMP} + I_{i}^{AD1} + I_{i}^{AD2} + I_{i}^{GAS} + I_{i}^{PYR} + I_{i}^{INC} + I_{i}^{LF}
\]

(16)

\[
\sum_{f \in F} x_{m}^f = waste_{m}, m \in M
\]

(17)

where \( I_{i}^{C} \) is the environmental impacts of strategy \( f \) on LCIA category \( i \), \( E_{ij}^m \) is the life cycle impacts emitted from processing a ton of waste material \( m \) using technology \( f \) on category \( i \), \( RR \) is the recovery rate of processing recyclables at MRF, \( GR \) is the fraction of waste rejected or produced as a by-product from a gasifier, \( x_{ij}^m \) is the decision variable denoting the amount of waste \( m \) in tons processed through strategy \( f \), \( PR \) is the fraction of waste converted to biochar using pyrolysis, \( AC \) is the ash content of the incinerated MSW, \( Di \) is the fraction of digestate produced from AD, \( IC_i \) is the impact category \( i \) that is being minimized, and \( waste_m \) is the total amount of waste generated of material \( m \). Equations (4)–(15) formulate the objective function represented by Equation (16) to minimize the impacts on category \( i \). Constraint (17) ensures a mass balance as the sum of material \( m \) sent to facility \( f \) equals the amount of material \( m \) generated. The design capacity of each facility was assumed to be equal to its feed waste. The environmental impacts of processing a ton of waste materials in the examined facilities on each LCIA category are computed using LCA as per section 3.2. The single-objective optimization models of all the impact categories under a specific method were aggregated as per section 3.3.2.

3.3.2. Multi-objective optimization

The multi-objective framework integrates the outcomes of single objective models and their importance weights to optimize the environmental impacts on all categories simultaneously (Ozarisoy and Altan, 2021). Three qualified local experts, with a robust background in LCA and over 15 years of experience in the waste management sector in Egypt, were selected to determine the significance of the assessed LCIA categories. To enhance response consistency and ensure adequate judgment, a Delphi process was followed, through which experts were invited to refine their inputs in subsequent iterations based on the average responses shared after each round (Abdallah et al., 2021a). The AHP model was employed to calculate the relative importance weight of each impact category according to local priorities. The evaluation scale was utilized in the distributed survey to rank the impact categories and develop a square comparison matrix that assigns the following values for their relative importance levels: 1, 3, 5, 7, and 9 for equally, moderately, strongly, very strongly, and extremely important, respectively (Ameen and Mourshed, 2019). The scores of reciprocal comparisons were obtained as the multiplicative inverse of the importance score. The relative importance of different attributes was determined according to the local requirements to minimize the overall environmental emissions. The length of the pair-wise matrix (\( i \times j \)) equals the number of criteria used in the decision-making process; 6 in this study. The diagonal element values, where the objective is being compared to itself, are assigned as 1, which indicates equal importance. Subsequently, the importance weights can be calculated as follows:

## Page 7

respectively, whereas the remaining 5% is generated from renewable sources, e.g., biofuels and waste, hydro, wind, and solar, which were used to define the energy mix in the LCA computations (IEA, 2019). Tables S2 and S3 demonstrate the default values of fuel-generating efficiencies, marginal fuel mix, and transmission losses, which were implemented in WRATE due to the lack of data in Egypt.

3.5. Sensitivity analysis

The Pareto front in the LCA-based multi-objective optimization models is mainly affected by the assigned importance weights. A sensitivity analysis was conducted to evaluate the impact of varying local priorities by assigning different weights to the examined LCIA categories. The obtained results from the AHP framework were employed in the sensitivity analysis, where the weights of the three categories having the highest local priorities were modified by ±10%; the weights of the other categories were adjusted equally with an opposite sign to maintain a total of 100%. Moreover, a multi-criteria model was developed considering all the assessed life cycle impacts to be equally important. The sensitivity analysis was carried out for all the studied LCA methods, i.e., IMPACT, CML, and ReCiPe.

4. Results and discussion

LCA-based optimization was carried out to determine the most environmentally viable ISWM strategy in the examined impact categories. The framework was deployed using IMPACT, CML, and ReCiPe standard LCIA methods. Local importance weights were incorporated in the analysis to customize the study based on national environmental priorities. The discussion presents the LCA outcomes and single-/multi-objective optimization analyses, highlighting the variation in outcomes between the different LCIA methods.

4.1. Life cycle assessment

The LCA findings are presented and discussed with respect to the different waste management strategies and LCIA methods.

4.1.1. Waste management facilities

Fig. 2 illustrates the normalized LCIA outcomes of the selected impact categories for the examined waste management scenarios using different computation methods. The studied LCIA methods showed that processing recyclables in MRFs has the lowest adverse environmental impacts on AP, AE, GWP, HT, and TE compared to the other facilities. This agrees with Abdallah and Elfeky (2021) findings, which showed MRFs to have the least AP impacts (Abdallah and Elfeky, 2021). This can be attributed mainly to the avoided emissions associated with mining and manufacturing new raw materials or incineration and landfilling of recyclables. However, gasification of recyclables showed better performance in the OLD category. This could be due to the high purity of renewable energy produced from diverting recyclables to gasifiers, which could be more effective in combating OLD compared to MRF. Overall, the LCA outcomes revealed that diverting the MRF rejects to gasifiers would have the lowest emissions. On the other hand, processing recyclables in incinerators had the highest environmental impacts on AP, GWP, and TE, while pyrolysis and landfilling had the most significant impacts on the other selected categories. The particulate matter,

### Table 4
Waste composition and quantities of Egypt in 2048.

| Waste | Organics | Recyclables | Non-recyclables | Total |
|-------|----------|-------------|----------------|-------|
|       | Food & Green | Paper & Card | Plastic | Glass | Metals | Wood | Rubber & Leather | Others |
| Fraction (%) | 58 | 13 | 12 | 3 | 3 | 1 | 2 | 8 | 100 |
| Quantity (million tons) | 26.548 | 5.950 | 5.493 | 1.373 | 1.373 | 0.458 | 0.915 | 3.662 | 45.773 |

### Table 5
Waste composition and quantities of Egypt in 2048.

| Waste | Organics | Recyclables | Non-recyclables | Total |
|-------|----------|-------------|----------------|-------|
|       | Food & Green | Paper & Card | Plastic | Glass | Metals | Wood | Rubber & Leather | Others |
| Fraction (%) | 58 | 13 | 12 | 3 | 3 | 1 | 2 | 8 | 100 |
| Quantity (million tons) | 26.548 | 5.950 | 5.493 | 1.373 | 1.373 | 0.458 | 0.915 | 3.662 | 45.773 |

## Page 8

operational emissions, and uncollected or escaped gases from those facilities could contribute to such results. Similar to the CML application by Dong et al. (2019), incineration contributed to the most GWP, whereas gasification had the highest negative AP and TE impacts among the examined thermochemical WTE facilities (Dong et al., 2019). AD of organic wastes achieved the highest positive impacts on GWP. This could be due to the collection and conversion of the high-GWP methane to energy products. The digestate produced from AD was sent to the

## Page 9

landfill in the abovementioned scenario. Landfilling of organic wastes showed the best performance on AP and TE, which could be attributed to the enhancement of pH and soil quality due to the degradation process. Gasification achieved the highest environmental points in all the other categories, except for AE of the CML method, where the composting facility outperformed. The best performance of non-recyclables in AP and OLD categories was achieved when processed in gasification plants. Such diversion could be due to the high quality of gases and end products produced from gasifiers.

4.1.2. Life cycle impact methods

Fig. 2. (continued).

## Page 10

environmental categories for the examined LCIA methods. The assessment of AP, GWP, and OLD by all methods demonstrated a similar trend for the studied facilities and waste streams as they were represented by the same unit in the characterization phase of LCIA. However, significant variations between the IMPACT, CML, and ReCiPe methods were observed in the AE, HT, and TE impact categories. For instance, the impact of composting the biodegradable wastes and marketing the resulting compost on AE using IMPACT, CML, and ReCiPe methods varied significantly with normalized values of -1, 0.04, and 0.96, respectively. IMPACT showed positive environmental impacts, while the other methods had adverse effects. IMPACT and CML revealed that selling compost in the market could positively affect AE compared to

## Page 11

Fig. 3. (continued).

landfilling, whereas the outcome of ReCiPe showed the opposite. Moreover, diverting recyclables to pyrolysis plants had the worst environmental impacts on AE using IMPACT, while landfilling was the least favorable using CML and ReCiPe. Similarly, IMPACT showed that incinerating non-recyclable wastes has the highest effect on AE, while the other methods revealed that landfilling the non-recyclables performs the least. IMPACT and ReCiPe agreed that incinerating the biodegradables is the least favorable strategy for AE, while CML showed that landfilling is the worst. In addition, CML and ReCiPe had similar waste management approach, while IMPACT showed different waste allocation. It should be noted that the variation between the methods is due to the different procedures each methodology follows and the number of

## Page 12

midpoint and endpoint categories they include. In conclusion, the method followed in carrying out the LCA highly affects the results; thus, the research studies should select the proper LCIA method based on their study boundary and local priorities.

4.2. Single-objective optimization

The single-objective optimization models were utilized to determine the most favorable ISWM strategy for each criterion, i.e., minimum AP, AE, GWP, HT, OLD, and TE. The proposed framework optimized the allocation of biodegradable, recyclable, and non-recyclable waste streams and the processing by-products to the selected waste valorization facilities. Table 5 summarizes the optimization results for each environmental category using three different LCIA methods. The optimization model of GWP using IMPACT resulted in the lowest environmental impacts among the other categories. This value can be achieved through diverting the readily biodegradable to AD plants, processing the recyclables in MRFs, and disposing of the processing by-products and the other waste fractions. Such a strategic plan improved the GWP by 60.4% compared to the current local conditions. Similarly, the adverse impacts on GWP were also the lowest using CML and ReCiPe by following the same allocation. The allocation of organic waste was in line with that proposed by Lin et al. (2022). The proposed strategy to minimize the AP included processing the recyclables in MRFs, non-recyclables and MRF rejects in gasifiers, and landfilling the biodegradable wastes for all the methods. The findings of AE and HT varied significantly among the different methods in terms of the computed impact values and the proposed waste allocation. To minimize the impacts on aquatic ecotoxicity, the optimum CML and ReCiPe models suggested gasifying biodegradable and non-recyclables, while the IMPACT method recommended the biological treatment of organic wastes through composting. Such variation is due to the fact that the characterization and normalization factors of each LCIA method were developed and tailored based on multiple assumptions and on the characteristics of a specific region. Overall, the optimized strategies towards minimizing the environmental impacts on most categories proposed the processing of non-recyclables and MRF rejects in gasification plants, which can be attributed to the high efficiency of such systems in waste to energy conversion, thus emitting less pollution. This conclusion is similar to the results of Xu et al. (2022), where increasing the gasification ratio resulted in the lowest environmental impacts. Moreover, all the models proposed processing recyclables in MRF, except for OLD, due to the negligible emissions of recycling. The obtained results from optimization models also showed high uncertainty and imprecision among the LCIA methods. Therefore, an LCA method should be selected before optimization based on the midpoint and endpoint categories of each method and the local priorities.

4.3. Multi-criteria decision making

This section discusses the findings of the multi-criteria decision making, by introducing the AHP outcomes for the different examined impact categories, which were utilized to carry out the multi-objective optimization.

4.3.1. Analytical hierarchy process

Table 6 presents the relative importance of the impact categories indicated by three local environmental experts. The values were

## Page 13

Table 5
Optimum waste allocation of single objective models.

| LCIAMethod | Category | MRF | COMP | AD | GAS | LF | Impact Value (MPt) | By-product Destination |
|------------|----------|-----|------|----|-----|----|-------------------|----------------------|
| IMPACT     | Acidification | R |     | NR | O  | -16,166,555 | MRF rejects → GAS |
|            | Aquatic ecotoxicity | R | O | NR | -26,960,437 | Compost → market |
|            | Global warming | R | O | NR | -44,484,138 | Digestate → LF |
|            | Human toxicity | R | O + NR | -13,875,061 | MRF rejects → LF |
| CML         | Ozone layer depletion | O + R + NR | -3,015,878 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | O + NR | -14,364,220 | MRF rejects → LF |
|            | Acidification | R | NR | O | -16,793,276 | MRF rejects → GAS |
|            | Aquatic ecotoxicity | R | O + NR | -21,079,441 | MRF rejects → GAS |
|            | Global warming | R | O | NR | -44,942,115 | Digestate → LF |
|            | Human toxicity | R | O | NR | -12,335,633 | MRF rejects → LF |
| ReCiPe     | Ozone layer depletion | O + R + NR | -3,105,881 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -15,464,669 | MRF rejects → INC |
|            | Acidification | R | NR | O | -16,642,295 | MRF rejects → GAS |
|            | Aquatic ecotoxicity | R | O + NR | -7,944,633 | MRF rejects → GAS |
|            | Global warming | R | O | NR | -45,094,267 | Digestate → LF |
|            | Human toxicity | R | O | NR | -15,372,269 | MRF rejects → LF |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R + NR | -6,389,481 | GAS ash → LF |
|            | Terrestrial ecotoxicity | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Acidification | R | NR | O | -1,461,387 | MRF rejects → INC |
|            | Aquatic ecotoxicity | R | O + NR | -1,461,387 | MRF rejects → INC |
|            | Global warming | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Human toxicity | R | O | NR | -1,461,387 | MRF rejects → INC |
|            | Ozone layer depletion | O + R

## Page 14

considered a part of the existing biogenic cycle and thus neglected (IPCC, 2006). The optimum strategy was to market the digestate where no major emissions were produced. The scenario also proposed diverting non-recyclables to incinerators and landfilling the ash and other wastes, as shown in Fig. 4a. From other sustainability perspectives, such allocation could substitute fossil fuels with renewable energy sources, providing economic gains (Suryawan et al., 2023). Marketing the digestate would also improve the circular economy. The multi-criteria optimization findings of the CML method suggested composting biodegradables and diverting compost and all other waste streams to landfills, as shown in Fig. 4b. The absence of WTE plants in this method can be due to their massive energy requirements and the high reliance of Egypt on fossil fuels to generate energy. Moreover, the emissions avoided from substituting fossil fuel with renewable energy from WTE plants were not considered in the LCA computations using WRATE.

On the other hand, as shown in Fig. 4c, the multi-criteria optimization findings of the ReCiPe method, similar to IMPACT, proposed diverting waste streams to WTE systems, i.e., AD and INC. The rationale behind such allocation could be the high efficiency of the collection and conversion processes of the produced gases in both systems, thus minimizing their emissions. Alternatively, the optimum allocation based on ReCiPe involved incinerating biodegradables and disposing of the resulting ash and other wastes. Such diversion can be attributed to the carbon emissions avoided due to incinerating organic wastes (Rogoff and Scree, 2011), as well as the heat recovery potential of incinerators. However, combusting recyclables was not selected due to the high carbon fractions of plastic wastes that would have significant impacts on the assessed categories. The allocation patterns of organic and non-recyclable wastes were in line with the proposed waste management plan of Abdallah et al. (2021a,b). In common, waste valorization systems have multiple socio-economic benefits, including increasing waste diversion from landfills, recruitment of local workforce, and enhancing the circular economy through optimizing resource allocation (Cucina, 2023). Overall, the observed variation in the findings of LCA-based optimization indicates the different priorities and factors each LCIA method accounts for, the high uncertainty associated with the methods, and the significant variation in the methodology followed for characterization and normalization calculations.

4.4. Sensitivity analysis

Table 7 presents the different importance weights assigned to the examined LCIA categories for the sensitivity analysis. The analysis involved modifying the weights of the three categories having the highest local priorities by ±10%, while adjusting the weights with an opposite sign to ensure a total of 100%. As shown, the reduction models increased the relative significance of categories beyond the top three, whereas the other models underscored the importance of the highest three categories. Moreover, the impact of assigning equal relative weights to all the assessed LCIA categories was investigated. Multi-criteria optimization was conducted for each case, employing the selected LCA methods of IMPACT, CML, and ReCiPe to study the impact of local uncertainties on the optimal waste management plan.

Table 8 summarizes the outcomes of the sensitivity analysis using the three studied methods. The multi-criteria optimization results of the IMPACT method revealed considerable deviations in waste allocation patterns compared to those obtained using the initial local priorities. The allocation scheme of organic wastes remained unchanged when the importance weights of AE, HT, and GWP were increased by 10%. In contrast, the management plan for recyclables shifted from landfilling to incineration, which could be attributed to the adverse impacts of landfilling the recyclables on those categories, as per the calculations of the IMPACT method. However, the HT-prioritizing model suggested landfilling the non-recyclables over incineration, which could be due to the high levels of heavy metals in the particulate matter and ash generated by incinerators, thus imposing severe health risks on the respiratory and digestive systems (Ma et al., 2023). The Pareto front of 10% reduction in AE, HT, and GWP using the IMPACT method proposed composting as the optimum organic waste management technique, leading to positive health and environmental impacts, e.g., nutrient retention and soil acid neutralization, thus improving the HE and AP (Goldan et al., 2023).

The optimization model with equal importance of impact categories, along with the 10% reduction models, showed comparable allocation patterns for both IMPACT and CML methods. This correlation can be traced back to the several IMPACT categories that were adopted from the characterization method of CML (Jolliet et al., 2003). These CML models mainly suggested composting the organics and landfilling the rest, which aligns with the findings using the initial preferences. The Pareto front of prioritizing HT and GWP yielded pyrolysis plants for recyclables due to its reduced hazardous air pollutants, e.g., dioxins and furans, that have adverse effects on human health (Chormare et al., 2023). On the other hand, the management plans proposed by the ReCiPe models were notably different from those of IMPACT and CML. The optimum strategies mainly constituted incineration plants. The multi-criteria ReCiPe models with a 10% increase in the importance of AE, HT, and GWP suggested combusting the organics and landfilling the remaining waste, similar to the optimum waste allocation with the initial weights. It is worth mentioning that CML and ReCiPe originated in the Netherlands, while IMPACT was introduced in Switzerland. However, all impact categories considered in the present study were modelled for Europe, except GWP and OLD, which were modelled globally. Additionally, ReCiPe provides a country-specific validation option for AP. This difference in characterization techniques of each assessment method justifies the significant variations among their results. Overall, the findings of the sensitivity analysis suggest that the choice of the LCA method would significantly impact the findings of the study; hence, results should be interpreted carefully, and outcomes should not be generalized.

4.5. Limitations and future recommendations

There were certain assumptions that may have an impact on the specific findings of this research, e.g., (1) default values in the WRATE software for fuel generating efficiencies, marginal fuel mix, and transmission losses were utilized due to the lack of local data, and (2) multiple impact categories were combined to facilitate the comparison between the studied LCIA methods as explained in section 3.2.3. Additionally, differences exist between the examined LCIA methods, which could have affected the results of this study, including: (1) differences in the implemented GWP framework as defined by IPCC for each LCIA

## Page 15

method, where CML and ReCiPe applied the GWP 100a, and IMPACT utilized the GWP 500a, (2) the LCIA methods implemented different units for multiple impact categories as summarized in Table S4; however, this effect was eliminated by the normalization of results in the LCIA stage, and (3) differences in the origin country of the LCIA method, in which CML and ReCiPe were founded in the Netherlands, whereas IMPACT was produced in Switzerland (Senitková and Bednárová, 2015), and ReCiPe represents a methodological update of CML.

The economic feasibility of the selected waste valorization systems was not assessed as it was outside the scope of the study. However, it is recommended to perform a comprehensive life cycle costing (LCC) for the examined systems, along with the LCA. The LCC parameters can also be included to identify an optimized, cost-integrated, sustainable solution. Moreover, an eco-efficiency analysis could be implemented to represent the combined effect of LCA and LCC for each waste valorization alternative. The analysis could be extended by incorporating a social life cycle assessment, which will offer invaluable insights into the socio-economic dimensions, including societal well-being, employment opportunities, equity, and community engagement, thus fostering a more holistic and inclusive approach towards determining the optimal waste management strategy. Existing policies could be explored to assess the practicality of applying the identified optimal strategies, which would highlight potential regulatory barriers and facilitate the formulation of tailored strategies aligning with governmental frameworks, economic viability, and social acceptance for effective and sustainable implementation. The temporal and spatial variability of the waste composition and quantity can also be considered in future LCA and optimization frameworks. Additionally, the application of different LCIA methods can be investigated in other study areas to be compared to the present study. The study findings can be exploited to

## Page 16

identify and adopt suitable waste management technologies for countries facing similar challenges. In addition, the outcomes of the study can assist in optimizing resource allocation by understanding the environmental implications associated with different waste management alternatives. The shift to valorization techniques fosters stakeholders to invest in the waste management sector, advocating for sustainability and creating job opportunities and economic activities.

5. Conclusion

This study established an LCA-based optimization framework for the most sustainable waste allocation to several valorization systems, including MRF, AD, composting, incineration, gasification, pyrolysis, and disposal facilities. The waste streams comprised recyclables, non-recyclables, and biodegradable organics. An LCA was conducted using three LCIA methods, i.e., CML, IMPACT, and ReCiPe, that were compared in terms of the life-cycle environmental impacts of the examined facilities. The framework was deployed in Egypt as an example to customize the analysis based on local conditions. The LCA results showed a significant variation among the selected standard methods in terms of AE, HT, and TE impact categories, whereas AP, GWP, and OLD demonstrated similar environmental performance. MRF showed the best environmental performance with a normalized value of around -1 across all impact categories except OLD using CML. Gasification had the least environmental impact in terms of OLD, with a normalization value ranging from -0.19 to 0.42. The GWP had the highest positive environmental impacts among the other categories for all the assessed methods. Single- and multi-objective optimization models were developed to aid in strategic planning towards minimum environmental impacts. Generally, single objective results of all methods suggested processing recyclables in MRFs and diverting non-recyclables to gasification plants. However, the optimum allocation of biodegradable varied between different impact categories and LCIA methods. The GWP minimization model showed the lowest adverse environmental implications using all the methods, while OLD was found to have the highest impact on the environment using IMPACT and CML. An AHP analysis was carried out to determine the local priorities, where AE yielded the highest importance, followed by HT and GWP at 39, 23, and 22%, respectively. The multi-criteria framework based on the local importance weights revealed a significant variation in the optimization results among the standard LCA methods. The optimum strategy using CML involved COMP and LF facilities, whereas the proposed plans of IMPACT and ReCiPe included WTE systems, including AD and INC plants. A sensitivity analysis was conducted to study the impact of local priorities on the pattern of waste allocation. Overall, the outcomes of LCA coupling optimization showed significant deviation among the LCA methods, which can be attributed to the different procedures followed in developing such life-cycle methods.

CRediT authorship contribution statement

Mohamed Abdallah: Writing – original draft, Writing – review & editing, Supervision, Resources, Project administration, Methodology, Conceptualization. Zakiya Rahmat-Ullah: Writing – original draft, Software, Investigation, Formal analysis, Data curation. Mariam Hosny: Writing – original draft, Validation, Investigation, Formal analysis, Data curation. Sara Alsamadi: Visualization, Validation, Formal analysis, Data curation.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

No data was used for the research described in the article.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.141619.

References

Abdallah, M., Elfeky, A., 2021. Impact of waste processing byproducts on the carbon footprint of integrated waste-to-energy strategies. J. Environ. Manag. 280, 111839 https://doi.org/10.1016/j.jenvman.2020.111839.
Abdallah, M., Hamdan, S., Shabib, A., 2021a. A multi-objective optimization model for strategic waste management master plans. J. Clean. Prod. 284, 124714 https://doi.org/10.1016/j.jclepro.2020.124714.
Abdallah, M., Rahmat-Ullah, Z., Metawa, A., 2021b. Dynamic multi-objective optimization of integrated waste management using genetic algorithms. In: Soft Computing Techniques in Solid Waste and Wastewater Management.
Ameen, R.F.M., Mourshed, M., 2019. Urban sustainability assessment framework development: the ranking and weighting of sustainability indicators using analytic hierarchy process. Sustain. Cities Soc. 44, 356-366. https://doi.org/10.1016/j.scs.2018.10.020.
Andreasi Bassi, S., Christensen, T.H., Damgaard, A., 2017. Environmental performance of household waste management in Europe - an example of 7 countries. Waste Manag. 69, 545-557. https://doi.org/10.1016/j.wasman.2017.07.042.
Ayodele, T.R., Ogunjuyigbe, A.S.O., Alao, M.A., 2017. Life cycle assessment of waste-to-energy (WtE) technologies for electricity generation using municipal solid waste in Nigeria. Appl. Energy 201, 200-218. https://doi.org/10.1016/j.apenergy.2017.05.097.
Chormare, R., Moradeeya, P.G., Sahoo, T.P., Seenuvasan, M., Baskar, G., Saravai, H.T., Kumar, M.A., 2023. Conversion of solid wastes and natural biomass for deciphering the valorization of biochar in pollution abatement: a review on the thermo-chemical processes. Chemosphere 339, 139760. https://doi.org/10.1016/j.chemosphere.2023.139760.
Columbia Public Health, 2019. Egypt. Comp. Heal. Policy Libr. Summary [WWW Document]. https://www.publichealth.columbia.edu/research/comparative-health-policy-library/egypt-summary#:~:text=HEALTHINDICATORS%20DEMOGRAPHICS,Egypthasexperienced&text=Nothereatsare,andlifeexpectancyis71.1&text=Withover100millionpeople,Middl. (Accessed 25 March 2022).
Cremiato, R., Laura, M., Tagliaferri, C., Zaccariello, L., Lettieri, P., 2018. Environmental impact of municipal solid waste management using Life Cycle Assessment: the effect of anaerobic digestion, materials recovery and secondary fuels production. Renew. Energy 124, 180-188. https://doi.org/10.1016/j.renene.2017.06.033.
Cucina, M., 2023. Integrating anaerobic digestion and composting to boost energy and material recovery from organic wastes in the Circular Economy framework in Europe: a review. Bioresour. Technol. Rep. 24, 101642 https://doi.org/10.1016/j.biteb.2023.101642.
Dangi, M.B., Malla, O.B., Cohen, R.R.H., Khatiwada, N.R., Budhathoki, S., 2023. Life cycle assessment of municipal solid waste management in Kathmandu city, Nepal – an impact of an incomplete data set. Habitat Int. 139, 102895 https://doi.org/10.1016/j.habitatint.2023.102895.
Dong, J., Tang, Y., Nzihou, A., Chi, Y., Weiss-Hortala, E., Ni, M., 2018. Life cycle assessment of pyrolysis, gasification and incineration waste-to-energy technologies: theoretical analysis and case study of commercial plants. Sci. Total Environ. 626, 744-753. https://doi.org/10.1016/j.scitotenv.2018.01.151.
Dong, J., Tang, Y., Nzihou, A., Chi, Y., 2019. Key factors influencing the environmental performance of pyrolysis, gasification and incineration Waste-to-Energy technologies. Energy Convers. Manag. 196, 497-512. https://doi.org/10.1016/j.enconman.2019.06.016.
Feo, G. De, Malvano, C., 2009. The use of LCA in selecting the best MSW management system. Waste Manag. 29, 1901-1915. https://doi.org/10.1016/j.wasman.2008.12.021.
Gentil, E., 2006. WRATE: Waste LCA for Municipal Waste Strategies. Nottingham. Golder Assoc. no date.
Goldan, E., Nedeff, V., Barsan, N., Culea, M., Panainte-Lehadus, M., Mosengetu, E., Tomozei, C., Chitimus, D., Irimia, O., 2023. Assessment of manure compost used as soil amendment—a review. Processes 11, 1-16. https://doi.org/10.3390/pr11041617.
Habib, M.S., Asghar, O., Hussain, A., Imran, M., Mughal, M.P., Sarkar, B., 2021. A robust possibilistic programming approach toward animal fat-based biodiesel supply chain network design under uncertain environment. J. Clean. Prod. 278, 122403 https://doi.org/10.1016/j.jclepro.2020.122403.
Hassan, K.E

## Page 17

texto subscintes in life cycle assessment. Part I: calculation of toxicity potentials for 181 substances with the nested multi-media fate, exposure and effects model USES-LCA. Chemosphere. https://doi.org/10.1016/S0045-6535(00)00030-8. IEA, 2019. In: Data and Statistics [WWW Document]. https://www.iea.org/data-and-statistics/data-browser?country=EGYPT&fuel=Energy supply&indicator=TESbySource. IEA, 2022. In: Energy Statistics [WWW Document]. https://www.iea.org/data-and-statistics/data-tools/energy-statistics-data-browser?country=WORLD&fuel=Energy supply&indicator=TESbySource. (Accessed 25 November 2023). IPCC, 2006. Volume 5 waste - chapter 4 biological treatment of solid waste. 2006 IPPC guide. Natl. Greenh. Gas Invent. 4, 1-4.8. ISO, 2006. Environmental Management - Life Cycle Assessment - Principles and Framework 2006. https://doi.org/10.1136/bmj.332.7550.1107. Jolliet, O., Margni, M., Charles, R., Humbert, S., Payet, J., Rebitzer, G., Rosenbaum, R., 2003. IMPACT 2002+: a new life cycle impact assessment methodology. Proc. United States Natl. Museum 32, 411-424. https://doi.org/10.5479/si.00963801.32-1531.411. Khalifa, E., 2011. Safe wastewater use in AGRICUTURE in Egypt : case study. Water 1-16. Khandelwal, H., Thalla, A.K., Kumar, S., Kumar, R., 2019. Life cycle assessment of municipal solid waste management options for India. Bioresour. Technol. 288, 121515 https://doi.org/10.1016/j.biortech.2019.121515. Komly, C.E., Azzaro-Pantel, C., Hubert, A., Pibouleau, L., Archambault, V., 2012. Multiobjective waste management optimization strategy coupling life cycle assessment and genetic algorithms: application to PET bottles. Resour. Conserv. Recycl. 69, 66-81. https://doi.org/10.1016/j.resconrec.2012.08.008. Liao, N., Li, F., Zhang, H., He, P., 2023. Life cycle assessment of waste management in rural areas in the transition period from mixed collection to source-separation. Waste Manag. 158, 57-65. https://doi.org/10.1016/j.wasman.2023.01.008. Lin, Z., Ooi, J.K., Woon, K.S., 2022. An integrated life cycle multi-objective optimization model for health-environment-economic nexus in food waste management sector. Sci. Total Environ. 816, 151541 https://doi.org/10.1016/j.scitotenv.2021.151541. Liu, Y., Chen, S., Chen, A.Y., Lou, Z., 2021. Variations of GHG emission patterns from waste disposal processes in megacity Shanghai from 2005 to 2015. J. Clean. Prod. 295, 126338 https://doi.org/10.1016/j.jclepro.2021.126338. Ma, W., Huang, Z., Cui, J., Borel, A., Chen, G., Qiao, Z., Lou, Ziyang, Fellner, J., 2023. Inhalation health risk assessment of incineration and landfill in the Bohai Rim, China. Chemosphere 314. https://doi.org/10.1016/j.chemosphere.2022.137588. Maalouf, A., El-Fadel, M., 2020. A novel software for optimizing emissions and carbon credit from solid waste and wastewater management. Sci. Total Environ. 714, 136736 https://doi.org/10.1016/j.scitotenv.2020.136736. Mandpe, A., Bhattacharya, A., Paliya, S., Pratap, V., Hussain, A., Kumar, S., 2022. Life-cycle assessment approach for municipal solid waste management system of Delhi city. Environ. Res. 212, 113424 https://doi.org/10.1016/j.envres.2022.113424. Menoufi, K.A.I., 2011. Life Cycle Analysis and Life Cycle Impact Assessment Methodologies: A State of the Art. Dissertation. Milutinović, B., Stefanović, G., Dekić, P.S., Mijailović, I., Tomić, M., 2017. Environmental assessment of waste management scenarios with energy recovery using life cycle assessment and multi-criteria analysis. Energy 137, 917-926. https://doi.org/10.1016/j.energy.2017.02.167. Movahed, Z.P., Kabiri, M., Ranjbar, S., Joda, F., 2020. Multi-objective optimization of life cycle assessment of integrated waste management based on genetic algorithms : a case study of Tehran. J. Clean. Prod. 247, 119153 https://doi.org/10.1016/j.jclepro.2019.119153. Ozarisoy, B., Altan, H., 2021. A novel methodological framework for the optimisation of post-war social housing developments in the South-eastern Mediterranean climate: policy design and life-cycle cost impact analysis of retrofitting strategies. Sol. Energy 225, 517-560. https://doi.org/10.1016/j.solener.2021.07.008. Pennington, D.W., Margni, M., Ammann, C., Jolliet, O., 2005. Multimedia fate and human intake modeling: spatial versus nonspatial insights for chemical emissions in Western Europe. Environ. Sci. Technol. 39, 1119-1128. https://doi.org/10.1021/es034598x. Rogoff, M.J., Screve, F., 2011. Introduction and overview. In: Waste-to-Energy, pp. 1-7. Sarkar, B., Debnath, A., Chiu, A.S.F., Ahmed, W., 2022. Circular economy-driven two-stage supply chain management for nullifying waste. J. Clean. Prod. 339 https://doi.org/10.1016/j.jclepro.2022.130513. Šenitková, I., Bednárová, P., 2015. Life cycle assessment. JP J. Heat Mass Transf. https://doi.org/10.17654/JPHMTFeb2015.029.042. Singh, S.K., Chauhan, A., Sarkar, B., 2023. Sustainable biodiesel supply chain model based on waste animal fat with subsidy and advertisement. J. Clean. Prod. 382, 134806 https://doi.org/10.1016/j.jclepro.2022.134806. Suryawan, I.W.K., Septiariva, I.Y., Sari, M.M., Ramadan, B.S., Suhardono, S., Sianipar, I. M.J., Tehupieory, A., Prayogo, W., Lim, J.W., 2023. Acceptance of waste to energy technology by local residents of jakarta city, Indonesia to achieve sustainable clean and environmentally friendly energy. J. Sustain. Dev. Energy, Water Environ. Syst. 11, 1-17. https://doi.org/10.13044/j.sdews.d11.0443. Tan, S.T., Ho, W.S., Hashim, H., Lee, C.T., Taib, M.R., Ho, C.S., 2015. Energy, economic and environmental (3E) analysis of waste-to-energy (WTE) strategies for municipal solid waste (MSW) management in Malaysia. Energy Convers. Manag. 102, 111-120. https://doi.org/10.1016/j.enconman.2015.02.010. Tascione, V., Mosca, R., Raggi, A., 2016. Optimizing the environmental performance of integrated waste management scenarios by means of linear programming : a case study. J. Clean. Prod. 112, 3086-3096. https://doi.org/10.1016/j.jclepro.2015.10.016. Jucino, European, 2010. International reference life cycle data system (ILCD) handbook : analysing of existing environmental impact assessment methodologies for use in life cycle assessment. Eur. Community 115. United Nations, 2020. In: World Population Prospects [WWW Document]. https://popu lation.un.org/wpp/Download/Standard/Population/. Van Zelm, R., Huijbregts, M.A.J., Van De Meent, D., 2009. USES-LCA 2.0-a global nested multi-media fate, exposure, and effects model. Int. J. Life Cycle Assess. 14, 282-284. https://doi.org/10.1007/s11367-009-0066-8. World Bank, 2018. What a Waste 2.0 A Global Snapshot of Solid Waste Management to 

