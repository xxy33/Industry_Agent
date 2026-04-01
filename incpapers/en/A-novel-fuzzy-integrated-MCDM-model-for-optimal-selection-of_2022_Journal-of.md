## Page 1

A novel fuzzy integrated MCDM model for optimal selection of waste-to-energy-based-distributed generation under uncertainty: A case of the City of Cape Town, South Africa

Moshood Akanni Alao \(^{a, *}\), Olawale Mohammed Popoola \(^{a}\), Temitope Raphael Ayodele \(^{b}\)

\(^{a}\) Department of Electrical Engineering & Centre for Energy and Electric Power, Tshwane University of Technology, Pretoria, South Africa
\(^{b}\) Department of Electrical and Electronic Engineering, University of Ibadan, Ibadan, Nigeria

ABSTRACT

The aim of this paper is to select appropriate waste-to-energy (WtE) technology considering both subjective perspective of decision-maker and objective evaluation of the actual performance metrics of each alternative. Based on this premise, a novel hybrid multi-criteria decision making method based on Fuzzy-analytic hierarchy process (Fuzzy-AHP), Fuzzy-Entropy and Fuzzy-Multi-Objective Optimization on the basis of Ratio Analysis plus full multiplicative form (Fuzzy-MULTIMOORA) is applied as a decision tool. In this study, four (4) alternative WtE technologies (i.e., anaerobic digestion, incineration, pyrolysis and gasification) with fourteen (14) sub-factors that cut across four sustainability aspects (i.e., technical, economic, environmental and social factors) are considered. The applicability of the model is tested for a WtE technology selection in the City of Cape Town, South Africa. The result obtained reveals that for all the alternatives considered, the most sustainable WtE technology for investment in the City of Cape Town follows the order: anaerobic digestion > gasification > pyrolysis > incineration. Sensitivity analysis shows a high degree of consistency, robustness, and stability in the obtained results. The current work recommends that the integration of anaerobic digestion and gasification should be promoted as it has the potential to offer a well-balanced WtE technology compared to the stand-alone systems. Although, the case study is a city in South Africa, the methodology could be applied for selecting WtE technology in any developing countries' city with similar waste characteristic and economic nature like that of South Africa.

1. Introduction

The sustainable development goals (SDGs) of the United Nations (UN) stipulated that by year 2030, cities especially in developing countries should ensure reduction in the adverse per capita environmental impact (i.e., SDG-11.6) (Khan and Kabir, 2020). Currently, waste management in Africa and other developing countries is based on a linear economy where materials are made, used, and disposed of in landfills (Joseph and Prasad, 2020). To be able to meet the target of SDG-11.6, there should be a paradigm shift towards transition from linear to circular economy where 3 R's of reuse, recycle and recovery are of paramount importance. In South Africa for instance, the National Waste Management Strategy (NWMS) has mandated municipalities to implement alternative waste management solutions to divert waste from landfill and minimize environmental degradation (GreenCape, 2019).

Another important goal of SDG (i.e., SDG-7) emphasizes access to affordable, reliable, sustainable and modern energy for all by year 2030. The current means of power supply is dominated by burning fossil fuels which is found to be unsustainable and environmentally unfriendly. The research problem of this work is premised on environmental and energy supply sustainability. Therefore, recovering energy from waste could be a promising alternative. Some of the benefits of waste-to-energy (WtE) systems include (1) mitigating the free-rider problem (2) minimizing the environmental hazard (3) producing cleaner and renewable energy (4) creating employments for local people. But to effectively harvest energy from waste in an economically viable, socially acceptable and environmentally friendly way, it is expedient to select the most sustainable WtE technology among various alternatives which can concomitantly satisfy and stay afloat of the tripod stands of sustainability factors including technical, economic, environmental and social. However, selection of

\(*\) Corresponding author.
E-mail addresses: 220417476@tut4life.ac.za, moshoodakanni4u@yahoo.com (M.A. Alao).

https://doi.org/10.1016/j.jclepro.2022.130824
Received 3 August 2021; Received in revised form 28 January 2022; Accepted 1 February 2022
Available online 4 February 2022
0959-6526/© 2022 Elsevier Ltd. All rights reserved.

## Page 2

appropriate WtE technology involves qualitative and quantitative parameters which are usually conflicting (Kharat et al., 2019). For example, a WtE technology may have cheaper installation cost but is expensive to maintain. Another may be friendlier to the ambient but has expensive installation and maintenance costs. So, making best choice among these alternatives may be problematic for decision-makers. Due to heterogeneous and conflicting nature of factors and criteria for selecting WtE technologies, a multi-criteria decision-making method (MCDM) is an appropriate approach to choose the best alternative WtE technology because it can concurrently synthetize these conflicting criteria and achieve a trade-off among them. The objective of this paper therefore is to select appropriate WtE technology by considering a hybrid approach that integrates the subjectivity in the experts' judgments with the objectiveness of the performance metrics of the alternatives such that a balanced and compromised choice is made in the final decision.

1.1. Motivation

One motivating drive for this study is drawn from the fact that generally the overall outcome of any MCDM technique depends largely on the weights of the evaluation criteria. Perhaps the most critical input in any MCDM method is the assignment of criteria weights which could be obtained using objective, subjective or combinative methods. Subjective methods rely on the supremacy of the decision-makers' or experts' preferences based on their knowledge and expertise. On the other hand, objective methods lay emphasis on the actual performance of the alternatives based on the evaluation criteria. Each of these techniques has its own advantages and disadvantages. The imprecision and uncertainty in the expert's judgment are the main disadvantages of subjective approach which might lead to unreliable results while the objective methods deny the inputs from the expertise and experience of decision-makers in the final decision-making. A combinative method integrates the subjective and objective methods such that there could be a leverage on the benefits and shortcomings of each method and better results are produced. Therefore, to make an optimum selection, combining the subjective opinions of the experts with the actual performance of different alternatives stands to be the most suitable approach such that the advantages of both methods can be harnessed (Alemi-Ardakani et al., 2016). In real life situation, human opinions are characterized by vagueness, imprecision and uncertainty. Decision makers or experts express their feelings or preference for a particular alternative based on certain attributes in linguistic terms. In order to capture the imprecision and uncertainty in the experts' judgment, the fuzzy set is applied where linguistic variables are transformed into fuzzy numbers that can be further manipulated. Due to the popularity, rooted mathematical foundation and vast application for practical selection problems, Fuzzy Analytic Hierarchy Process (Fuzzy-AHP) and Fuzzy-Entropy methods have been considered as the subjective method and objective method, respectively.

Again, selection among different alternatives requires the application of method(s) that are robust, efficient and effective. Multi-Objective Optimization based on Ratio Analysis plus full multiplicative form (MULTIMOORA) is a relatively new MCDM method that is based on three integrated compromise methods. It has the advantages of simple mathematical calculation and solution stability which is independent of any extra parameter settings unlike other MCDM such as WASPAS, VIKOR, CODAS, GRA etc., Extending the traditional MULTIMOORA to fuzzy environment will take care of the vagueness and uncertainty in the experts' judgments.

2. Literature review

Sustainability is key in selecting waste-to-energy technology. A technology is said to be sustainable if it satisfies all the sustainability factors of technical, economic, environmental and social simultaneously. Several studies have considered mono-criterion for the selection of waste-to-energy technology (Afrane et al., 2021). Based their work only on economic and technical sustainability factors for the selection of waste-to-energy technology suitable for investment in Ghana (Ayodele et al., 2017). have considered environmental sustainability via life cycle assessment (LCA) technique to select various waste-to-energy technologies for some select locations in Nigeria (Soltani et al., 2016). combined life cycle cost (LCC) and LCA with the economic and environmental sustainability perspectives for the selection of waste treatment method for Metro Vancouver in Canada (Agaton et al., 2020). developed a model for economic feasibility of waste-to-energy technologies for implementation in the Philippines. Selection of waste-to-energy technologies based on singular criterion such as economic (Agaton et al., 2020) or environmental (Ayodele et al., 2017) is not only sub-optimal but also unsustainable. While LCA and LCC are two independent approaches that can only respectively and effectively account for the environmental and economic impacts of resources or material throughout their life cycle, MCDM methods are able to aggregate many factors (homogeneous or heterogeneous) (Soltani et al., 2016) to obtain a balanced and compromise outcome in a sustainable manner. Therefore, MCDM approaches are better suited for sustainable selection of waste-to-energy selection problem because they can concurrently synthetize these conflicting criteria and achieve a trade-off among them.

Considering different MCDM models (Rahman et al., 2017), utilized AHP for selecting appropriate WtE technologies suitable for implementation for Dhaka City, Bangladesh. Another work performed by (Khan and Z Kabir, 2020) employed SMARTER technique for the evaluation and selection of WtE technologies fit for application in Bangladesh. Selection of energy recovery from municipal solid waste in Mauritius was undertaken by (Neehual et al., 2020) using AHP method. In the work of (Ali et al., 2018), TOPSIS and AHP methods were applied for selecting and ranking of alternative waste-to-energy technologies for the city of Lahore, Pakistan (Fetanat et al., 2019). integrated F-DEMA-TEL, ANP and SAW approaches for the selection of waste-to-energy technologies for the city of Behbahan, Iran. Similarly, AHP was applied by (Siregar et al., 2018) to evaluate the waste-to-energy conversion technology in Bantargebang landfill located in Indonesia (Yap and Nixon, 2015). incorporated BOCR with AHP for the selection of waste-to-energy technologies for UK and India (Arkan et al., 2017). used PROMETHEE and Fuzzy TOPSIS for the selection of waste management disposal methods suitable for the city of Istanbul, Turkey (Alao et al., 2020). utilized entropy and TOPSIS to select waste-to-energy technologies for the city of Lagos, Nigeria (Luo et al., 2021). combined HFLTS and GRA to select alternative municipal solid waste management (MSWM) scenarios for a local government area in Beijing, China (Kharat et al., 2019). adopted Fuzzy-Delphi, Fuzzy-AHP and Fuzzy-TOPSIS for the selection of waste treatment and disposal methods in Mumbai, India (Adenuga et al., 2020). employed AHP to select waste-to-energy technologies for the Western Cape in South Africa (Afrane et al., 2021). adopted Fuzzy TOPSIS for selecting waste-to-energy technologies based on techno-economic factors for Ghanaian context. A research based on the application of type-2 neurotrophic numbers for the selection of factors contributing to failures in the adoption of smart technologies for medical waste management system in Istanbul, Turkey was undertaken by (Torkayesh et al., 2021). Table 1 shows some MCDM techniques for waste-to-energy selection problem.

Additionally, there are some combinations of other MCDM methods under fuzzy environment for application in different fields other than waste-to-energy selection. Table 2 shows the applications of some of recent studies using hybrid MCDM in different fields.

From Tables 1 and 2, it is revealed that from a plethora of literatures where a hybrid MCDM is applied for selection problem, more emphasis is laid on subjective evaluation based only on experts' judgment. It is argued that considering only subjective perspective and neglecting

## Page 3

Table 1Some previous studies using various MCDM techniques for waste-to-energy technology selection.

| MCDM technique | Main selection criteria | Weighting methods | References |
|----------------|-------------------------|------------------|-------------|
|                | Technical | Economic | Environmental | Social | Objective | Subjective |
| HFLTS, GRA     |                 |                  |                 |          |             |             |
| Entropy, TOPSIS |                 |                  |                 |          |             |             |
| SAW, TOPSIS     | X                 | X               | X               | X       |             |             |
| TOPSIS, PROMETHEE |                 |                  |                 |          |             |             |
| AHP            |                 |                  |                 |          |             |             |
| Fuzzy-DEMATEL, Fuzzy-ANP, Fuzzy-SAW | | | | | | |
| TOPSIS, AHP     |                 |                  |                 |          |             |             |
| ANP, Fuzzy-MABAC |                 |                  |                 |          |             |             |
| SMARTER        |                 |                  |                 |          |             |             |
| BOCR, AHP      |                 |                  |                 |          |             |             |
| TOPSIS, PROMETHEE, PROMETHEE II | | | | | | |
| AHP            |                 |                  |                 |          |             |             |
| DS-FBWM, Extended VIKOR | | | | | | |
| Fuzzy-Delphi, Fuzzy-AHP, Fuzzy-TOPSIS | | | | | | |
| Game theory, AHP, LCA and LCC | X | | | | | |
| Fuzzy-TOPSIS     |                 |                  |                 |          |             |             |
| Fuzzy-DEMATEL, Fuzzy-ANP, Fuzzy-VIKOR | X | X | | | | |
| Fuzzy-AHP, Fuzzy-Entropy, Fuzzy-MULTIMOORA | | | | | | |

HFLTS: Hesitant fuzzy linguistic term set; GRA: grey relational analysis, SMARTER: Simple Multi Attribute Rating Technique Exploiting Ranks BOCR: Benefits, Opportunities, Costs and Risks; F-DEMATEL: fuzzy decision-making trail and evaluation laboratory; ANP: Analytic network process; SAW: simple additive weighting, AHP: Analytic hierarchy process; PROMETHEE: Preference Ranking Organization Method for Enrichment Evaluations; F-MULTIMOORA: Fuzzy Multi-Objective Optimization based on Ratio Analysis plus full multiplicative form; TOPSIS: Technique for Order of Preference by Similarity to Ideal Solution.

Table 2Some recent applications of hybrid MCDM model under fuzzy environment.

| Hybrid MCDM approach | Application in different fields | Reference |
|------------------------|-------------------------------|------------|
| Fuzzy entropy, fuzzy COPRAS, fuzzy MULTIMOORA | Ranking of renewable energy sources | Alkan and K Albayrak (2020) |
| Fuzzy-BWM and fuzzy CoCoSo with Bonferroni | Sustainable supplier selection | Ecer and Pamucar (2020) |
| Fuzzy DEMATEL, entropy and fuzzy VIKOR | Machine tool selection | Li et al. (2020) |
| Interval rough numbers-Best-Worst Method and MARCOS | Offshore wind farm site selection | Deveci et al. (2021b) |
| Type-2 neutrosophic number based MABAC | Offshore wind farm site selection | Deveci et al. (2021a) |
| Fuzzy Hamacher WASPAS | Supply chain selection for electric ferry | Pamucar et al. (2021) |
| Fuzzy COPRAS, and fuzzy BCM | Stock selection | Narang et al. (2021) |
| WASPAS with Dombi Bonferroni | Workplace charging station selection | Erdogan et al. (2021) |

BCM: base criteria method; COPRAS: Complex proportional assessment; BWM: Best Worst Method; CoCoSo: Combined Compromise Solution; MARCOS: measurement of alternatives and ranking according to compromise solution; MABAC: multi-attribute border approximation area comparison; WASPAS: Weighted Aggregated Sum-Product Assessment.

Table 3Arithmetic operations for standard triangular fuzzy number.

| S/N | Operation | Triangular Fuzzy Number | Arithmetic Expression |
|-----|-----------|-----------------------|-----------------------|
| 1   | Addition  | \(\bar{a} \oplus \bar{b}\)     | \((a^l + b^l, a^m + b^m, a^a + b^a)\) |
| 2   | Subtraction | \(\bar{a} - \bar{b}\)       | \((a^l - b^l, a^m - b^m, a^a - b^a)\) |
| 3   | Multiplication | \(\bar{a} \otimes \bar{b}\)     | \((a^l \times b^l, a^m \times b^m, a^a \times b^a)\) |
| 4   | Scalar     | \(k \oplus \bar{a}\)      | \(k \times a^l, k \times a^m, k \times a^a\) |
| 5   | Division   | \(\bar{a} \div \bar{b}\)     | \(\left(\frac{a^l}{b^a}, \frac{a^m}{b^m}, \frac{a^a}{b^a}\right)\) |
| 6   | Power of fuzzy | \((\bar{a})^k\)         | \(((a^l)^k, (a^m)^k, (a^a)^k)\) |
| 7   | Power of scalar | \((\bar{a})^k\)       | \(((a^l)^k, (a^m)^k, (a^a)^k)\) |
| 8   | Inverse    | \(\bar{a}^{-1}\)       | \(\frac{1}{a^l}, \frac{1}{a^m}, \frac{1}{a^a}\) |

objective evaluation may result in weakened practicality of the chosen alternative (Li et al., 2020). Therefore, an approach that will integrate subjective perspective of the decision-maker and objective performance of the various alternatives will give a more acceptable result and effective decisions made therefrom.

2.1. Novelty, justification and contribution of the study

From the recent literature survey presented by (Vlachokostas et al., 2021) on multi-criteria methods for waste-to-energy technology selection and Table 1, it is observed that most of the recent state-of-the-art similar studies have either considered only subjective or objective method for determining the relative importance of evaluation criteria in waste management or waste-to-energy technology selection. However, considering only either subjective or objective method for weight determination may give rise to weakened practicality, and thus, making it difficult to choose the most important criterion for consideration. Again, sustainability is vital when selecting any energy generation system such as waste-to-energy system. However, most studies did not consider all these factor for the selection of waste-to-energy technology. Insufficient consideration of the aforementioned may affect the ranking of waste-to-energy technologies in the order of their suitability and sustainability for profitable investment.

In summary, (1) most researchers have based their evaluation on subjective weighting methods (2) traditional AHP or ANP method was mostly adopted for weight determination (3) considerations were only given to decision makers' judgment in the final evaluation indices (4) the objectivity of the evaluation indices was scarcely considered.

Based on the above findings, the novelty of this paper dwells on the need to fill this gap. This present work therefore proposes a novel hybrid method that will incorporate the subjective considerations of the decision-maker and objective performance evaluation of waste-to-energy technologies with an overall consideration of uncertainty and sustainability. The proposed novel hybrid method is termed Fuzzy-AHP, Fuzzy-Entropy and Fuzzy-MULTIMOORA.

The main advantage of a hybrid method is to neutralize the shortcomings and to complementarily take advantages of each composing method with the view to achieving a better result. For instance, fuzzy AHP is subjective based which allows decision-makers to understand the involved variables and their relationship by integrating all the judgments with structured links based on sound and simple mathematical

## Page 4

foundation (Vlachokostas et al., 2021). However, the flexibility and mutability in human opinions can lead to randomness and inconsistency in decision making. On the other hand, objective weighting methods such as the entropy method are a reflection of the collected or calculated data (decision matrix) and the weights are obtained by a mathematical method. However, the objective weighting methods do not capture the opinion of the decision makers and may therefore not be in agreement with actual rank of attributes (Hongjiu and Yanrong, 2015). By combining these approaches, it could specifically accommodate different scenarios where a group of designers are involved with different levels of experience (Alemi-Ardakani et al., 2016) such that there could be a trade-off between the subjectivity of decision-makers' judgement and objectivity in the decision matrix and bring forth much more acceptable results.

The justifications for the proposed hybrid method are: (1) although traditional AHP is reported to be mostly utilized method for waste-to-energy selection it is incapable of addressing vagueness, imprecision and uncertainty in the experts' opinion. To overcome this problem, an integration of fuzzy set theory with AHP (Fuzzy-AHP) was introduced by (Van-Laarhoven and Pedrycz, 1983). Fuzzy-AHP is capable of determining a more accurate and adequate judgments in real time when handling problems with imprecision and uncertainty (Wong and Li, 2008), hence the use of Fuzzy-AHP in this study. (2) the Fuzzy-Entropy method measures the amount of uncertainty contained in the information and determines the relative importance of the attributes that characterize the average intrinsic information transmitted to the decision maker (Garg et al., 2015). It has the advantage of computation simplicity compared to other objective weighting methods such as Criteria Importance through Inter-criteria Correlation method (CRITIC). Again, the criteria considered in this paper are almost independent of each other. Entropy weighting method is more suitable for criteria with strong independence (Wang et al., 2021). Therefore, the choice of Fuzzy-Entropy will take care of criteria independence and vagueness in information data. (3) Fuzzy-MULTIMOORA is a new powerful MCDM which incorporates three different sub-ordinate methods that are highly consistent, quite robust, comprehensible and comprehensive (Wang et al., 2021). Moreover, the calculation process of Fuzzy-MULTIMOORA method is not affected by any extra parameter (such as 'v' in VIKOR method, 'ξ' in GRA method and 'λ' in WASPAS method), so this approach is expected to be more stable for waste-to-energy selection problem. This work is novel as it is the first to apply these methods for waste management strategy and waste-to-energy technology selection problem.

Therefore, the contributions of this work are seven-fold:

1. A comprehensive decision-making framework for the selection of sustainable waste-to-energy technology is proposed.
2. An evaluation criteria system for sustainable waste-to-energy technology selection is constructed by consulting relevant literature and pertinent institutional reports.
3. A novel integrated fuzzy-based subjective and objective approach that incorporates subjective perspective of the decision-maker and objective performance of the various alternatives is adopted for combinative criteria weights determination.
4. The combinative weights are applied to Fuzzy-MULTIMOORA which enables the alternative evaluation from subjective and objective perspectives and provides the best alternative for decision makers.
5. Applicability of the proposed methods is tested on waste-to-energy selection problem for the City of Cape Town, South Africa.
6. Validation of the proposed methods through comparison with existing models and sensitivity analyses is carried out.
7. Managerial implications in terms of social, environmental and policy implications of the selected waste-to-energy technology are presented.

The rest of the paper is organized as follows: Section 3 gives a brief description of various waste-to-energy technologies and the selection criteria. Section 4 describes the Fuzzy set theory, Fuzzy-AHP, Fuzzy-Entropy and Fuzzy-MULTIMOORA. Section 5 discusses the proposed MCDM model while section 6 indicates the application of the proposed model. Section 7 discusses and validates the results with existing models and sensitivity analysis. Section 8 discusses the practical as well as sociopolitical implications of the selected technologies. Finally, section 9 draws conclusion and limitations of the study. All computations are actualized using MATLAB R2019a software.

3. Description of alternative waste-to-energy technologies

This section gives a brief insight into the various waste-to-energy technologies cum their energy generation potential.

3.1. Alternative waste-to-energy technologies

Broadly, the waste-to-energy conversions technologies are grouped into thermochemical and biochemical processes. Thermochemical processes extract energy from waste through intense heating under controlled oxygen flow. Incineration, gasification, plasma arc gasification and pyrolysis are thermochemical processes. The biochemical processes employ the activities of bacteria and other microorganisms to decompose biodegradable component of the waste and produces gaseous and slurry-like products. Examples of biochemical processes are anaerobic digestion, landfill gas recovery, fermentation, microbial fuel cell. A brief description of these technologies is presented as follows:

(1) Anaerobic Digestion (AD): This process entails the use of microorganisms to decompose biodegradable organic components in an oxygen lacking environment at a temperature ranging from 10 to 65 °C leading to the production of biogas (methane + carbon dioxide) and semi-solid residue called digestate (Fetanat et al., 2019). The biogas produced with a high concentration of methane in the range of 50–70% can be used for heat and power generation in combined heat and power (CHP) devices (Martinez-Ruano et al., 2019) or as transportation fuels for vehicle after purification (Fetanat et al., 2019). It was also reported by (Murphy and McKeogh, 2004) that 1 m³ of biogas produced from anaerobic digestion process can generate 2.04 kWh of electricity taking conversion efficiency of 35%. About 150 kg of methane can be generated from anaerobic digestion of 1 tonne of MSW considering 60% organic matter and 40% moisture (Scarlat et al., 2015) with about 426.36 kWh of electricity being produced from 1 tonne of biodegradable waste. Additional benefit is the use of the digestate as an organic fertilizer or soil conditioner for agriculture or horticulture purposes. However, due to heterogeneous nature of MSW, adequate waste pretreatment involving removal or separation of inorganic components is required to obtain homogeneous biodegradable feedstock prior to feeding into the digester (Ayodele et al., 2018). Therefore, waste separation units are required which may increase the installation costs of anaerobic digestion facilities.

(2) Landfill gas recovery (LFGR): This process is similar to AD where landfill gas is produced from biological decomposition of organic fraction of MSW deposited in landfills (Ayodele et al., 2018). The landfill gas having similar heating value to biogas can be collected and utilized for heat and electricity production using internal combustion engines, fuel cells, micro-gas turbine etc., This process produces leachate which contains harmful substances that can contaminate the soil and water, thus causing environmental pollution. Although landfilling is inexpensive, land constraint and other environmental hazards caused by air, water and land contaminations from the effluent are making this process unsustainable and is being considered unfit for large scale treatment of MSW.

## Page 5

(3) **Incineration (INC):** It is a thermochemical process in which waste mass is burned completely at high temperatures (700–1400 °C) leading to production of a huge amount of heat and flue gases. The main advantage of incineration is its capability to reduce the volume of waste by 80–90% and mass by 70–80% (Lombardi et al., 2014; Arena, 2012) leading to a significant reduction in the land space needed for landfilling and eventual elongation of the lifespan of the existing landfill sites. The flue gases emitted from the chimney could be hazardous but installation of flue gas cleaning system could significantly reduce the impact although at expense of the costs. The heat generated can be recovered to produce electricity, heat or both in combined heat and power (CHP) plants such as steam turbine.

(4) **Pyrolysis (PYR):** Pyrolysis is an advanced thermal treatment involving decomposition of solid waste in an environment totally deficient of air at high temperatures ranging from 300 to 900 °C (Chen et al., 2014) to produce different forms of energy carriers in solid (i.e., char), liquid (i.e., pyrolytic oil) and gaseous (i.e., syngas) forms depending on the operating temperature and heating time. The pyrolytic oil or syngas produced can be used for electricity generation through appropriate energy conversion devices such as gas engine, internal combustion engine and diesel engine.

(5) **Gasification (GAS):** In gasification, carbon-enriched feedstock are subjected to heating at high temperature in the range of 550–1600 °C under a well-controlled supply of oxygen. The amount of oxygen required is lower than the stoichiometric combustion (Kumar and R Samadder, 2017) to produce a mixture of combustible gases (mainly hydrogen and carbon monoxide) called syngas. The syngas produced can be used for electricity generation through gas turbine or in an internal combustion engine. In addition, higher-value products such as transportation fuels, chemicals, fertilizers can be produced from syngas.

In this study, anaerobic digestion, incineration, pyrolysis and gasification technologies are considered as methods for sustainable distributed electricity generation. The choice of these technologies is premised on their proven records of maturity and availability, possibility of being used in developing countries as well as their electricity generation potential. Landfill-gas-recovery (LFGR) process is not considered because of the current global drive to encourage activities and programs that are geared towards circular economy and maximum diversion of waste from landfills with the view to achieving sustainable development goal.

3.2. **Selection of sustainability evaluation criteria**

Sustainability provides a framework for integrating technical, economic, environmental and social interests into effective strategy (Khan and Z Kabir, 2020). With this in mind, the concept of sustainability has been adopted for the evaluation of various WtE technologies as distributed electricity generators in terms of the evaluation criteria. Based on literature survey and in consultation with experts in WtE industry and the academia, fourteen (14) sustainability sub-factors are identified spanning through technical, economic, environmental and social sustainability factors. The specific explanations of these sustainability sub-factors are presented as follows:

3.2.1. **Technical factor**

- **Electricity generation potential (GWh) (SF11) (Rahman et al., 2017; Afrane et al., 2021):** This refers to the amount of electricity recoverable from the technology. The greater the amount of electricity recovered the better for the technology
- **Overall System Efficiency (SF12) (%) (Neehual et al., 2020; Yap and Nixon, 2015):** Efficiency measures how much useful energy can be obtained from an energy source. Technology with higher overall efficiency is preferable
- **Technology maturity (SF13) (Rahman et al., 2017; Neehual et al., 2020):** It implies the developmental status of the technology i.e., either the technology is in the research stage or in commercial use. A mature and commercially available technology has reduced tendency for technology risks and has easy access to capital acquisition programs as well as reduced capital costs. A more mature technology is preferable.
- **Compatibility to local waste composition (SF14) (Yap and Nixon, 2015; Neehual et al., 2020):** The different characteristics of the local MSW such as organic composition, moisture and ash content as well as its chemical composition may have an impact on the energy performance of the plant

3.2.2. **Economic factor**

- **Plant establishment cost (SF21) (US\$) (Neehual et al., 2020):** This is the cost required to put the plant in place. It incorporates all the expenses incurred for the construction and implementation of the project. The initial capital cost is generally very high, but also vary according to the chosen technology and its production capacity. Technology with minimal cost is most preferable
- **Operation and maintenance costs (SF22) (US\$) (Neehual et al., 2020, Khan and Z Kabir, 2020):** These are the total money spent on the running of the plant throughout its lifetime. The operation and maintenance costs are also technology-dependent and vary according to the amount of wastes treated. Technology with lower operation and maintenance costs is preferable.
- **Net Present Value (SF23) (US\$) (Joseph and Prasad, 2020; Alao et al., 2020):** This is an economic indicator which shows the difference between the total present values of cash outflows and the cash inflows over the lifetime of the project. Its value must be positive for economic viability of the project.
- **Payback Period (SF24) (years) (Alao et al., 2020):** It the time at which the cost of investment equals operating cost. The payback period should be less than the project lifetime for viability of the project otherwise such project is unviable. The project payback period should be as low as possible.

3.2.3. **Environmental factor**

- **Greenhouse gas emission (SF31) (kg/ton) MSW (Luo et al., 2021):** The greenhouse gases comprise mainly of carbon dioxide (CO₂), methane (CH₄), di-Nitrous oxide (N₂O) etc., The CO₂ is the most potent greenhouse gas, which is about 32 times stronger than CH₄ in terms of climate change inclined effect. The lower the GHG emission potential of a technology, the better the technology
- **Dioxin and Furan Emission (SF32) (g/kWh) (Ayodele et al., 2017):** Dioxin and Furan are organic pollutants emitted due to incomplete combustion of fuels. Dioxin and Furan emissions are responsible for carcinogenic and respiratory disorders. These emissions must be stringently controlled and limited below the standard.
- **Land area requirement (SF33) (Ali et al., 2018; Rahman et al., 2017):** Availability of suitable site and size of land is very crucial for the establishment of a waste-to-energy plant. Land area could be a major constraint for the establishment of waste-to-energy plant especially in most developed countries such as Japan where there is land shortage. Therefore, waste-to-energy system which requires minimum land area is more preferable.

3.2.4. **Social factor**

- **Job creation (SF41) (Rahman et al., 2017; Arikan et al., 2017):** The implementation of a project is expected to provide new job opportunities. Implementation of a waste-to-energy technology is expected

## Page 6

to contribute to social development by providing new jobs for the local population.

o Social acceptability (SF42) (Wu et al., 2018): Social acceptability expresses the willingness of local population to the establishment of a waste-to-energy plant in their vicinity. Opposition by residents can heavily impact on the installation of waste-to-energy technology within a locality. Adequate strategies should be made to deal with the “Not-In-My-Back Yard” syndrome.

o People displacement (SF43) (Khan and Kabir, 2020): This sub-criterion is similar to social acceptability. The tendency of a technology to elicit products (solid, liquid or gaseous form) that can impact the good and healthy living can cause people to desert their habitat. Technology with low tendency for people displacement is most preferable (see Fig. 1).

4. Methodology

With reference to Fig. 2, the details of the proposed model will be presented in the following sub-section.

4.1. wt determination

In this section, the fuzzy set theory, Fuzzy AHP and Fuzzy Entropy methods will be briefly discussed.

4.1.1. Standard fuzzy set theory

The decision makers’ opinions are expressed in linguistic forms which are often imprecise and uncertain. In 1965, Zadeh (1965) introduced fuzzy set theory to deal with the imprecision and ambiguities in the personal judgments of the decision makers (Khan et al., 2019). For practical applications, each linguistic term will be translated into a fuzzy number using triangular or trapezoidal fuzzy numbers. Due to computational simplicity, triangular fuzzy numbers (TFNs) are mostly used to represent linguistic terms (Shukla et al., 2014). A TFN \(\tilde{A}\) is described as a set of three crisp numbers \(l, m\) and \(u\) as shown in Fig. 3 where \(nll'\), \(mm'\) and “\(u\)” imply the lowest, middle and highest possible values, respectively. The membership function is defined as in Equation (1).

Let \(\tilde{a} = (a^l, a^m, a^u)\) and \(\tilde{b} = (b^l, b^m, b^u)\) be two TFNs, the arithmetic operations for the standard fuzzy triangular fuzzy numbers are depicted in Table 2.

The distance between two TFNs (i.e., TFN \(\tilde{a}\) and TFN \(\tilde{b}\)) is obtained using the vertex technique as presented in Equation (2).

\[
\mu_{\tilde{A}}(x) = 
\begin{cases} 
0 & x < l \\
\frac{x - l}{m - l} & l \leq x \leq m \\
\frac{u - x}{u - m} & m \leq x \leq u \\
0 & x > u 
\end{cases}
\]

\[
dst(\tilde{a}, \tilde{b}) = \sqrt{\frac{1}{3} \left[ (a^l - b^l)^2 + (a^m - b^m)^2 + (a^u - b^u)^2 \right]}
\]

4.1.2. Fuzzy-AHP approach

Several Fuzzy-AHP techniques have been proposed by various researchers including logarithmic least square (LLMS) (Van-Laarhoven and Pedrycz, 1983) and Extent Analysis Method (EAM) proposed by Chang (1996). Due to computational simplicity and less execution time, the EAM has been widely used for weight determination in various studies such as in fog computing services (Ogundoyin and Kamil, 2020), software development (Khan et al., 2019), failure mode and effects analysis (Kutlu and Ekmekcioglu 2012) and energy planning (Kaya and Kahraman, 2011) to mention but a few. However (Wang et al., 2008), noticed a fundamental flaw in EAM due to the possibility of the Chang’s EAM to allocate a zero as a criterion weight value which was found unrealistic and inappropriate. Tyagi 1 et al. (Tyagi et al., 2018) developed an enhanced extent analysis method (eEAM) to overcome this fundamental problem. Therefore, this study applies the eEAM developed by (Tyagi et al., 2018). The following are steps for the Fuzzy-AHP based on enhanced extent analysis method.

![Fig. 1. Evaluation criteria for the waste-to-energy technology selection.](image-url)

## Page 7

Step 1 Criteria identification and pairwise comparison

The criteria to be used as the platform for decision-making are identified through literature survey and consultation with experts. Based on the identified criteria, experts were asked to make a qualitative assessment of the identified criteria/factor and sub-criteria/factor using a survey questionnaire approach.

Step 2 Formulation of fuzzy pairwise comparison decision matrix

Based on each expert's response, a fuzzy pairwise comparison matrix is formulated by converting the linguistic terms of each expert's opinion into TFNs using Table 4.

Step 3 Formation of decision matrix

A decision matrix (Equation (3)) is constructed by aggregating the fuzzy pairwise comparison matrices for all the experts using geometric mean (GM) approach (Khan et al., 2019) and Equations (4)-(6).

\[
X = \begin{bmatrix}
x_{11} & x_{12} & \cdots & x_{1n} \\
x_{21} & x_{22} & \cdots & x_{2n} \\
\vdots & \vdots & \ddots & \vdots \\
x_{n1} & x_{n2} & \cdots & x_{nn}
\end{bmatrix}
\quad (3)
\]

\[
x_{ij} = (a_{ij}^k, b_{ij}^k, c_{ij}^k) \text{ Where } k = 1, 2, \ldots, K \text{ and } i, j = 1, 2, \ldots, n
\]

\[
a_{ij} = \left[ \prod_{k=1}^{K} a_{ij}^k \right]^{\frac{1}{k}}
\quad (4)
\]

\[
b_{ij} = \left[ \prod_{k=1}^{K} b_{ij}^k \right]^{\frac{1}{k}}
\quad (5)
\]

## Page 8

where, 'a', 'b', and 'c' are the lower, middle and upper values of the TFN for each expert's response, respectively, and 'K' is the number of experts.

Step 5 Consistency Check

The quality of Fuzzy-AHP results strongly depend on the regularity and uniformity in the experts' judgments (Qazi and M Abushammala, 2020). The consistency check is determined using Equation (7).

\[
CR = \frac{CI}{RI} \tag{7}
\]

\[
CI = \frac{\lambda_{\text{max}} - n}{n - 1} \tag{8}
\]

where the (CR) is consistency ratio, (CI) is the consistency index and (RI) is random index.

\(\lambda_{\text{max}}\) is the eigenvalue decision matrix. It is computed by using the following formula

\[
\lambda_{\text{max}} = \sum_{j=1}^{n} (x_{ij}) \times w_i, \quad i, j = 1, 2, \ldots, n \tag{9}
\]

\[
w_i = \frac{\sum_{j=1}^{n} x_{ij}}{n} \tag{10}
\]

where \(n\) is the number of criteria/factor.

The value of RI depends on the dimension (order) of the comparison matrix. Table 5 shows the RI values for up to 15 criteria.

The acceptability limit of the CR depends on the size of the decision matrix (Saaty, 2008; Sindhu et al., 2016). The acceptable limit of CR is provided in Table 6.

If the value of CR obtained for a particular size of matrix is more than the predefined value provided in Table 6, it implies that the experts' judgments are incoherent and not acceptable; hence the evaluation process has to be repeated until consistency is reached. Otherwise, if the values obtained are within the range provided, the experts' judgments are consistent and acceptable and the decision taken based on such evaluation could be reliable.

Step 6 Determination of fuzzy extent values for each criterion

Let \(X = (x_1, x_2, x_3, \ldots, x_n)\) be the elements of the object set and \(Y = (y_1, y_2, y_3, \ldots, y_n)\) represent the elements of the goal set. For each object, an extensive analysis for each goal (g) is performed, respectively. Hence, for each object there are \(m\) extent analysis values that can be derived using the following notations.

\(R^1_{gi}, R^2_{gi}, R^3_{gi}, \ldots, R^m_{gi}\) \(i = 1, 2, \ldots, n\). Where \(r^i_{gi}, j = 1, 2, 3, \ldots, m\) are all TFNs.

Fuzzy synthetic extent value (FSV) of each \(i\)th criterion is obtained according to Equation 11

\[
S_i = \sum_{j=1}^{m} R^i_{gi} \otimes \left[ \sum_{i=1}^{n} \sum_{j=1}^{m} R^i_{gi} \right]^{-1} \tag{11}
\]

where \(S_i\) is the FSV. Since the comparison matrix for criteria is always a square matrix, then, \(n = m\).

After determining the FSVs for each criterion, the degree of possibility of the TFNs will be computed. For \(R_1\) and \(R_2\) are two TFNs such that \(R_1 = (l_1, m_1, u_1)\) and \(R_2 = (l_2, m_2, u_2)\) are two convex numbers, the degree of possibility of \(R_1 \geq R_2\) is presented as

\[
V(R_1 \geq R_2) = \sup_{x \geq z} [\min(\mu_{R_1}(x), \mu_{R_2}(z))] \tag{12}
\]

where \(x\) and \(z\) are the values corresponding to the membership function of each criterion/factor.

\[
V(R_1 \geq R_2) = 1, \quad \text{if and only if } m_1 \geq m_2 \tag{13}
\]

\[
V(R_2 \geq R_1) = hgt(R_1 \cap R_2) = \mu_{R_1}(d) \tag{14}
\]

where \(d\) is the ordinate of the highest point of intersection D between \(\mu_{R_1}\) and \(\mu_{R_2}\) as shown in Fig. 4.

The expression in Equation (16) can also be expressed as in Equation (17) (Tyagi et al., 2018)

\[
V(R_1 \geq R_2) = \begin{cases} 1, & m_1 \geq m_2 \\ \frac{l_2 - u_1}{(m_1 - u_1) - (m_2 - l_2)}, & l_2 \leq u_1 \\ \frac{-(l_2 - u_1)}{(m_1 - u_1) - (m_2 - l_2)}, & l_2 \geq u_1 \end{cases} \tag{15}
\]

For minimum degree of possibility of a convex fuzzy number to be greater than 1 convex fuzzy number, then

\[
V(R \geq R_1, R_2, \ldots, R_m) = \min(V(R \geq R_l), l = 1, 2, \ldots, m) \tag{16}
\]

\[
d(C_i) = \min(V(R_l \geq R_j), (j, l = 1, 2, \ldots, n), j \neq l) \tag{17}
\]

The weight of each criterion is determined by first determining the weight vector and later normalizing it to obtain a non-fuzzy weight vector of the criteria. This is presented in Equations (18) and (19).

Table 5
Random Index values for matrix of size 15 (Odu, 2019).

| Size (n) | 1    | 2    | 3    | 4    | 5    | 6    | 7    | 8    | 9    | 10    | 11    | 12    | 13    | 14    | 15    |
|----------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| R1       | 0.00 | 0.00 | 0.58 | 0.90 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 | 1.51 | 1.54 | 1.56 | 1.57 | 1.59 |

## Page 9

Fig. 5. Map showing the study area (Becker et al., 2014).

\[ W^* = [d^*(C_1), d^*(C_2), d^*(C_3), \ldots, d^*(C_n)]^T \] (18)

\[ W_j^* = [d(C_1), d(C_2), d(C_3), \ldots, d(C_n)]^T \] (19)

where \( d(C_i), l = 1, 2, \ldots, n \) are the normalized subjective criteria weights.

4.1.3. Fuzzy-Entropy

In many real life practical problems, performance characteristics of different alternatives are presented as interval value or fuzzy data (Lotfi and Fallahnejad, 2010). This form of data cannot be presented with exact numerical value; hence there is an element of uncertainty in the data. Shannon Entropy is a measure of the amount uncertainty contained in the raw data. The fuzzy Shannon Entropy method can be applied to determine the relative importance or weight of a criterion under uncertainty. The procedure for determining Fuzzy Shannon Entropy weights is described as follow (Sitorus and Brito-Parada, 2020; Wang et al., 2021).

Step 1 First, develop a fuzzy decision matrix which contains criteria \( C_j(\widetilde{C}_1, \widetilde{C}_2, \ldots, \widetilde{C}_n)j = 1, 2, \ldots, n \) and alternatives \( A_i(\widetilde{A}_1, \widetilde{A}_2, \ldots, \widetilde{A}_m)i = 1, 2, \ldots, m \) as depicted in Equation (20a). The elements of the fuzzy decision matrix are the scores or performances ratings of each of the alternatives with respect to the evaluation criteria

\[
\begin{align*}
C_1 & \quad C_2 \quad \ldots \quad C_n \\
\widetilde{X} = [\widetilde{x}_{ij}]_{n \times m} & = \begin{bmatrix}
A_1 & \widetilde{x}_{11} & \widetilde{x}_{12} & \cdots & \widetilde{x}_{1n} \\
A_2 & \widetilde{x}_{21} & \widetilde{x}_{22} & \cdots & \widetilde{x}_{2n} \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
A_m & \widetilde{x}_{m1} & \widetilde{x}_{m2} & \cdots & \widetilde{x}_{mn}
\end{bmatrix} \tag{20a}
\end{align*}
\]

where \( \widetilde{x}_{ij} \) is the fuzzy rating of the alternative i with respect to criterion j expressed in TFN. \( \widetilde{x}_{ij} = [x_{ij}^L, x_{ij}^M, x_{ij}^U] i = 1, 2, \ldots, m \) and \( j = 1, 2, \ldots, n \) with \( x_{ij}^L, x_{ij}^M, x_{ij}^U \) are the lowest, middle and highest values of the TFN. The rating of the alternatives could be qualitatively or quantitatively described. The qualitative elements of the decision matrix are expressed in linguistic terms such as low, medium, high, very high. The quantitative criteria values are often acquired by relevant statistical data or reports, and are presented as interval values. Mostly, linguistic terms are represented in TFNs. Therefore, both the linguistic variables and interval values are transformed to TFNs. The linguistic variables presented in Table 7 are adopted in this study. Meanwhile in order to extract the objectivity of the evaluation, the actual performance parameters of all the alternatives with respect to the quantitative criteria are evaluated by using numerical equations obtained from (Alao et al., 2021)

For converting a quantitative interval data \( d_{ij} = [d_{ij}^L, d_{ij}^U] \) into the TFN \( \widetilde{x}_{ij} = [x_{ij}^L, x_{ij}^M, x_{ij}^U] \), we have

\[
x_{ij}^L = d_{ij}^L, \quad x_{ij}^M = \frac{d_{ij}^L + d_{ij}^U}{2} \quad \text{and} \quad x_{ij}^U = d_{ij}^U \tag{20b}
\]

Where \( d_{ij}^L \) and \( d_{ij}^U \) are the lower and upper values of the interval number.

Step 2 Formulate a normalized fuzzy decision matrix using the linear-scale normalization method. Linear normalization is simple and does not need complicated calculations involved in vector normalization (Kaya and Kahraman, 2011). The essence of normalization is to transform all criteria into a commensurable form in order to avoid the effects of unit disparity that exists in the conflicting criteria. The normalized fuzzy decision matrix is defined as

\[
\widetilde{R} = [\widetilde{r}_{ij}]_{m \times n}, \quad i = 1, 2, 3, \ldots, m; \quad j = 1, 2, 3, \ldots, n \tag{21}
\]

where \( \widetilde{r}_{ij} \) are the elements of normalized fuzzy decision matrix whose values depend on the status of the criteria and are determined according to Equations (22) and (23)

\[
\widetilde{r}_{ij} = (r_{ij}^L, r_{ij}^M, r_{ij}^U) = \left( \frac{x_{ij}^L}{x_{ij}^L + x_{ij}^M}, \frac{x_{ij}^M}{x_{ij}^L + x_{ij}^M}, \frac{x_{ij}^U}{x_{ij}^L + x_{ij}^M} \right), \quad \text{for benefit – based criteria} \tag{22}
\]

Table 7
Triangular fuzzy evaluation scores for alternatives (Kutlu and Ekmekçioğlu 2012; Kaya and Kahraman, 2011).

| Linguistic Variables | Fuzzy scores |
|---------------------|-------------|
| Very Poor (VP)       | (0, 0, 1)    |
| Poor (P)             | (0, 1, 3)    |
| Medium Poor (MP)    | (1, 3, 5)    |
| Fair (F)             | (3, 5, 7)    |
| Medium Good (MG)    | (5, 7, 9)    |
| Good (G)             | (7, 9, 10)   |
| Very Good (VG)       | (9, 10, 10)  |

## Page 10

Step 3 Compute the proportion (contribution) of the ith alternative with respect to the jth criterion using the values of the normalized decision matrix as follows

\[
\tilde{p}_{ij} = \frac{r_{ij}}{\sum_{i=1}^{m} r_{ij}}, \quad (24)
\]

\[
\tilde{p}_{ij} \text{ is the fuzzy proportion of ith alternative with respect to the jth criteria}
\]

\[
p_{ij}^L = \frac{r_{ij}^L}{\sum_{i=1}^{m} r_{ij}^U}, \quad (25)
\]

\[
p_{ij}^M = \frac{r_{ij}^M}{\sum_{i=1}^{m} r_{ij}^M}, \quad (26)
\]

\[
p_{ij}^U = \frac{r_{ij}^U}{\sum_{i=1}^{m} r_{ij}^U} \quad (27)
\]

where, \( p_{ij}^L, p_{ij}^M \) and \( p_{ij}^U \) are lower, middle and upper values of the proportion for ith alternative with respect to the jth criteria.

Step 4 Obtain the degree of fuzzy Entropy \( \tilde{E}_j = (e_j^L, e_j^M, e_j^U) \) of each criterion

\[
e_j^L = \min \left[ -e_0 \sum_{i=1}^{m} p_{ij}^L \ln (p_{ij}^L), -e_0 \sum_{i=1}^{m} p_{ij}^U \ln (p_{ij}^U) \right] \quad (28)
\]

\[
e_j^M = \left[ -e_0 \sum_{i=1}^{m} p_{ij}^M \ln (p_{ij}^M) \right] \quad (29)
\]

\[
e_j^U = \max \left[ -e_0 \sum_{i=1}^{m} p_{ij}^L \ln (p_{ij}^L), -e_0 \sum_{i=1}^{m} p_{ij}^U \ln (p_{ij}^U) \right] \quad (30)
\]

\[
e_0 = \frac{1}{\ln m} \quad (31)
\]

It should be noted that if \( p_{ij} = 0, p_{ij}^M = 0 \) and \( p_{ij}^U = 0 \), then \( (p_{ij}^L \times \ln (p_{ij}^L)) = 0, (p_{ij}^M \times \ln (p_{ij}^M)) = 0 \) and \( (p_{ij}^U \times \ln (p_{ij}^U)) = 0 \)

Step 5 Determine the fuzzy degree of divergence \( \tilde{d}_j = (d_j^L, d_j^M, d_j^U) \) in each criterion as

\[
d_j^L = \min \left\{ (1 - e_j^L), (1 - e_j^U) \right\} \quad (32)
\]

\[
d_j^M = (1 - e_j^M) \quad (33)
\]

\[
d_j^U = \max \left\{ (1 - e_j^L), (1 - e_j^U) \right\} \quad (34)
\]

Step 6 Determine the fuzzy Entropy weight \( \tilde{W}_j^0 = (w_{j0}^L, w_{j0}^M, w_{j0}^U) \) by using these equations

\[
w_{j0}^L = \min \left( \frac{d_j^L}{\sum_{j=1}^{m} d_j^U}, \frac{d_j^U}{\sum_{j=1}^{m} d_j^L} \right) \quad (35)
\]

\[
w_{j0}^M = \frac{d_j^M}{\sum_{j=1}^{m} d_j^M} \quad (36)
\]

\[
w_{j0}^U = \max \left( \frac{d_j^L}{\sum_{j=1}^{m} d_j^L}, \frac{d_j^U}{\sum_{j=1}^{m} d_j^L} \right) \quad (37)
\]

Step 7 Normalize the Fuzzy Entropy weights \( \tilde{w}_{j0} = (\tilde{w}_{j0}^L, \tilde{w}_{j0}^M, \tilde{w}_{j0}^U) \) using the method presented in (Wang and S Elhag, 2006) such that

\[
\sum_{j=1}^{m} \tilde{w}_{j0}^L + \max \left( w_{j0}^U - w_{j0}^L \right) \leq 1, \quad (38)
\]

\[
\sum_{j=1}^{m} \tilde{w}_{j0}^M = 1, \quad (39)
\]

\[
\tilde{w}_{j0}^L = \frac{w_{j0}^L}{w_{j0}^L + \sum_{i \neq j} w_{i0}^U}, \quad j = 1, \ldots, m \quad (40)
\]

\[
\sum_{j=1}^{m} \tilde{w}_{j0}^U - \max \left( w_{j0}^U - w_{j0}^L \right) \geq 1 \quad (41)
\]

where,

\[
\tilde{w}_{j0}^M = \frac{w_{j0}^M}{\sum_{j=1}^{m} w_{j0}^M}, \quad j = 1, \ldots, m \quad (42)
\]

\[
\tilde{w}_{j0}^U = \frac{w_{j0}^U}{w_{j0}^U + \sum_{i \neq j} w_{i0}^L}, \quad j = 1, \ldots, m \quad (43)
\]

Step 8 Determine the real (crisp) numerical values of the Fuzzy Entropy weights \( (\tilde{W}_j^0) \). In order to convert a triangular fuzzy number to real (crisp) number, we apply a defuzzification method such as centre of area (COA), graded mean integration representation (GMIR) etc., In this work, we have applied COA (as shown Equation (44)) because of its simplicity and straightforwardness; and it is adjudged as the most practical and suitable to obtain the Best Non-fuzzy Performance (BNP) value of a TFN (Turskis et al., 2019). To obtain the non-fuzzy (real number) of the fuzzyEntropy weights we apply Equation 44

\[
A_{crisp} = \frac{(c - a) + (b - a)}{3} + a = \frac{(a + b + c)}{3} \quad (44)
\]

where 'a', 'b', and 'c' are the lower, middle and upper values of the TFN.

Step 9 Normalize crisp Entropy weights by using Equation (45)

\[
W_j^0 = \frac{R(\tilde{W}_j^0)}{\sum_{j=1}^{m} R(\tilde{W}_j^0)} \quad (45)
\]

## Page 11

where, \( R(\tilde{W}_j^0) \) is the defuzzified Entropy weight.

4.1.4. Comprehensive weights

In order to incorporate the influence of both objectivity of the information data and subjectivity of the decision makers' opinions, a comprehensive weight is required which includes a combination of the weights obtained by Fuzzy-Entropy and Fuzzy-AHP methods as presented in Equation (46).

\[ W_j^c = \alpha \times W_j^s + \beta \times W_j^o \alpha \in [0, 1] \]  

(46)

where \( W_j^s \) the subjective weight is determined by F-AHP, \( W_j^o \) is the objective weights determined by F-Entropy and \( W_j^c \) is the comprehensive weight. It should be noted that \( \alpha \) and \( \beta \) are the weightage of preference given to the subjective or objective weighting methods by the decision-maker. \( \alpha + \beta = 1 \). At this stage, the decision makers are assumed to accord equal priority to objective and subjective weights; and the values of \( \alpha \) and \( \beta \) are considered to be 0.5.

4.2. Fuzzy-MULTIMOORA (F-MULTIMOORA) method

The Multi-Objective Optimization on the basis of Ratio Analysis plus full multiplicative form (MULTIMOORA) model was put forward by (Brauers and Zavadskas, 2010) and later extended to fuzzy environment by Brauers et al. (Brauers, Baležentis, and Baležentis, 2011). Fuzzy-MULTIMOORA (F-MULTIMOORA) is a relatively new, versatile and powerful MCDM model that is composed of three integrated MCDM models such as weighted ratio system, the weighted reference method and the weighted full multiplicative approach. The effectiveness and efficacy of Fuzzy-MULTIMOORA have been tested in various practical applications such as renewable energy selection (Alkan and K Albayrak, 2020), battery supplier selection (Wang et al., 2021), technological forecasting method selection (Dahooie et al., 2019) and personnel selection (Baležentis, Baležentis, and Brauers, 2012). The following steps are followed for implementing F-MULTIMOORA (Wang et al., 2021).

Step 1 A group of experts \( K \) is formed to assess the alternatives based on the identified criteria using appropriate linguistic variables in Table 7.

Step 2 Determine the aggregated fuzzy rating of each alternative with respect to each criterion. The responses of the experts are aggregated using arithmetic mean (AM) method according to Equation (47) – (49). If the fuzzy ratings of the all experts \( \tilde{R}_k \) are described as TFNs such that \( \text{TR}_k = (a_k, b_k, c_k) \) \( k = 1, 2, 3, \ldots, K \), then the aggregated fuzzy rating of all the experts can be obtained as \( \tilde{R} = (a, b, c) \)

\[
a = \frac{1}{K} \left[ \sum_{k=1}^{K} a_k \right] \tag{47}
\]

\[
b = \frac{1}{K} \left[ \sum_{k=1}^{K} b_k \right] \tag{48}
\]

\[
c = \frac{1}{K} \left[ \sum_{k=1}^{K} c_k \right] \tag{49}
\]

Step 3 Form a fuzzy decision matrix from the aggregated fuzzy rating of the alternatives similar to Equation 20a

Step 4 Formulate a normalized fuzzy decision matrix using Equation (22) and Equation (23) depending on the nature of the criteria.

Step 5 Determine the following sub-ordinate functions:

A The weighted ratio system. This is implemented as follows:
(1) Determine performance score of each alternative as a weighed normalized matrix by taking into consideration the different nature of each criterion (i.e., benefit or cost based). Using the following formula,

\[
\tilde{U}_i^{r(+)} = \sum_{j=1}^{g} (\tilde{r}_{ij} \times W_j^c) \quad j \in j^b \tag{50}
\]

\[
\tilde{U}_i^{r(-)} = \sum_{j=1+g}^{n} (\tilde{r}_{ij} \times W_j^c) \quad j \in j^c \tag{51}
\]

\[
\tilde{U}_i^{rs} = \tilde{U}_i^{r(+)} - \tilde{U}_i^{r(-)} \tag{52}
\]

(2) The overall utility performance score is determined as

Since the results of \( \tilde{U}_i^{rs} \) is still a fuzzy number, they are converted to non-fuzzy (crisp) numbers using the COA method presented in Equation (44).

\[
\tilde{r}_{ref} = \begin{cases} 
\tilde{x}_i^+ = (\max r_{ij}, \max r_{ij}^m, \max r_{ij}^u) \quad j \leq g \\
\tilde{x}_i^- = (\min r_{ij}, \min r_{ij}^m, \min r_{ij}^u) \quad j > g 
\end{cases} \tag{53}
\]

where; \( g \) is the number of criteria to be maximized. In this paper, the highest values of \( \tilde{r}_{ij} \) under each criterion \( c_j \) in the matrix \( \tilde{R} = [\tilde{r}_{ij}]_{m \times n} \), are selected as the reference points.

\[
d_{ij} = \sqrt{\frac{1}{3} \left[ (r_{ref} - r_{ij})^2 + (r_{ref}^m - r_{ij}^m)^2 + (r_{ref}^u - r_{ij}^u)^2 \right]} \tag{54}
\]

(3) Rank the alternatives. The alternative with the highest non-fuzzy value is ranked best.

B The weighted reference point method is implemented as follows
(1) Determine the reference point \( \tilde{r}_{ref} \) of each criterion \( c_j \). The \( jth \) coordinate of the reference point takes the form of the fuzzy maximum or minimum of the \( jth \) criterion.
(2) Calculate the distance \( d_{ij} \) of the reference points \( \tilde{r}_{ref} \) to each element of the normalized matrix \( \tilde{r}_{ij} \) using Equation (54)

Then the utility score of each alternative is obtained as a weighted sum of the degree of deviation. The alternative with lowest value of \( U_i^p \) is ranked best. The value of \( U_i^p \) is calculated as

\[
U_i^p = \sum_{j=1}^{n} w_j d_{ij} \tag{55}
\]

C Determine the performance index for each alternative based on the weighted full multiplicative form. It is determined using the following formula.

\[
\tilde{U}_i^{(mf)} = \prod_{j=1}^{n} (\tilde{r}_{ij})^{w_j^c} \tag{56}
\]

The value of \( \tilde{U}_i^{(mf)} \) is calculated using Equations (3) and (7) in Table 3.

Since the results of \( \tilde{U}_i^{(mf)} \) is still a fuzzy number, they are converted to non-fuzzy (crisp) numbers using the COA in Equation (44). The larger the value of \( \tilde{U}_i^{(mf)} \) the better the corresponding alternative.

Step 6 Determine the final ranking of alternatives by integrating the calculation results in steps A, B and C based on dominance theory (Brauers and K Zavadskas, 2012; Wang et al., 2021).

5. Application of the proposed model for the case study

In order to test the applicability of the proposed model, the City of Cape Town (CCT), South Africa is selected. The CCT is the main

## Page 12

economic hub and the capital of the Western Cape Province. The City's landscape and other natural features make CCT a well-known destination for holidays. This is making CCT constantly witnessing influx of many people both foreigners and locals as tourists or in search of job opportunities. A 45.9% of population increase was witnessed in the CCT when population grew from about 2.6 million in 1996 to 3.7 million in 2011. Currently, the population stands at 4.6 million people at 2.07% growth rate (Macrotrends, 2021). Population and economic growth are the major indices for huge consumption of resources and are the impelling factors for increase in the rate of waste generation (Alao et al., 2020). More than 70% of the waste generated in the Western Cape Province comes from the CCT with an average per capita waste generation rate of about 0.415 tons per annum (GreenCape, 2019). The waste composition for the City of Cape Town is presented in Table 8.

The three public landfill sites in the CCT are nearing the end of their lifetime with less than 10 years airspace while the only privately operated landfill site has about seven years available (CCT, 2017). In order to reduce the amount of waste disposed of at various landfill sites, a number of waste minimization programs have been introduced and implemented across the City such as the 'Think-Twice' programs aimed at source separation of waste to enhance recycling activities and in the short/medium terms meet the national waste minimization target. However, the option of energy recovery after separation at source has not yet been implemented effectively. One of the fundamental pillars of the Integrated Development Plan (IDP) for the 2017/18-2021/2022 plans for the CCT is to make Cape Town more energy secure by encouraging distributed generations and working towards a more sustainable mix of energy sources with a greater emphasis on renewables (CCT, 2017). The extraction of energy from waste can make a meaningful contribution towards the achievement of a cleaner environment as well as green energy generation in the City of Cape Town.

With reference to Table 8, the composition of the waste revealed that both thermal and biological based WtE processes could be applied for electricity generation in the City of Cape Town. Hence, there is a need to select the most appropriate one among these technologies that is capable of satisfying the sustainability factors of economy, environment and society in concert. Anaerobic digestion (AD), incineration (INC), gasification (GAS) and pyrolysis (PYR) are alternative technologies considered. Despite that LFGR is already in operation in some locations in South Africa, it is not considered due to the current call for implementing strategies that limit or avoid discharge of fresh garbage to the landfill sites; and encouraging technologies that ensure waste reduction. Again, LFGR has been found to be least sustainable among other technologies (Fetanat et al., 2019, Khan and Z Kabir, 2020). AD is presented as alternative 1 (A1), INC as alternative 2 (A2), PYR as alternative 3 (A3) and GAS as alternative 4 (A4).

6. Results

This section presents the results of the proposed multi-criteria decision method.

6.1. Results from pairwise comparison and the actual performance data

The data collection for this work took place between May and October 2020. During this period, it was impossible to have interview because of the COVID-19 pandemic that was ravaging the world. Instead, survey questionnaire method was adopted. Five experts in the waste-to-energy industry and the academia were carefully selected and consulted by asking them to complete a survey questionnaire and make a pairwise comparison of the evaluation factors and sub-factors with respect to the goal and alternatives. Three academic experts with PhD qualifications and two industry-based experts with vast experience and background knowledge on WtE technologies for developing countries whose MSW composition and economy are similar to those of South Africa. One expert was carefully selected from University of Johannesburg (South Africa), one from Nanjing University of Information Science & Technology (China), and one from University of Ibadan, (Nigeria), with the remaining two from the Department of Environmental Affairs (South Africa). Responses made by each expert in linguistic terms are converted into fuzzy numbers using triangular fuzzy number (TFNs) conversion scale provided in Table 4. The responses of the experts are put together (aggregated) into a singular decision matrix for each evaluation factor. Additionally, the evaluation ratings of the alternatives by the five experts based on the linguistic terms in Table 7 are determined.

The qualitative components such as maturity, compatibility to local waste composition and social acceptability are obtained based on the linguistic rating by the experts. The aggregated ratings of the alternatives using Equation (47) – (49) and results of numerical calculations are determined.

The ratings of each competing alternative with respect to the evaluation criteria provided by the experts are presented in Table B1 in the appendix. The results for the actual performance evaluation of the alternatives obtained by numerical calculations are presented in Table 9. It should be noted that Table 9 is composed of qualitative and quantitative parameters; the qualitative components are the aggregated experts' judgments.

6.1.1. Results of pairwise comparisons

The results for the responses made by each expert in linguistic terms are presented in Tables A1-A5 in appendix A. All the experts' decisions are aggregated for each case of evaluation into a single decision matrix using Equation (4) – (6). The results of the aggregated comparison matrices for all the cases are shown in Tables A6 - A10 in the appendix.

6.2. Results of criteria weights

The results of the objective, subjective and combinative weights of criteria are presented in the following section.

6.2.1. Subjective weights calculation (Fuzzy-AHP)

Based on the aggregated decision matrices depicted in Tables A6 - A10, the subjective weights of main evaluation factors and sub-factors are determined using Equations (11)–(19) and the results are presented in Table 10.

The global (overall) weights of the evaluation sub-factors are determined by multiplying each main factor's weight and the local weight of the sub-factor in the respective main factor category. For instance, SF31 in the environmental category has the local weight of 0.722 and weight of the environmental factor is 0.254, the global weight of SF31 is \(0.722 \times 0.254 = 0.1834\). The global weights of other sub-factors are determined in a similar manner. From Table 9, it is clear that at local levels of criteria, the system efficiency (SF12) is the most important criterion at the technological level while electricity generation potential (SF11) is least. At the economic level, initial investment cost (SF21) is the most important criterion while operation and maintenance costs (SF22) are the least important. For the environmental and social categories, greenhouse gas emission reduction (SF31) and job creation (SF41) are most important criteria, respectively. At the global

## Page 13

Table 9  
Performance evaluation of the alternatives obtained by numerical calculations.

| Factor | Criteria | Alternative Technologies | INC (A2) | PYR (A3) | GAS (A4) |
|--------|----------|------------------------|---------|---------|---------|
|        |          | AD (A1)                |         |         |         |
| Technical (F1) | SF11 (GWh) | 366.54* | 1296.9 | 219.56 | 4174.2 |
|        | SF12** (%) | (10–20) | (18–20) | (18–30) | (18–30) |
|        | SF13 | (5.8,7.8,9.4) | (9,10,10) | (3.8,5.8,7.8) | (4.6,6.6,8.2) |
|        | SF14 | (6.8,8.8,6) | (8.2,9.4,9.8) | (2.6, 4.4, 6) | (2.0,3.8,5.6) |
| Economic (F2) | SF21 (x10^5) | 198.80 | 704.48 | 3.5563 | 2048 |
|        | SF22 (x10^5) | 9.5648 | 2.2896 | 9.2906 | 119.10 |
|        | SF23 (x10^5) | 136.25 | 370.12 | 105.81 | 627.79 |
|        | SF24 (Years) | 6.61 | 4.77 | 7.13 | 11.23 |
| Environmental (F3) | SF31 (ktonCO₂eq) | 5.6788 | 2376.8 | 198.06 | 3147.3 |
|        | SF32 (g) | 0.001871 | 352.2 | 8.1 | 0.042357 |
|        | SF33 | (5.4,7.0,8.20 | (6.2,9.6,10) | (5.4,7.4,8.8) | (5.4,7.4,8.8) |
| Social (F4) | SF41 | (8.6,9.8,10) | (7.2,9.6,10) | (6.8,8.0,8.6) | (6.8,8.0,8.6) |
|        | SF42 | (8.6,9.8,10) | (0.6,1.0,2.2) | (3.5,7) | (3.5,7) |
|        | SF43 | (8.6,9.8,10) | (1,3,5) | (6.6,8.6,9.8) | (8.6,9.8,10) |

It should be noted that Table 8 is composed of qualitative and quantitative parameters. Detail meaning of these parameters has been presented in section 2.2. For instance, SF13 is a qualitative criterion whose value is determined based on experts' opinions. SF11, SF21, SF22, SF23, SF24 mean electricity generation potential, plant investment cost, operation and maintenance cost, Net present value and simple payback period, respectively. These parameters are quantitative and their values are determined based on procedure and numerical formulae in (Alao et al., 2021). These parameters are calculated as single real number. This single value has to be fuzzified such that the single real number is transformed into TFN by taking the three components of the fuzzy number equal to the real number. For example, SF11 for AD = *366.54 (GWh) becomes (366.54, 366.54, 366.54). Other single real numbers are transformed into TFN in a similar manner. **The overall efficiency for AD in interval number (10–20) is converted to TFN (10, 15, 20) using Equation (20b). The achievable overall system efficiency based on data for developing countries (Yap and Nixon, 2015).

Table 10  
The Local and Global weights of the evaluation factors and sub-factors.

| Factor | Factor Weight | Sub-Factor | Local Weight | Local Rank | Global Weight | Global Rank |
|--------|---------------|------------|-------------|------------|--------------|------------|
| Technical | 0.248 | SF11 | 0.125 | 4 | 0.0310 | 13 |
|        | 0.248 | SF12 | 0.481 | 1 | 0.1193 | 3 |
|        |        | SF13 | 0.132 | 3 | 0.0327 | 12 |
|        |        | SF14 | 0.262 | 2 | 0.0650 | 6 |
| Economic | 0.192 | SF21 | 0.356 | 1 | 0.0684 | 5 |
|        |        | SF22 | 0.142 | 4 | 0.0273 | 14 |
|        |        | SF23 | 0.298 | 2 | 0.0572 | 7 |
|        |        | SF24 | 0.204 | 3 | 0.0391 | 8 |
| Environmental | 0.254 | SF31 | 0.722 | 1 | 0.1834 | 1 |
|        |        | SF32 | 0.147 | 2 | 0.0373 | 9 |
|        |        | SF33 | 0.131 | 3 | 0.0333 | 11 |
| Social | 0.306 | SF41 | 0.530 | 1 | 0.1622 | 2 |
|        |        | SF42 | 0.109 | 3 | 0.0334 | 10 |
|        |        | SF43 | 0.361 | 2 | 0.1104 | 4 |

level, SF31 (greenhouse gas emission reduction) and operation and maintenance costs respectively the optimal and least optimal criteria for consideration while selecting waste-to-energy technologies.

6.2.2. Objective weights calculation (Fuzzy-Entropy)  
Table 9 shows the actual performance data as well as the linguistic judgment of the experts for all the alternatives. Using Equations (22) and (23), the normalized fuzzy decision matrix is determined and results presented in Table 11. Using Equation (24)–(43), normalized triangular Fuzzy-Entropy weights are determined. The crisp (defuzzified) entropy weights are determined according to formula (44) and then normalized crisp weights are obtained using relation (45). The results of the crisp (non-Fuzzy-Entropy) weights are presented in Table 12.

From Table 12, it is shown that when considering the only objective method (Fuzzy-Entropy), the most important criterion is initial plant establishment cost (SF21). The greenhouse gas emission reduction and dioxin furan emission are selected as second and third criteria, respectively. Electricity generation potential (SF11) is returned fourth while the least important criterion is job creation (SF41).

6.2.3. Results of comprehensive weights calculation  
After obtaining the subjective and objective weights, the comprehensive weights are now derived based on the assumption that the decision maker is neutral in his preference for subjective and objective weighting methods. That is, equal priority is given to objective and subjective weights (i.e., the value of α is considered to be 0.5). The results of the comprehensive weights based on α = 0.5 are shown in Table 13.

It is revealed from Tables 10 and 12 that Fuzzy-AHP and Fuzzy-Entropy ranked the evaluation criteria differently. With the integration of the two methods a new set of criteria ranking is produced as shown in Table 13. From Table 13, the environmental-based criterion (greenhouse gas emission reduction GHG) emission is considered as the most important criterion. This is followed by economic-based (initial plant establishment cost) criterion while the least important criterion is technical-based (i.e., compatibility to local waste composition) (SF14).

6.3. Ranking of the alternatives by applying Fuzzy-MULTIMOORA  
Five experts evaluated the alternatives with respect to the identified sub-factors. While the experts evaluate the alternatives, they assume that all the factors (criteria) are beneficial in nature. For example, if a WtE technology option is evaluated as 'Very Poor' (VP) in terms of 'CO₂ emissions', this implies that CO₂ emission level of that WtE option is very high. On the other hand, if a WtE alternative is evaluated as 'Very Good' in terms of 'technology maturity' this means that such technology is very matured and the maturity rating is very high. The linguistic responses of the experts are shown in Table B2 in the appendix. The linguistic variables are converted into TFNs using the fuzzy conversion scale provided in Table 7. The aggregated performance evaluation of the alternative is obtained by using relation (47)–(49) and the results are presented in Table 14.

## Page 14

Table 11  
Fuzzy Normalized Decision matrix for Entropy approach.  

| Alternative | SF11 | SF12 | SF13 | SF14 | SF21 |
|-------------|------|------|------|------|------|
| A1          | (0.0878, 0.0878) | (0.3333, 0.5000, 0.5000, 0.5000) | (0.5800, 0.7800, 0.9400) | (0.6939, 0.8163, 0.8776) | (0.0179, 0.0179, 0.0179) |
| A2          | (0.3107, 0.3107, 0.3107) | (0.6000, 0.6333, 0.6667) | (0.9000, 1.0000, 1.0000) | (0.8367, 0.9592, 1.0000) | (0.0050, 0.0050, 0.0050) |
| A3          | (0.0526, 0.0526, 0.0526) | (0.6000, 0.8000, 1.0000) | (0.3800, 0.5800, 0.7800) | (0.2653, 0.4490, 0.6122) | (1.0000, 1.0000, 1.0000) |
| A4          | (1.0000, 1.0000, 1.0000) | (0.6000, 0.8000, 0.8600) | (0.4600, 0.6660, 0.8200) | (0.2041, 0.3878, 0.5714) | (0.0017, 0.0017, 0.0017) |
| Alternative | SF22 | SF23 | SF24 | SF31 | SF32 |
| A1          | (0.2394, 0.2394, 0.2394) | (0.2170, 0.2170, 0.2170) | (0.7216, 0.7216, 0.7216) | (1.0000, 1.0000, 1.0000) | (1.0000, 1.0000, 1.0000) |
| A2          | (1.0000, 1.0000, 1.0000) | (0.5896, 0.5896, 0.5896) | (1.0000, 1.0000, 1.0000) | (0.0024, 0.0024, 0.0024) | (0.0000, 0.0000, 0.0000) |
| A3          | (0.2464, 0.2464, 0.2464) | (0.1685, 0.1685, 0.1685) | (0.6690, 0.6690, 0.6690) | (0.0287, 0.0287, 0.0287) | (0.0002, 0.0002, 0.0002) |
| A4          | (0.0192, 0.0192, 0.0192) | (1.0000, 1.0000, 1.0000) | (0.4248, 0.4248, 0.4248) | (0.0018, 0.0018, 0.0018) | (0.0442, 0.0442, 0.0442) |
| Alternative | SF33 | SF41 | SF42 | SF43 |
| A1          | (0.5400, 0.7000, 0.8200) | (0.8600, 0.9800, 1.0000) | (0.8600, 0.9800, 1.0000) | (0.8600, 0.9800, 1.0000) | (0.8600, 0.9800, 1.0000) |
| A2          | (0.6200, 0.9600, 1.0000) | (0.7200, 0.9600, 1.0000) | (0.0600, 0.1000, 0.2000) | (0.1000, 0.3000, 0.5000) | (0.1000, 0.3000, 0.5000) |
| A3          | (0.5400, 0.7400, 0.8800) | (0.6800, 0.8000, 0.8600) | (0.3000, 0.5000, 0.7000) | (0.6600, 0.8600, 0.9800) | (0.6600, 0.8600, 0.9800) |
| A4          | (0.5400, 0.7400, 0.8800) | (0.6800, 0.8000, 0.8600) | (0.3000, 0.5000, 0.7000) | (0.6600, 0.8600, 0.9800) | (0.6600, 0.8600, 0.9800) |

Based on the assumption that all the criteria are benefit criteria, the aggregated evaluation matrix in Table 14 is normalized and the results are presented in Table 15.  

The weighted normalized evaluation matrix is constructed by multiplying the comprehensive weight of each criterion with the normalized evaluation score in Table 15. The weighted normalized decision matrix determined and results are shown in Table 16. Using Equation (50) – (52), the Fuzzy-weighted ratio approach is presented and the result is depicted in Table 17. The weighted reference point approach is executed by using Equation (53) – (55). From the normalized decision matrix presented in Table 15, the maximal criteria reference point \(\bar{r}_{ref}\) is defined according to Equation (53) and the results are presented in Table 15. Thereafter, the distance between the reference point and each element of the normalized evaluation matrix is determined using Equation (54). Equation (55) is applied to determine utility score of each alternative. The results are presented in Table 17. The utility scale of each alternative based on weighted full multiplicative approach is determined according to Equation (56) and the results are presented in Table 17.  

Table 17 shows that anaerobic digestion is ranked as the best sustainable waste-to-energy technology for distributed generation among the four alternatives. Gasification is ranked second best while incineration is selected as the least sustainable waste-to-energy technology for implementation for distributed energy generation in the City of Cape Town, South Africa.  

### 6.4. Validity check of the proposed method  

In order to test the robustness and effectiveness of the proposed method, three different approaches are considered. One, a comparative assessment with another recent work. Two, comparative analysis with extant robust methods is conducted. Two, a sensitivity analysis based on variation of the decision-maker's preference measure is carried out.  

#### 6.4.1. Comparison of the present study with another recent work  

In a similar study conducted by (Adenuga et al., 2020), AD was considered as the best technology for consideration in the Western cape municipality of South Africa which incorporates the City of Cape Town (the case study). However, the ranking order of other waste-to-energy technologies is different from this present study as shown in Table 18. The difference might be due to the fact that Fuzzy-AHP, Fuzzy-Entropy and Fuzzy-MULTIMOORA considered in the present study capture the vagueness and uncertainty in the opinions of the experts through the use of TFN unlike the crisp numbers considered in the traditional AHP adopted by (Adenuga et al., 2020) which lacks capability to express the opinion of the experts convincingly. Again only subjective perspectives were considered.  

#### 6.4.2. Comparative assessment with other existing models  

In order to verify the effectiveness, correctness and consistency level of the proposed model in this study, a comparative analysis is made with three other powerful fuzzy based MCDM models including Fuzzy Weighted Aggregated Sum-Product Assessment (F-WASPAS) (Turskis et al., 2019), Fuzzy Technique for Order Preference by Similarity to Ideal Solution (F-TOPSIS) (Afrane et al., 2021) and Fuzzy Combined Compromise solution (Fuzzy-CoCoSo) (Lahane and Kant, 2021) (see Fig. 5). The choice of these models dwells on their versatility, simplicity and efficiency. One fundamental distinguishing feature of different MCDM models is the criteria normalization methods. It has been argued that the way data are normalized in MCDM methods can significantly affect the ranking results of alternatives (Ecer and Pamucar, 2020). To ensure uniformity, the same linear-max normalization method applied for the proposed model is adopted

## Page 15

Table 14
Aggregated performance evaluation of alternatives.

| Alternative | Sub-factors | SF11 | SF12 | SF13 | SF14 | SF21 | SF22 | SF23 |
|-------------|-------------|------|------|------|------|------|------|------|
| A1          | (5.4, 7.4, 9.2) | (7.4, 8.8, 9.6) | (5.8, 7.8, 9.4) | (6.8, 8.8, 6) | (2.8, 4.2, 5.8) | (3, 5, 7) | (9, 10, 10) |
| A2          | (9, 10, 10) | (8.2, 9.6, 10) | (9, 10, 10) | (8.2, 9.4, 9.8) | (1.4, 2.6, 4.4) | (7, 8, 8, 9.8) | (3.4, 5.4, 7.2) |
| A3          | (5, 7, 9) | (5.8, 7.8, 9.4) | (3.8, 5.8, 7.8) | (2.6, 4.4, 6) | (1.8, 3.8, 5.8) | (3.4, 5.4, 7.4) | (1, 3, 5) |
| A4          | (5.8, 7.8, 9.4) | (5.8, 7.8, 9.4) | (4.6, 6.6, 8.2) | (2, 3.8, 5.6) | (3.2, 4.2, 6.2) | (4.2, 6.2, 8) | (4.4, 6.2, 7.6) |
| Alternative | Sub-factors | SF24 | SF31 | SF32 | SF33 | SF41 | SF42 | SF43 |
| A1          | (9, 10, 10) | (9, 10, 10) | (8.6, 9.8, 10) | (5.4, 7.0, 8.2) | (8.6, 9.8, 10) | (8.6, 9.8, 10) | (8.6, 9.8, 10) |
| A2          | (3, 5, 7) | (1.8, 3.0, 4.4) | (0.6, 1, 2.2) | (6.2, 9.6, 10) | (7.2, 9.6, 10) | (0.6, 1.0, 2.2) | (1, 3, 5) |
| A3          | (1.8, 3.8, 5.8) | (1.8, 3.8, 5.8) | (3, 5, 7) | (5.4, 7.4, 8.8) | (6.8, 8.0, 8.6) | (3, 5, 7) | (6.6, 8.6, 9.8) |
| A4          | (1.2, 2.6, 4.6) | (1.8, 3.8, 5.8) | (3, 5, 7) | (5.4, 7.4, 8.8) | (6.8, 8.0, 8.6) | (3, 5, 7) | (8.6, 9.8, 10) |

Table 15
Normalized fuzzy evaluation matrix and the maximal criteria reference point.

| Alternative | Sub-factors | SF11 | SF12 | SF13 | SF14 | SF21 | SF22 | SF23 |
|-------------|-------------|------|------|------|------|------|------|------|
| A1          | (0.54, 0.74, 0.92) | (0.74, 0.88, 0.96) | (0.58, 0.78, 0.94) | (0.68, 0.8, 0.86) | (0.28, 0.42, 0.58) | (3.0, 5.0, 7.0) | (0.9, 1.0, 1.0) |
| A2          | (0.9, 1.0, 1.0) | (0.82, 0.96, 1.0) | (0.9, 1.0, 1.0) | (0.82, 0.94, 0.98) | (0.14, 0.26, 0.44) | (0.7, 0.88, 0.98) | (0.34, 0.54, 0.72) |
| A3          | (0.5, 0.7, 0.9) | (0.58, 0.78, 0.94) | (0.38, 0.58, 0.78) | (0.26, 0.44, 0.6) | (0.18, 0.38, 0.58) | (0.34, 0.54, 0.74) | (0.1, 0.3, 0.5) |
| A4          | (0.58, 0.78, 0.94) | (0.58, 0.78, 0.94) | (0.46, 0.66, 0.82) | (0.2, 0.38, 0.56) | (0.32, 0.42, 0.62) | (0.42, 0.62, 0.8) | (0.44, 0.62, 0.76) |
| \(\bar{r}_{ref}\) | (0.9, 1.0, 1.0) | (0.82, 0.96, 1.0) | (0.9, 1.0, 1.0) | (0.82, 0.94, 0.98) | (0.32, 0.42, 0.62) | (0.7, 0.88, 0.98) | (0.9, 1.0, 1.0) |
| SF24        | SF31 | SF32 | SF33 | SF41 | SF42 | SF43 |
| A1          | (0.9, 1.0, 1.0) | (0.9, 1.0, 1.0) | (0.86, 0.98, 1.0) | (0.54, 0.70, 0.82) | (0.86, 0.98, 1.0) | (0.86, 0.98, 1.0) | (0.86, 0.98, 1.0) |
| A2          | (0.3, 0.5, 0.7) | (0.18, 0.30, 0.44) | (0.06, 0.10, 0.22) | (0.62, 0.96, 1.0) | (0.72, 0.96, 1.0) | (0.06, 0.10, 0.22) | (0.10, 0.30, 0.50) |
| A3          | (0.18, 0.38, 0.58) | (0.18, 0.38, 0.58) | (0.30, 0.50, 0.70) | (0.54, 0.74, 0.88) | (0.68, 0.80, 0.86) | (0.30, 0.50, 0.70) | (0.66, 0.86, 0.98) |
| A4          | (0.12, 0.26, 0.46) | (0.18, 0.38, 0.58) | (0.30, 0.50, 0.70) | (0.54, 0.74, 0.88) | (0.68, 0.80, 0.86) | (0.30, 0.50, 0.70) | (0.66, 0.86,

## Page 16

Table 16 Weighted Normalized Decision matrix.

| A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 | A21 | A22 | A23 | A24 | A25 | A26 | A27 | A28 | A29 | A30 | A31 | A32 | A33 | A34 | A35 | A36 | A37 | A38 | A39 | A40 | A41 | A42 | A43 | A44 | A45 | A46 | A47 | A48 | A49 | A50 | A51 | A52 | A53 | A54 | A55 | A56 | A57 | A58 | A59 | A60 | A61 | A62 | A63 | A64 | A65 | A66 | A67 | A68 | A69 | A70 | A71 | A72 | A73 | A74 | A75 | A76 | A77 | A78 | A79 | A80 | A81 | A82 | A83 | A84 | A85 | A86 | A87 | A88 | A89 | A90 | A91 | A92 | A93 | A94 | A95 | A96 | A97 | A98 | A99 | A100 | A101 | A102 | A103 | A104 | A105 | A106 | A107 | A108 | A109 | A110 | A111 | A112 | A113 | A114 | A115 | A116 | A117 | A118 | A119 | A120 | A121 | A122 | A123 | A124 | A125 | A126 | A127 | A128 | A129 | A130 | A131 | A132 | A133 | A134 | A135 | A136 | A137 | A138 | A139 | A140 | A141 | A142 | A143 | A144 | A145 | A146 | A147 | A148 | A149 | A150 | A151 | A152 | A153 | A154 | A155 | A156 | A157 | A158 | A159 | A160 | A161 | A162 | A163 | A164 | A165 | A166 | A167 | A168 | A169 | A170 | A171 | A172 | A173 | A174 | A175 | A176 | A177 | A178 | A179 | A180 | A181 | A182 | A183 | A184 | A185 | A186 | A187 | A188 | A189 | A190 | A191 | A192 | A193 | A194 | A195 | A196 | A197 | A198 | A199 | A200 | A201 | A202 | A203 | A204 | A205 | A206 | A207 | A208 | A209 | A210 | A211 | A212 | A213 | A214 | A215 | A216 | A217 | A218 | A219 | A220 | A221 | A222 | A223 | A224 | A225 | A226 | A227 | A228 | A229 | A230 | A231 | A232 | A233 | A234 | A235 | A236 | A237 | A238 | A239 | A240 | A241 | A242 | A243 | A244 | A245 | A246 | A247 | A248 | A249 | A250 | A251 | A252 | A253 | A254 | A255 | A256 | A257 | A258 | A259 | A260 | A261 | A262 | A263 | A264 | A265 | A266 | A267 | A268 | A269 | A270 | A271 | A272 | A273 | A274 | A275 | A276 | A277 | A278 | A279 | A280 | A281 | A282 | A283 | A284 | A285 | A286 | A287 | A288 | A289 | A290 | A291 | A292 | A293 | A294 | A295 | A296 | A297 | A298 | A299 | A300 | A301 | A302 | A303 | A304 | A305 | A306 | A307 | A308 | A309 | A310 | A311 | A312 | A313 | A314 | A315 | A316 | A317 | A318 | A319 | A320 | A321 | A322 | A323 | A324 | A325 | A326 | A327 | A328 | A329 | A330 | A331 | A332 | A333 | A334 | A335 | A336 | A337 | A338 | A339 | A340 | A341 | A342 | A343 | A344 | A345 | A346 | A347 | A348 | A349 | A350 | A351 | A352 | A353 | A354 | A355 | A356 | A357 | A358 | A359 | A360 | A361 | A362 | A363 | A364 | A365 | A366 | A367 | A368 | A369 | A370 | A371 | A372 | A373 | A374 | A375 | A376 | A377 | A378 | A379 | A380 | A381 | A382 | A383 | A384 | A385 | A386 | A387 | A388 | A389 | A390 | A391 | A392 | A393 | A394 | A395 | A396 | A397 | A398 | A399 | A400 | A401 | A402 | A403 | A404 | A405 | A406 | A407 | A408 | A409 | A410 | A411 | A412 | A413 | A414 | A415 | A416 | A417 | A418 | A419 | A420 | A421 | A422 | A423 | A424 | A425 | A426 | A427 | A428 | A429 | A430 | A431 | A432 | A433 | A434 | A435 | A436 | A437 | A438 | A439 | A440 | A441 | A442 | A443 | A444 | A445 | A446 | A447 | A448 | A449 | A450 | A451 | A452 | A453 | A454 | A455 | A456 | A457 | A458 | A459 | A460 | A461 | A462 | A463 | A464 | A465 | A466 | A467 | A468 | A469 | A470 | A471 | A472 | A473 | A474 | A475 | A476 | A477 | A478 | A479 | A480 | A481 | A482 | A483 | A484 | A485 | A486 | A487 | A488 | A489 | A490 | A491 | A492 | A493 | A494 | A495 | A496 | A497 | A498 | A499 | A500 | A501 | A502 | A503 | A504 | A505 | A506 | A507 | A508 | A509 | A510 | A511 | A512 | A513 | A514 | A515 | A516 | A517 | A518 | A519 | A520 | A521 | A522 | A523 | A524 | A525 | A526 | A527 | A528 | A529 | A530 | A531 | A532 | A533 | A534 | A535 | A536 | A537 | A538 | A539 | A540 | A541 | A542 | A543 | A544 | A545 | A546 | A547 | A548 | A549 | A550 | A551 | A552 | A553 | A554 | A555 | A556 | A557 | A558 | A559 | A560 | A561 | A562 | A563 | A564 | A565 | A566 | A567 | A568 | A569 | A570 | A571 | A572 | A573 | A574 | A575 | A576 | A577 | A578 | A579 | A580 | A581 | A582 | A583 | A584 | A585 | A586 | A587 | A588 | A589 | A590 | A591 | A592 | A593 | A594 | A595 | A596 | A597 | A598 | A599 | A600 | A601 | A602 | A603 | A604 | A605 | A606 | A607 | A608 | A609 | A610 | A611 | A612 | A613 | A614 | A615 | A616 | A617 | A618 | A619 | A620 | A621 | A622 | A623 | A624 | A625 | A626 | A627 | A628 | A629 | A630 | A631 | A632 | A633 | A634 | A635 | A636 | A637 | A638 | A639 | A640 | A641 | A642 | A643 | A644 | A645 | A646 | A647 | A648 | A649 | A650 | A651 | A652 | A653 | A654 | A655 | A656 | A657 | A658 | A659 | A660 | A661 | A662 | A663 | A664 | A665 | A666 | A667 | A668 | A669 | A670 | A671 | A672 | A673 | A674 | A675 | A676 | A677 | A678 | A679 |

## Page 17

Fig. 6. Comparison of the proposed method with some existing models.

Fig. 7. Results of sensitivity analysis based on different preference values (a).

digestion and gasification processes has not only been proved to extract maximum energy embedded in organic waste (Yao et al., 2017) but also economically viable (Mabalane et al., 2020). The biogas and syngas produced from anaerobic digestion and gasification, respectively can be utilized for power generation using the same type of prime mover such as gas engine or fuel cell. Also, after adequate treatment (cleaning), the biogas from anaerobic digestion facilities and syngas from gasification process can be used as vehicle fuels leading to a reduction of fossil fuel combustion in the transportation sector and facilitating the attainment of greener City of Cape Town. It is therefore recommended that the integration of anaerobic digestion and gasification should be promoted as it has the potential to offer a well-balanced WTE technology compared to the stand-alone systems for the City of Cape.

8. Managerial implication of this research

This research provides a theoretical and practical bases for the optimal selection of waste-to-energy technologies for implementation in the City of Cape Town, South Africa. Although, the case study is a city in South Africa, the methodology could be applied for selecting waste-to-energy technology in any developing countries' city with similar waste characteristic and economic nature like that of South Africa. The managerial implication of this study in terms of its relevance to practitioners and policy makers is discussed in the following sub-section:

8.1. Practical implication of the selected technologies

In order to ensure reliable and affordable power supply for the populace, municipalities in South Africa have been encouraged to set up independent power plants based on renewable energy sources (Davie, 2020). This singular action is in line with the Nationally Determined Contribution (NDC) of South Africa to the Paris Agreement (Reguly and Mccarthy, 2015) to reduce greenhouse emissions from continuous burning of coal for electricity production. In particular, the City of Cape Town has targeted major improvement to the exploitation of renewable energy resources for distributed generation (DG) and in transport sector where an ambitious target of 20% renewables of total energy use by 2020 was set by the City (IRENA, 2018). Since AD and gasification are renewable energy generation technologies, the implementation of a hybrid of these technologies can contribute to meeting this target. This is because the local waste composition is very compatible with these technologies i.e., food waste for AD, and plastic, paper and textile material are gasified. Additionally, the green mobility agenda of the city can be met due to the production high quality fuels needed for the metro buses through biogas upgrading to bio-methane and syngas reforming to hydrogen gas. Carbon dioxide, a by-product during biogas and syngas upgrading, can be stored as a liquid bio-carbon-dioxide for preservatives and other industrial use. It can also be used a feed for algae cultivation.

## Page 18

8.2. Policy implication of the study

For effective implementation of the selected waste-to-energy technologies, regulatory framework and policies should be initiated through legislative action that can stimulate public private partnership (PPP) in the waste-to-energy market. Also, financial incentives and subsidies should be introduced to encourage would-be investors in the waste-to-energy system. Feedstock availability is crucial for successful implementation of waste-to-energy system; therefore authorities at local and national levels should impose strict sanctions and penalties on waste landfilling through high tipping fees to maximize waste diversion from landfills and ensure availability of waste feedstock for waste-to-energy implementation. Waste separation improves calorific value and reduces operating costs compared to mixed waste type. This could be achieved by putting in place laws and regulations and ensure strict compliance through enforcement. During construction and while in operation, AD and gasification technologies can create direct, indirect, temporary and permanent jobs for the local communities. In the overall, the hybrid application of AD and gasification has the potential to earn carbon credits, create jobs and generate renewable electricity as well as revenue from the sale of by-products and achieve maximum waste diversion from landfills.

9. Conclusion, limitations and future outlook of the study

In this study, a hybrid MCDM model has been applied to prioritize the waste-to-energy technologies suitable for implementation for distributed energy generation in the City of Cape Town (CCT). Due to the criticality of criteria weights in the overall ranking of alternatives, a hybrid of two weighting methods which take into account the objectivity of criterion data and subjectivity in the decision-makers' opinions are applied. In the hybrid MCDM model, Fuzzy AHP (subjective) and Fuzzy Entropy (objective) methods are utilized to determine criterion weights and Fuzzy-MULTIMOORA model to rank alternatives. This model considers the expert knowledge and the actual performance metrics of the alternative, and enables decision makers to choose the most appropriate alternative under uncertainty and multiple conflicting criteria. The overall results is indicated in the order: anaerobic digestion > gasification > pyrolysis > incineration. That is anaerobic digestion and incineration technologies were the most and least sustainable technologies, respectively. In the analysis, gasification came second while pyrolysis was in the third position, respectively. To ascertain the effectiveness and robustness of the proposed hybrid system, a comparative and sensitivity analysis were undertaken to test the consistency level of the proposed method. The proposed method is compared with three powerful MCDM methods including F-WASPAS, F-TOPSIS and F-CoCoSo. The comparative study indicated that the proposed method is perfectly consistent with the comparing models such that all the methods returned anaerobic digestion as the best technology and incineration as the worst. The sensitivity analysis also showed that no matter how the parameter 'α' does vary, the optimal alternative (i.e., anaerobic digestion and worst alternative (i.e., incineration) are not influenced. The results of analysis also indicated that the proposed method makes the decision flexibly based on the preference of the decision-makers to the weighting methods.

Notwithstanding the better performance of the proposed method, there are some identified limitations in this study. Firstly, fourteen (14) evaluation criteria covering technical, economic, environmental and social are considered which could not be said to be exhaustive. With the increasing awareness of sustainability and circular economy in the waste management and green energy generation, more evaluation criteria are required that include the policy and political inclusiveness to ensure comprehensiveness in the evaluation process. Secondly, crisp values are used to express the decision-makers' preference of weighting methods. Since the weight preference degree is a measure of opinions or judgment of the decision maker, it should be expressed in fuzzy form. So, representing the weights preference in crisp value may lead to loss of information and sub-optimality in the final selection. Therefore, a further work is required to explore the impact of the fuzzification of the weights preference on the overall fluctuations in the ranking of waste-to-energy technology. Thirdly, the aggregation method for ranking alternatives in MULTIMOORA is based on dominance theory in which only the ranking orders of alternatives are considered but neglects the ranking values. Other aggregation methods such as Extended Borda Rule that can incorporate the ranking values and orders could be applied in the future work. Fourthly, although a blend of subjective (AHP) and objective (Entropy) weighting methods in fuzzy environment was used for the criteria weight determination, a hybrid of other subjective (such as Stepwise Weight Assessment Ratio Analysis (SWARA), Level Based Weight Assessment (LBWA) etc., and other objective methods such as (Importance through Inter-criteria Correlations (CRITIC) method, correlation coefficient and standard deviation (CCSD) method could be considered for future work. In the same vein, other types of MCDM models such as Double Normalization-Based Multiple Aggregation (DNMA), Multi-attribute border approximation area Comparison (MABAC), Measurement of alternatives and ranking according to Compromise Solution (MARCOS), MAIRCA, ELECTRE, PROMETHEE, VIKOR on different categories of fuzzy sets, namely Hesitant Fuzzy Sets (HFSs), Interval Type-2 Fuzzy Sets (IT2FSs), Intuitionistic Fuzzy sets (IFSs), neutrosophic number fuzzy sets etc., could also be applied and the results obtained therefrom be compared with this study.

**CRediT authorship contribution statement**

**Moshood Akanni Alao:** Conceptualization, Data curation, Investigation, Writing – original draft. **Olawale Mohammed Popoola:** Visualization, Supervision, Writing – review & editing. **Temitope Raphael Ayodele:** Visualization, Supervision, Writing – review & editing.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Appendix A

The responses of the experts with respect to the pairwise comparison of the evaluation criteria are depicted in Tables A1-A5.

**Table A1**

Pairwise comparison for relative importance of evaluation factors with respect to the goal

| Criteria | Technical (F1) | Economic (F2) | Environmental (F3) | Social (F4) |
|----------|----------------|--------------|-------------------|------------|
|          |                |              |                   | (continued on next page) |

## Page 19

Table A1 (continued)

| Criteria                  | Technical (F1) | Economic (F2) | Environmental (F3) | Social (F4) |
|---------------------------|----------------|--------------|-------------------|------------|
| Technical (F1)            | 1              | E1: VS       | E1: E             | E1: AS     |
|                           |                | E2: FS       | E2: VS            | E2: SS     |
|                           |                | E3: SS       | E3: VW            | E3: SW     |
|                           |                | E4: FS       | E4: FS            | E4: AS     |
|                           |                | E5: SS       | E5: AS            | E5: AS     |
| Economic (F2)            | E1: VW         | 1              | E1: AS            | E1: VS     |
|                           | E2: FW         |              | E2: SS            | E2: FW     |
|                           | E3: SW         |              | E3: SW            | E3: FW     |
|                           | E4: FW         |              | E4: AS            | E4: VW     |
|                           | E5: SW         |              | E5: SS            | E5: FW     |
| Environmental (F3)        | E1: E          | E1: AW       | 1                | E1: E      |
|                           | E2: VW         | E2: SW       |                   | E2: FW     |
|                           | E3: VW         | E3: SS       |                   | E3: E      |
|                           | E4: VW         | E4: AS       |                   | E4: E      |
|                           | E5: AW         | E5: SW       |                   | E5: FW     |
| Social (F4)               | E1: AW         | E1: VW       | E1: E             | 1          |
|                           | E2: SW         | E2: FS       | E2: FS            |            |
|                           | E3: SW         | E3: FS       | E3: E             |            |
|                           | E4: AW         | E4: VW       | E4: E             |            |
|                           | E5: AW         | E5: FS       | E5: FS            |            |

Table A2

Pairwise comparison relative importance evaluation of the technical sub-factors

| Criterion                  | SF11 | SF12 | SF13 | SF14 |
|------------------------------|------|------|------|------|
| SF11 (Electricity generation potential) | 1    | E1: VW | E1: SS | E1: FW |
|                              |      | E2: FW | E2: VS | E2: VW |
|                              |      | E3: VW | E3: SS | E3: AW |
|                              |      | E4: SW | E4: SS | E4: AW |
|                              |      | E5: SW | E5: VS | E5: VW |
| SF12 (Overall System Efficiency) | E1: VS | 1    | E1: E | E1: E |
|                              | E2: FS |      | E2: AS | E2: VS |
|                              | E3: VS |      | E3: E | E3: VS |
|                              | E4: SS |      | E4: SS | E4: VS |
|                              | E5: SS |      | E5: AS | E5: VS |
| SF13 (Technology Maturity)   | E1: SW | E1: E | 1    | E1: VS |
|                              | E2: VW |      | E2: AW | E2: VS |
|                              | E3: SW |      | E3: E | E3: SS |
|                              | E4: SW |      | E4: SW | E4: SS |
|                              | E5: VW |      | E5: AW | E5: SS |
| SF14 (Compatibility to local waste composition) | E1: FS | E1: E | E1: VW | 1    |
|                              | E2: VS |      | E2: VW |       |
|                              | E3: AS |      | E3: VW | E3: SW |
|                              | E4: AS |      | E4: VW | E4: SW |
|                              | E5: VS |      | E5: VW | E5: SW |

Table A3

Pairwise comparison relative importance evaluation of the economic sub-factors

| Criterion                  | SF21 | SF22 | SF23 | SF24 |
|------------------------------|------|------|------|------|
|                              |      |      |      |      |

(continued on next page)

## Page 20

Table A3 (continued)

| Criterion | SF21 | SF22 | SF23 | SF24 |
|----------|------|------|------|------|
| SF21 (Plant Establishment Cost) | 1 | E1: E E2: AS E3: E E4: AS E5: FS | E1: E E2: FS E3: AS E4: FS E5: FS | E1: E E2: SW E3: FS E4: SS E5: FW |
| SF22 (Operation and Maintenance Cost) | E1: E E2: AW E3: E E4: AW E5: FW | 1 | E1: AS E2: FW E3: SW E4: FW E5: FW | E1: VS E2: VW E3: SW E4: SW E5: AW |
| SF23 (Net Present Value) | E1: E E2: FW E3: AW E4: FW E5: FW | E1: AW E2: FS E3: SS E4: FS E5: FS | 1 | E1: E E2: VS E3: VS E4: AS E5: VS |
| SF24 (Simple Payback Period) | E1: E E2: SS E3: FW E4: SW E5: FS | E1: VW E2: VS E3: SS E4: SS E5: AS | E1: E E2: VW E3: VW E4: AW E5: VW | 1 |

Table A4

Pairwise comparison relative importance evaluation of the environmental sub-factors

| Criterion | SF31 | SF32 | SF33 |
|----------|------|------|------|
| SF31 (Greenhouse Gas Emission Potential) | 1 | E1: E E2: AS E3: E E4: E E5: SS | E1: AS E2: FS E3: AS E4: AS E5: FS |
| SF32 (Dioxin and Furan Emission Potential) | E1: E E2: AW E3: E E4: E E5: SW | 1 | E1: VS E2: SW E3: SW E4: FW E5: FW |
| SF33 (Land Area requirement) | E1: AW E2: FW E3: AW E4: AW E5: FW | E1: VW E2: SS E3: SS E4: FS E5: FS | 1 |

Table A5

Pairwise comparison relative importance evaluation of the social sub-factors

| Criterion | SF41 | SF42 | SF43 |
|----------|------|------|------|
| (continued on next page) |      |      |      |

## Page 21

Table A5 (continued)

| Criterion | SF41 | SF42 | SF43 |
|----------|------|------|------|
| Job Creation Potential (SF41) | 1 | E1: E | E1: VW |
|          |     | E2: AS | E2: SW |
|          |     | E3: VS | E3: SW |
|          |     | E4: AS | E4: FW |
|          |     | E5: SS | E5: VW |
| Social Acceptability (SF42) | E1: E | 1 | E1: E |
|          | E2: AW |     | E2: SS |
|          | E3: VW |     | E3: E |
|          | E4: AW |     | E4: SS |
|          | E5: SW |     | E5: E |
| Potential for people displacement (SF43) | E1: VS | E1: E | 1 |
|          | E2: SS |     | E2: SW |
|          | E3: SS |     | E3: E |
|          | E4: FS |     | E4: SW |
|          | E5: VS |     | E5: E |

Table A6

Aggregated comparison matrix for evaluation factors with respect to goal

| Criteria | Technical (F1) | Economic (F2) | Environmental (F3) | Social (F4) |
|----------|----------------|----------------|-------------------|-------------|
| Technical (F1) | (1, 1, 1) | (1.084, 1.351, 1.864) | (0.654, 0.803, 1.021) | (0.683, 0.833, 1.024) |
| Economic (F2) | (0.536, 0.740, 0.922) | (1, 1, 1) | (0.784, 1, 1.176) | (0.684, 0.850, 1.108) |
| Environmental (F3) | (0.979, 1.246, 1.528) | (0.850, 1, 1.275) | (1, 1, 1) | (0.758, 0.850, 1) |
| Social (F4) | (0.977, 1.201, 1.465) | 0.903, 1.176, 1.461 | (1, 1.176, 1.320) | (1, 1, 1) |

$\lambda_{\text{max}} = 4.051374, \text{ CI} = 0.01712, \text{ CR} = 0.019$

Table A7

Aggregated pairwise comparison matrix for technical sub-factor

| Criteria | SF11 | SF12 | SF13 | SF14 |
|----------|------|------|------|------|
| Electricity Generation (SF11) | (1, 1, 1) | (1.320, 1.565, 1.783) | (1.149, 1.532, 1.888) | (0.803, 1, 1.246) |
| Overall System Efficiency (SF12) | (0.561, 0.639, 0.758) | (1, 1, 1) | (0.699, 0.942, 1.246) | (0.495, 0.833, 0.964) |
| Technology Maturity SF13 | (0.530, 0.653, 0.871) | (0.803, 1.062, 1.431) | (1, 1, 1) | (1.465, 1.821, 2.159) |
| Local waste composition (SF14) | (0.803, 1, 1.246) | (1.037, 1.201, 1.623) | (0.463, 0.549, 0.683) | (1, 1, 1) |

$\lambda_{\text{max}} = 4.203, \text{ CI} = 0.068, \text{ CR} = 0.076$

Table A8

Aggregated pairwise comparison matrix for economic sub-factor

| Criteria | SF21 | SF22 | SF23 | SF24 |
|----------|------|------|------|------|
| SF21 | (1, 1, 1) | (0.513, 0.699, 0.850) | (1.176, 1.320, 1.840) | (0.389, 0.484, 0.644) |
| SF22 | (1.176, 1.431, 1.949) | (1, 1, 1) | (1.516, 1.733, 2.096) | (1.383, 1.741, 2.081) |
| SF23 | (0.543, 0.758, 0.850) | (0.477, 0.577, 0.660) | (1, 1, 1) | (1.176, 1.320, 1.840) |
| SF24 | (1.552, 2.064, 2.572) | (0.480, 0.577, 0.723) | (0.543, 0.758, 0.850) | (1, 1, 1) |

$\lambda_{\text{max}} = 4.125, \text{ CI} = 0.042, \text{ CR} = 0.046$

Table A9

Aggregated pairwise comparison matrix for environmental sub-factor

| Criteria | SF31 | SF32 | SF33 |
|----------|------|------|------|
| SF31 | (1, 1, 1) | (1.149, 1.201, 1.351) | (1.516, 2.038, 2.551) |
| SF32 | (0.740, 0.833, 0.871) | (1, 1, 1) | (0.699, 0.977, 1.201) |
| SF33 | (0.392, 0.491, 0.660) | (0.833, 1.024, 1.431) | (1, 1, 1) |

$\lambda_{\text{max}} = 3.053, \text{ CI} = 0.027, \text{ CR} = 0.047$

## Page 22

Table A10
Aggregated pairwise comparison matrix for social sub-factor

| Criteria | SF41 | SF42 | SF43 |
|----------|------|------|------|
| SF41     | (1, 1, 1) | (1.431, 1.657, 2.021) | (0.708, 0.871, 0.922) |
| SF42     | (0.495, 0.603, 0.699) | (1, 1, 1) | (1, 1, 1.176) |
| SF43     | (1.084, 1.149, 1.413) | (0.922, 1, 1) | (1, 1, 1) |

$\lambda_{\text{max}} = 3.060$, CI = 0.030, CR = 0.052

Appendix B

The results of performance evaluation of the alternatives are shown in Table B1.

Table B1
Results of evaluation scores of the alternatives for Entropy weights determination

| Main Factor | Sub-Factor | Alternative | INC (A3) | PYR (A3) | GAS (A4) |
|-------------|------------|------------|---------|---------|---------|
|             |            | AD (A1)    |         |         |         |
| Technical   | SF11 (GWh) | 366.54     | 1296.9  | 219.56  | 4174.2  |
| F1          | SF12 (%)   | 20.00      | 26.00   | 15.00   | 30.00   |
|             | SF12      | G         | VG      | F       | F       |
|             | MG        | VG        | VG      | MG      | G       |
|             | MG        | VG        | VG      | F       | F       |
|             | MG        | VG        | VG      | F       | F       |
|             | G         | VG        | VG      | MG      | G       |
|             | SF14      | VG        | VG      | MP      | MP      |
|             |             | P         | VG      | VG      | G       |
|             |             | VG        | VG      | MP      | MP      |
|             |             | VG        | VG      | MP      | P       |
|             |             | VG        | VG      | MP      | MP      |
| Economic   | SF21 (x10^5) | 198.80     | 704.48  | 3.5563  | 2048    |
| F2          | SF22 (x10^5) | 9.5648     | 2.2896  | 9.2906  | 119.10  |
|             | SF23 (x10^5) | 136.25     | 370.12  | 105.81  | 627.79  |
|             | SF24 (Years) | 6.61       | 4.77    | 7.13    | 11.23   |
| Environmental F3 | SF31 (ktonCO₂) | 5.6788 | 2376.8 | 198.06 | 3147.3 |
|             | SF32 (g) | 0.001871 | 352.2  | 8.1     | 0.042357 |
|             | SF33      | VG        | G       | F       | F       |
|             |             | F        | VG      | G       | G       |
|             |             | VG        | VG      | G       | F       |
|             |             | F        | VG      | G       | G       |
|             |             | F        | G       | F       | G       |
| Social      | SF41      | VG        | VG      | VG      | VG      |
| F4          |             | G        | P       | P       | P       |
|             |             | VG        | VG      | VG      | VG      |
|             |             | VG        | VG      | VG      | VG      |
|             |             | VG        | VG      | G       | G       |
|             | SF42      | VG        | VP      | F       | F       |
|             |             | G        | P       | F       | F       |
|             |             | VG        | VP      | F       | F       |
|             |             | VG        | VP      | F       | F       |
|             | SF43      | VG        | MP      | G       | G       |
|             |             | VG        | MP      | G       | G       |
|             |             | G        | MP      | G       | G       |
|             |             | VG        | MP      | MG      | G       |
|             |             | VG        | MP      | G       | G       |

## Page 23

Table B2Results of evaluation scores of the alternatives

| Alternative | Expert | Sub-Factor | SF11 | SF12 | SF13 | SF14 | SF21 | SF22 | SF23 | SF24 | SF31 | SF32 | SF33 | SF41 | SF42 | SF43 |
|-------------|--------|------------|------|------|------|------|------|------|------|------|------|------|------|------|------|
| AD (A1)     | E1     | G          | VG   | G    | VG   | PG   | F    | VG   | VG   | VG   | G     | VG   | VG   | VG   | VG   | VG   |
|             | E2     | MG        | MG   | MG   | PG   | F    | F    | VG   | VG   | VG   | VG   | F     | F    | G     | G     | VG   |
|             | E3     | MG        | VG   | MG   | VG   | PG   | F    | VG   | VG   | VG   | VG   | VG   | VG   | VG   | VG   | G     |
|             | E4     | MG        | MG   | MG   | G    | PG   | F    | VG   | VG   | VG   | VG   | F     | VG   | VG   | VG   | VG   |
|             | E5     | MG        | VG   | G    | VG   | G    | F    | VG   | VG   | VG   | VG   | F     | VG   | VG   | VG   | VG   |
| INC (A2)    | E1     | VG        | G    | VG   | VG   | G    | G    | F    | F    | G     | F     | VG   | VG   | VG   | VG   | MP   |
|             | E2     | VG        | VG   | VG   | VG   | PG   | F    | F    | MP   | F     | VG   | VG   | PG   | P     | MP   | MP   |
|             | E3     | VG        | VG   | VG   | VG   | PG   | F    | MP   | F    | VP   | VG   | VG   | VG   | VG   | VP   | MP   |
|             | E4     | VG        | G    | VG   | MG   | PG   | G    | F    | F    | MP   | VG   | VG   | VG   | VG   | VG   | MP   |
|             | E5     | VG        | VG   | VG   | VG   | PG   | M    | MG   | F    | F     | VP   | VG   | VG   | VG   | VG   | MP   |
| PYR (A3)    | E1     | MG        | MG   | F    | MP   | MP   | MP   | MP   | F    | MP   | F     | F     | F     | F     | F     | G     |
|             | E2     | MG        | G    | MG   | VG   | MP   | MG   | MP   | MP   | F     | F     | G     | PG   | F     | F     | G     |
|             | E3     | MG        | G    | F    | MP   | MP   | MP   | MP   | MP   | F     | MP   | F     | G     | VG   | F     | G     |
|             | E4     | MG        | MG   | F    | MP   | MP   | F    | MP   | MP   | MP   | F     | F     | G     | VG   | F     | G     |
|             | E5     | MG        | MG   | MG   | MP   | F    | MP   | MP   | MP   | F     | MP   | F     | F     | G     | VG   | F     | MG   |
| GAS (A4)    | E1     | MG        | MG   | F    | MP   | MP   | MP   | MP   | F    | MP   | F     | F     | F     | VG   | F     | G     |
|             | E2     | G        | G    | G    | MP   | MP   | MP   | G    | F    | F     | F     | F     | F     | PG   | F     | G     |
|             | E3     | MG        | G    | F    | MP   | MP   | F    | F    | G    | F     | F     | F     | VG   | F     | F     | G     |
|             | E4     | G        | MG   | F    | PG   | F    | F    | G    | PG   | MP   | F     | PG   | VG   | F     | G     | G     |
|             | E5     | MG        | MG   | G    | MP   | F    | G    | PG   | MP   | F     | PG   | F     | G     | VG   | F     | MG   |

References

Adenuga, O.T., Mpofu, K., Modise, K.R., 2020. An approach for enhancing optimal resource recovery from different classes of waste in South Africa: selection of appropriate waste to energy technology. Sustainable Futures 2.

Afrane, S., Ampah, J.D., Jin, C., Liu, H., Aboagye, E.M., 2021. Techno-economic feasibility of waste-to-energy technologies for investment in Ghana: a multicriteria assessment based on fuzzy TOPSIS approach. J. Clean. Prod. 318, 128515.

Agaton, C.B., Guno, C.S., Villanueva, R.O., Villanueva, R.O., 2020. Economic Analysis of Waste-To-Energy Investment in the Philippines: A Real Options Approach. Applied Energy, p. 275.

Alao, M.A., Ayodele, T.R., Ogunjuyigbe, A.S.O., Popoola, O.M., 2020. Multi-criteria decision based waste to energy technology selection using entropy-weighted TOPSIS technique: the case study of Lagos, Nigeria. Energy 201.

Alao, M.A., Popoola, O.M., Ayodele, T.R., 2021. Selection of waste-to-energy technology for distributed generation using IDOCRIW-Weighted TOPSIS method: a case study of the City of Johannesburg, South Africa. Renew. Energy 178, 162–183.

Alemi-Ardakani, M., Milani, A.S., Yannacopoulos, Shokouhi, G., 2016. On the effect of subjective, objective and combinative weighting in multiple criteria decision making: A case study on impact optimization of composites. Expert Syst. Appl. 46, 426–438.

Ali, Y., Z, Aslam, H.S., Dar, Mumtaz, U.U., 2018. A multi-criteria decision analysis of solid waste treatment options in Pakistan: A large City: a case in point. Environment Systems and Decisions 38, 528–543.

Alkan, O., Albayrak, O.K., 2020. Ranking of Renewable Energy Sources for Regions in Turkey by Fuzzy Entropy Based Fuzzy COPRAS and Fuzzy MULTIMOORA, vol. 62. Renewable Energy, pp. 712–726.

Arena, U., 2012. Process and technological aspects of municipal solid waste gasification. A review. Waste Manag. 32, 625–639.

Arikan, E., Şimşit, Z.T., Vayvay, Ö., 2017. Solid waste disposal methodology selection using multi-criteria decision making methods and an application in Turkey. J. Clean. Prod. 142, 403–412. https://doi.org/10.1016/j.jclepro.2015.10.054.

Ayodele, T.R., O, A.S., Ogunjuyigbe, Alao, M.A., 2017. Life cycle assessment of waste-to-energy (WTE) technologies for electricity generation using municipal solid waste in Nigeria. Appl. Energy 201, 200–218.

Ayodele, T.R., Ogunjuyigbe, A.S.O., Alao, M.A., 2018. Economic and environmental assessment of electricity generation using biogas from organic fraction of municipal solid waste for the city of Ibadan, Nigeria. J. Clean. Prod. 203, 718–735.

Baleziéntis, A., Baleziéntis, T., Brauers, W.K.M., 2012. Personnel selection based on computing with words and fuzzy MULTIMOORA. Expert Syst. Appl. 39, 7961–7967.

Becker, J.,

## Page 24

Table 1: Summary of the study's findings on the impact of different interventions on the incidence of COVID-19 in the United States.

