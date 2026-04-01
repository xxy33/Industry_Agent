## Page 1

Review

A Review of Model Predictive Control for the Municipal Solid Waste Incineration Process

Jian Tang 1,2,*, Hao Tian 1,2 and Tianzheng Wang 1,2

1 School of Information Science and Technology, Beijing University of Technology, Beijing 100124, China; tianh@emails.bjut.edu.cn (H.T.); wangtz@emails.bjut.edu.cn (T.W.)
2 Beijing Laboratory of Smart Environmental Protection, Beijing 100124, China
* Correspondence: freeflytang@bjut.edu.cn or freeflytang@126.com

Abstract: Municipal solid waste incineration (MSWI) is essential for tackling urban environmental challenges and facilitating renewable energy recycling. The MSWI process has characteristics of multiple variables, strong coupling, and complex nonlinearity, requiring advanced process control (APC) technology. Although there have been several reviews on the modeling and control of the MSWI process, there is a lack of focus on model predictive control (MPC), a widely used APC technology. This article aims to comprehensively review MPC strategies in the MSWI process. First, it describes MSWI process technology in detail, examining control issues and objectives to highlight the complexity and challenges in controller design while providing an overview of MPC methods and their benefits. Second, it reviews incinerator modeling for control, including traditional modeling techniques and machine learning technologies such as fuzzy neural networks. Third, it reviews the controllers used for MSWI process, emphasizing the advantages of MPC over existing control methods. Fourth, it discusses the current status of MPC design and online updates, covering the need for an accurate dynamic predictive model and objective function and the online updates components such as predictive modeling, rolling optimization, and feedback correction. Finally, the study concludes with a summary of the findings.

Keywords: municipal solid waste incineration; model predictive control; machine learning; intelligent optimization algorithms; advanced process control

Citation: Tang, J.; Tian, H.; Wang, T. A Review of Model Predictive Control for the Municipal Solid Waste Incineration Process. Sustainability 2024, 16, 7650. https://doi.org/10.3390/su16177650

Academic Editor: Germán Mazza

Received: 6 August 2024
Revised: 24 August 2024
Accepted: 28 August 2024
Published: 3 September 2024

1. Introduction

Pollution control and prevention is crucial for the sustainable development of the global economy and environment and for protecting public health, making it a global priority [1–4]. Municipal solid waste (MSW) is growing annually from 8% to 10% worldwide [5,6]. In developing countries like China, more cities are at risk of being overwhelmed by MSW, causing significant environmental issues [7,8]. As part of its national strategy, the developing country of China has prioritized “pollution prevention and control” [9] and aims to protect “blue skies, clear waters, and clean land” by 2035, emphasizing the need for continued efforts [5].

Municipal solid waste incineration (MSWI) is a complex system that converts waste into energy (WTE) [10–13]. It plays a key role in addressing urban environmental challenges and supporting renewable energy recycling [14,15]. With the push for “net-zero” goals [16], developing countries like China have promoted MSWI for over 30 years. By January 2024, there were 948 operational MSWI plants, with 137 new plants in 2023. Although MSWI is a scientifically validated waste treatment method, emissions from these plants have made them significant pollution sources [17–19], often facing opposition due to the “not in my backyard” (NIMBY) effect [20,21].

The combustion stage in the MSWI process is the main source of environmental indicators (EIs) like NOx, CO, HCl, and SO2. It also generates trace dioxins, which are difficult

## Page 2

to measure [5,22,23]. The flue gas cleaning stage then reduces these pollution emissions by transferring them to fly ash through adsorption and catalysis. Thus, controlling the combustion stage is a key research focus of MSWI process [5]. The “3T + E” principle, which stands for temperature, time, turbulence, and excess air, is critical for effective combustion in MSWI processes. Experience from grate-type MSWI plants in developed countries shows that following the “3T + E” principle—maintaining furnace temperatures above 850 °C [24,25], ensuring flue gas residence time over 2 s, promoting sufficient turbulence, and using an appropriate excess air coefficient—can effectively decompose and combust harmful substances [26,27].

Researchers have identified the main manipulated variables (MVs) in this stage as feed rate, grate speed, and primary/secondary air flow, with key-controlled variables (CVs) including combustion line length, furnace temperature, flue gas oxygen content, and steam flow. Variables like flue gas residence time, turbulence intensity, excess air coefficient, and MSW layer thickness are auxiliary variables (AVs). These insights led to the development of the automatic combustion control (ACC) system [28,29], incorporating advanced proportional-integral-derivative (PID) controllers [30], combustion characteristic curves [31], and expert rule bases [5,32]. This system ensures the stable, long-term operation of MSWI processes, provided that MSW composition and calorific value remain consistent. According to World Bank statistics and data from Gu and Yamada et al. [33], MSW in developed countries is sorted for a long time, resulting in stable calorific value fluctuations. In contrast, developing countries like China are still improving MSW classification policies and management systems step by step. Consequently, collected MSW in these regions is often unpredictable in composition, with low and fluctuating calorific values [5]. Additionally, high-precision instruments needed for detecting key controlled variables like combustion line length and material layer thickness are prone to damage and are costly. This makes it challenging to directly apply ACC systems from developed countries to MSWI operations in developing countries like China [34]. Currently, MSWI plants primarily rely on manual control, often requiring interventions from domain experts [35]. This control model operates as a “perception–prediction–cognition–execution” system, driven by the experts’ accumulated experience. However, this dependence on domain engineers is increasingly inadequate for the advanced demands of intelligent incineration in modern MSWI plants [36]. Consequently, many plants struggle to meet national regulatory standards for pollution emissions. As artificial intelligence (AI) technology becomes essential for optimizing complex industrial processes [37], developing advanced intelligent control systems for MSWI that can match or surpass expert engineers’ capabilities is crucial for the industry’s sustainable development [38].

Model predictive control (MPC), a key advanced process control (APC) technology [39,40], has garnered significant academic attention for its predictability and robustness [41]. It is widely applied in industrial processes [42,43]. MPC works by predicting future dynamic changes in complex processes, constructing an approximate model, and solving optimization problems to determine optimal control actions within a set time frame. Recently, MPC has been increasingly used in the MSWI process.

Several review articles have been published on related topics. Ding et al. [44] describes the typical MSWI process and its control requirements, classifying and summarizing existing methods like PID, fuzzy, neural network, and hybrid controls while highlighting the complex nature of MSWI control. However, it does not address MPC in depth. Tang et al. [5] discusses intelligent optimization control technology for MSWI, analyzing process flow and control characteristics, emphasizing its environmental importance, and reviewing intelligent control aspects like modeling and control strategies. It offers a multidimensional outlook on future research but does not detail existing MPC methods or algorithms. Wang et al. [45] examines AI technology’s role in optimizing MSWI control and categorizing AI applications in model building, control, optimization, and maintenance. However, it also lacks an in-depth exploration of MPC algorithms.

## Page 3

Existing reviews on intelligent control for the MSWI process have not thoroughly addressed MPC. This article seeks to fill this gap by systematically reviewing MPC research for MSWI, examining aspects like process complexities, MPC advantages, incinerator modeling, controller design, and online updates. The databases reviewed include Web of Science (WoS), IEEE Xplore, ScienceDirect, SpringerLink, and CNKI, using keywords such as ("Waste-to-energy" OR "WTE" OR "MSWI" OR "municipal solid waste incineration" OR "MSWC" OR "municipal solid waste combustion") AND ("Model Predictive Control" OR "Predictive Control" OR "MPC").

The remainder of this article is organized as follows. Section 2 introduces the MSWI process and control complexities as well as MPC methods and advantages. Section 3 analyzes the current status of incinerator modeling for control. Section 4 reviews the references on controllers used in MSWI. Section 5 discusses the current status of MPC design and online updates in detail. Finally, Section 6 concludes this article.

2. Description of Municipal Solid Waste Incineration (MSWI) Process and the Model Predictive Control (MPC) Method

2.1. Typical Process Flow Description

In the MSWI process using a grate furnace, MSW is fed into the incinerator by a grab and sequentially undergoes drying [46], combustion, and burnout stages. This occurs with the help of combustion-supporting air, high-temperature radiation, and heating [47]. The organic matter in the MSW is gasified and pyrolyzed at high temperatures, releasing heat and destroying pathogenic organisms like viruses and bacteria through high-temperature incineration [48]. The entire process involves six subsystems [49]: solid waste fermentation, solid waste combustion, waste heat exchange, steam power generation, flue gas cleaning, and flue gas emission, as illustrated in Figure 1.

![Figure 1. MSWI process flow diagram.](image)

The MSWI process flow is as follows [5,45]:

MSW is transported to the plant by dedicated compactor collection vehicles, weighed at a weighbridge, and then dumped into the MSW deposit pool from the unloading platform. In the pool, the MSW is thoroughly crushed, mixed, and stacked using a crane grab, facilitating natural fermentation and dehydration by microorganisms [50]. This fermentation process, which typically takes 5–7 days, increases the calorific value of the solid

## Page 4

portion by about 30%, thereby enhancing its efficiency and stability during combustion. The grab lifts the fermented MSW and sends it to the hopper, where it slides into the chute and is pushed into the incinerator by the feeder. The MSW is dried under the heat radiation of the furnace wall and the blowing and baking of preheated primary air before entering the combustion stage. During combustion, air is added to provide the necessary oxygen (and, in some cases, other media may assist combustion). After several hours of high-temperature combustion, the combustible components are fully burned, generating heat, and the non-combustible ash is pushed out of the furnace by the burnout grate. As the high-temperature flue gas from MSW combustion passes through various boiler heating surfaces, it undergoes absorption and cooling. Toxic substances and heavy metals are meticulously treated through processes like denitrification, desulfurization, dust removal, and ash collection. These processes transform harmful emissions into non-toxic gases that meet stringent environmental standards, which are then safely discharged into the atmosphere through a chimney with the help of an induced draft fan [51]. Meanwhile, deionized water in the waste heat boiler absorbs the heat generated by incineration, converting it into high-temperature steam. This steam expands to generate power, driving the turbine and the generator to produce electricity [52].

The primary goal of the MSWI process is the harmless treatment of MSW, with power generation or heat production as secondary objectives. Typically, the power output of the steam turbine generator in an MSWI plant aligns with the state of the incinerator, and the external power grid does not limit generator power dispatching [53]. Therefore, the primary goal of the MSWI process’s automatic control system is to achieve stable combustion of MSW, stabilize boiler steam production, minimize the slag’s loss on ignition rate, and reduce pollutant emissions as much as possible.

The detailed descriptions of each subsystem are as follows.

2.1.1. Solid Waste Fermentation Subsystem

The solid waste fermentation subsystem in an MSWI plant is responsible for receiving and storing MSW. Typically, MSW is transported by vehicles, weighed, recorded by a weighing system, and then dumped into the deposit pool through the unloading platform and port [50]. Large MSW requires coarse crushing before entering the pool. The purpose of storing MSW in the deposit pool is for dewatering and fermentation. The grab stirs the MSW to evenly distribute its components and remove some mud and sand. The MSW deposit pool is usually designed to store enough MSW for 5–7 days of incineration.

This subsystem includes the MSW deposit pool, grab, crusher, feed hopper, and fault removal and monitoring devices [54]. The MSW deposit pool provides a space for storage, mixing, and removal of large MSW. A large MSWI plant typically has one deposit pool to supply 3–4 incinerators, each with multiple feed hoppers, usually served by 1–2 cranes and grabs above the pit. Operators monitor screens or visually check the speed at which MSW slides into the furnace from the feed hopper to determine feed frequency. If large objects block the feed port, the fault removal device in the feed hopper can push the objects back into the deposit pool [55]. Operators can also use the grab to pick up large items and send them to the crusher above the deposit pool for crushing [56].

2.1.2. Solid Waste Combustion Subsystem

The solid waste combustion subsystem is the key of an MSWI plant, determining the overall process flow and equipment configuration [57]. This subsystem typically includes an incinerator, feeder, combustion air supply equipment, auxiliary fuel supply and combustion equipment, reagent supply equipment, and slag discharge and treatment devices [58]. Key components within the incinerator are the grate and combustion chamber [59]. The grate is usually a mechanically movable surface where MSW is flipped and burned. Above the grate, the combustion chamber allows several seconds of residence time for combustion gases. Primary air is sprayed from below the grate to mix with the MSW layer, while secondary air from above enhances the mixing of combustion gases.

## Page 5

The combustion process of MSW involves the following steps: ① evaporation of moisture on the solid surface; ② evaporation of moisture inside the solid; ③ ignition and combustion of volatile components in the solid; ④ surface combustion of solid carbon; ⑤ completion of combustion. These stages can be grouped into two main processes: drying (steps 1 and 2) and combustion (steps 3 to 5). Combustion is further categorized into primary and secondary stages, where the primary stage initiates combustion, and the secondary stage completes it. MSW combustion primarily relies on decomposition combustion, and primary air alone is insufficient for complete combustion [60]. Its role is to burn volatile components and decompose macromolecular elements. During primary combustion, CO₂ may sometimes be reduced, significantly affected by temperature. In secondary combustion, flammable gases and particulate carbon produced during primary combustion undergo homogeneous gaseous combustion [61]. The efficiency of this process, indicated by CO concentration, is crucial not only for energy recovery but also for suppressing the formation of harmful dioxins, thus ensuring environmental safety. Therefore, the incineration process in a grate furnace must be designed based on these combustion mechanisms and characteristics. In MSWI plants, incinerators can be divided into different zones: the solid-phase MSW combustion zone on the grate, the gas-phase component combustion zone, the selective non-catalytic reduction (SNCR) [62] denitrification zone, the waste heat boiler heat exchange zone, and the flue gas cooling zone [63].

The primary objectives of an MSWI power plant are the reduction, harmless treatment, and resource utilization of MSW. Specific process parameters in the incinerator include ① combustion temperature: above 850 °C (900 °C is optimal); ② flue gas residence time: more than 2 s; ③ CO concentration: below 100 mg/m³ (1-h average); ④ stable combustion: avoid instantaneous CO concentrations above 100 × 10⁻⁶ g/m³ as much as possible; ⑤ daily management: set up thermometers, continuous CO analyzers, and continuous O₂ analyzers to monitor and control combustion process parameters in real time [64].

2.1.3. Waste Heat Exchange Subsystem

After cooling, the high-temperature flue gas from the incinerator can be treated through waste heat recovery and water spray cooling [65]. Waste heat boilers recover heat in three ways, namely, producing steam for power generation, combining heat and power, and providing hot water. Waste heat boilers in MSWI plants are either duct-type or integrated. Duct-type boilers are similar to conventional boilers, where fully combusted MSW in the incinerator allows flue gas to undergo heat exchange, reducing its temperature and generating steam or hot water [66]. Integrated boilers combine waste heat boilers and incinerators, often using water-cooled walls as combustion chambers [67].

2.1.4. Steam Power Generation Subsystem

In the power generation process, waste heat boilers transfer heat from the flue gas to water, transforming it into superheated steam with a precise pressure and temperature, which is critical for efficient energy conversion. This steam drives a turbo generator, converting thermal energy into electrical energy [68]. Practice shows significant heat loss during conversion, influenced by waste calorific value, boiler thermal efficiency, and turbo generator efficiency [69]. Combined heat and power can improve efficiency, as the turbine and generator efficiency during steam power generation is high (62–67%), whereas direct heating efficiency is relatively higher.

2.1.5. Flue Gas Cleaning Subsystem

Flue gas from the incinerator is the primary source of pollution in the MSWI process [70], containing a wide range of particulate and gaseous pollutants. A flue gas treatment system is required to remove these pollutants and achieve compliant emission standards. Particulate pollutants are removed by gravity settling, centrifugal separation, electrostatic precipitation, and bag filtration. Gaseous pollutants like SO₂, NO₂, HCL, and organic gases are purified through absorption, adsorption, and redox technologies [71,72].

## Page 6

The main equipment includes settling chambers, which remove larger particles by gravity; cyclone dust collectors, which use centrifugal force to capture finer particles; electrostatic precipitators, which apply electric charges to remove particulates; scrubbers, which neutralize gaseous pollutants through chemical reactions; and bag filters, which trap particulate matter in fabric bags.

2.1.6. Flue Gas Emission Subsystem

After dust removal, flue gas is discharged into the atmosphere by an induced draft fan, monitored by a continuous emission monitoring system (CEMS). CEMS continuously monitors flue gas emissions, detecting concentrations of key pollutants such as particulate matter (PM), CO, SO₂, NOₓ, HCl, and O₂, along with operational parameters including flow rate, temperature, and pressure. CO₂ is also monitored, primarily for greenhouse gas reporting. It displays, prints, and transmits data to the MSWI process control system and regulatory authorities [5]. CEMS includes a gas pollutant content analysis system, dust concentration monitoring, flow detection system, and data collection and analysis system. The gas pollutant content analysis system comprises sampling probes, pipelines, pre-treatment systems, and analyzers. Common analysis methods are dilution, extraction, and direct measurement, with the extraction method being prevalent in MSWI plants.

2.2. Control Problem Description and Control Target Analysis

The MSWI process is a complex system of multiple industrial equipment, converting MSW into electricity, non-toxic flue gas, and non-combustible ash. To optimize operational efficiency, combustion quality, material consumption, and pollutant emission concentrations, multiple subsystems must be coordinated and controlled for whole-process optimization of this complex industrial process [73].

As shown in Figure 1, the MSWI process’s six subsystems can be summarized into four main stages: solid waste fermentation, solid waste combustion, waste heat exchange, and flue gas cleaning. During the solid waste fermentation stage, MSW undergoes biological fermentation and dehydration in storage tanks for 3 to 7 days, then is fed into hoppers by mechanical grabs for incineration. The main variable at this stage is the MSW calorific value, a key factor in optimizing the MSWI process. In the solid waste combustion stage, fermented MSW is fed into the incinerator, dried, burned, and fully combusted using push feeders and grates, eventually converting into ash and high-temperature flue gas. Key MVs at this stage are MSW feed rate, grate speed, and furnace air intake, while main CVs include furnace temperature, flue gas oxygen content, steam flow, and combustion line. In the waste heat exchange stage, high-temperature flue gas transfers heat through water-cooled walls and equipment, generating high-temperature and high-pressure steam that drives the turbo generator. Some steam is used for heating. Cooling rate control is crucial, with the main MV being boiler feed water quantity and the main CV being boiler steam flow. In the flue gas cleaning stage, flue gas undergoes purification processes such as SNCR denitrification, semi-dry desulfurization, activated carbon adsorption, and bag filtration. Finally, flue gas that meets emission standards is discharged into the atmosphere through a chimney. Key MVs are the consumption amounts of urea, activated carbon, and lime, while the main EI is pollutant emission concentration.

Based on the above analysis, the key to combustion process control is ensuring stable combustion through “air and material distribution” operations. Actuators of key MVs include primary and secondary air’s damper blades; grate equipment for drying, burning, and burnout speed; and their hydraulic power units. Key CVs include furnace temperature (FT), flue gas oxygen content (FGOC), steam flow (SF), and combustion line. The detailed description of these CVs is as follows.

Various physical and chemical reactions, heat and mass transfer, and multiphase fluid flow in the MSW combustion process, coupled with high temperature, high pressure, and multiphase interactions, make stable control of furnace temperature particularly important. The furnace temperature is typically measured by thermocouples, an important parameter

## Page 7

characterizing combustion stability and directly related to pollutant emissions. Its precise control is necessary. The "3T + E" principle states that the furnace's operating temperature should be maintained between 850 and 950 °C. This range facilitates the complete combustion of MSW, enhances burnout degree, achieves desired volume and mass reduction rates, and reduces pollutant concentration in the emitted flue gas.

Flue gas oxygen content is closely related to incineration efficiency and pollutant emissions. In practical operations, sufficient oxygen is needed for complete combustion, desulfurization, and denitrification in the incinerator. However, excessive oxygen increases flue gas loss, fan power consumption, and exhaust gas treatment scale, carrying away much heat and dust, as well as increasing fuel-derived NOx pollutant emissions. Conversely, a low excess air coefficient leads to increased incomplete combustion heat loss; reduced incineration efficiency; and production of large amounts of toxic gases such as dioxins, CO, and SO₂. Therefore, controlling flue gas oxygen content within a reasonable range is crucial for improving incineration efficiency, reducing pollutant emissions, and enhancing economic benefits.

During the MSWI process, waste burns on the grate with oxygen supplied to both the solid waste layer and the gas phase through the grate and furnace walls. The resulting flue gas, containing fly ash particles, transfers heat to the steam system, which is then converted into thermal and/or electrical energy. Economically, maximizing waste treatment and energy output are mutually supportive, as more material means more energy output. However, considerations of equipment lifespan impose constraints on process variables, particularly those affecting corrosion, such as furnace temperature and boiler steam flow. There is a direct conflict between economic goals, which demand high furnace temperatures and steam flow, and equipment lifespan, which can be compromised by these conditions. Therefore, stabilizing boiler steam flow is essential for maintaining both operational stability and equipment longevity [74].

Taking the key CVs of the MSWI process described above as an example, the multivariate intelligent optimization control problem can be described as follows:

\[
\begin{align*}
\{Y_{\text{Tem}}, Y_{\text{Oxy}}, Y_{\text{Ste}}^*} &= \arg (\min \{\|R - R^*\|\}) \\
\text{Equality constraints:} & \quad \begin{cases} 
\hat{R} = f_R(R, \{Y_{\text{Tem}}, Y_{\text{Oxy}}, Y_{\text{Ste}}\}, D) \\
\{Y_{\text{Tem}}, Y_{\text{Oxy}}, Y_{\text{Ste}}^*} = f_Y(\{Y_{\text{Tem}}, Y_{\text{Oxy}}, Y_{\text{Ste}}\}, \{U_{\text{Tem}}, U_{\text{Oxy}}, U_{\text{Ste}}\}, D) \\
\{\hat{U}_{\text{Tem}}, \hat{U}_{\text{Oxy}}, \hat{U}_{\text{Ste}}^*} = f_U((Y_{\text{Tem}} - Y_{\text{Tem}}), (Y_{\text{Oxy}} - Y_{\text{Oxy}}), (Y_{\text{Ste}} - Y_{\text{Ste}}), D, \theta_{\text{Tem}}, \theta_{\text{Oxy}}, \theta_{\text{Ste}})
\end{cases} \\
\text{s.t.} & \quad \begin{cases} 
R^{\text{min}} \leq R \leq R^{\text{max}} \\
Y_{\text{Tem}}^{\text{min}} \leq Y_{\text{Tem}} \leq Y_{\text{Tem}}^{\text{max}} \\
Y_{\text{Oxy}}^{\text{min}} \leq Y_{\text{Oxy}} \leq Y_{\text{Oxy}}^{\text{max}} \\
Y_{\text{Ste}}^{\text{min}} \leq Y_{\text{Ste}} \leq Y_{\text{Ste}}^{\text{max}} \\
U_{\text{Tem}}^{\text{min}} \leq U_{\text{Tem}} \leq U_{\text{Tem}}^{\text{max}} \\
U_{\text{Oxy}}^{\text{min}} \leq U_{\text{Oxy}} \leq U_{\text{Oxy}}^{\text{max}} \\
U_{\text{Ste}}^{\text{min}} \leq U_{\text{Ste}} \leq U_{\text{Ste}}^{\text{max}}
\end{cases}
\end{align*}
\]

where \(\{Y_{\text{Tem}}, Y_{\text{Oxy}}, Y_{\text{Ste}}\}, \{Y_{\text{Tem}}^*, Y_{\text{Oxy}}^*, Y_{\text{Ste}}^*\}\), and \(\{\hat{Y}_{\text{Tem}}, \hat{Y}_{\text{Oxy}}, \hat{Y}_{\text{Ste}}\}\) are the actual, desired, and dynamically modeled estimated values of the furnace temperature, flue gas oxygen content, and boiler steam flow, respectively; \(R\), \(R^*\), and \(\hat{R}\) are the actual, desired, and dynamically modeled estimated values of the operating indicators, respectively; \(U\) is the manipulated variable of the basic control loop; \(U_{\text{Tem}}\) and \(\hat{U}_{\text{Tem}}\) are the actual output value and dynamically modeled estimated value of the furnace temperature controller, respectively; \(U_{\text{Oxy}}\) and \(\hat{U}_{\text{Oxy}}\) are the actual output value and dynamically modeled estimated value of the flue gas oxygen content controller, respectively; \(U_{\text{Ste}}\) and \(\hat{U}_{\text{Ste}}\) are the actual output value and dynamically modeled estimated value of the boiler steam flow controller, respectively; \(f_R(\cdot)\), \(f_Y(\cdot)\), and \(f_U(\cdot)\) are the unknown nonlinear dynamic functions of the operating indicators, controlled objects, and controllers, respectively; \(D\) is external disturbances including MSW composition fluctuations, operating condition drifts, equipment wear, and maintenance; \(\theta_{\text{Tem}}\), \(\theta_{\text{Oxy}}\), and \(\theta_{\text{Ste}}\) are the parameters of the furnace temperature,

## Page 8

flu gas oxygen content, and boiler steam flow controllers, respectively; and superscripts min and max denote the minimum and maximum values of the variables.

In summary, the various control processes within an MSWI plant are interdependent and must be coordinated to maintain the incineration process within specified ranges [75]. To meet environmental regulations and optimize operation, the control objectives are as follows: (1) a furnace temperature above 850 °C with minimal fluctuations; (2) consistent thermal output, or uniform steam flow; (3) stable oxygen content in flue gas at the boiler outlet. These targets ensure effective operation [5]. However, due to the uncertain composition and calorific value of MSW, the combustion process often operates under dynamic and variable conditions. Effective controllers are necessary to achieve operational goals, guiding the design of MSWI process controllers.

2.3. Control Difficulties and Complexities Analysis

The stable operation of an MSWI plant relies on coordinating six subsystems: solid waste fermentation, combustion, waste heat exchange, steam power generation, flue gas cleaning, and emission. Each subsystem is distinct, influenced by external disturbances, and interconnected through material and energy flows (MSW, flue gas, steam, fly ash). This leads to multivariable coupling, nonlinearity, and time-varying complexities, detailed as follows.

(1) Online real-time detection of key EIs

From the perspective of control science research, the normal operation of intelligent optimization control, intelligent optimization decision making, and integrated intelligent optimization decision making and control systems depend on real-time detection of key operating indicators [76]. However, in the actual MSWI process, due to limitations in detection technology and the characteristics of key EIs, some are difficult to detect in real-time online. For example, the dioxins (DXN) emitted by MSWI require high specificity, selectivity, and sensitivity in detection technology [5]. Currently, commonly used DXN detection methods are offline direct detection methods, such as high-resolution gas chromatography/high-resolution mass spectrometry (HRGC/HRMS), bioassay, and immunoassay [77]. The main means of monitoring DXN emissions in industrial sites and environmental protection departments are still the above-mentioned offline direct detection methods, characterized by high complexity, large time lag scales (monthly/weekly), laboratory analysis, and high cost. In this context, to reduce DXN emission concentrations, most MSWI power plants adopt cost-insensitive adsorption strategies, which not only increase operating costs but also increase fly ash treatment costs.

(2) Multivariable coupling characteristics

From the previous analysis, it is clear that the process of MSW from entering the incinerator feed hopper to burning in the furnace to final burnout into slag involves major operating objects, including primary air volume, secondary air volume, drying grates, combustion grates, burnout grates, and their hydraulic power units. The main controlled variables include furnace temperature, flue gas oxygen content, main steam flow, furnace negative pressure, material layer thickness, and combustion line. The MSWI process system consists of multiple operating objects that need to closely coordinate and work together to complete the whole process, exhibiting significant multivariable characteristics. Additionally, there is a strong coupling between multiple controlled variables and manipulated variables across several loops. Strong coupling exists between inputs like primary and secondary air flows and outputs such as furnace temperature and flue gas oxygen content. Additionally, there is a strong coupling between the system’s inputs such as primary and secondary air volumes and the system’s outputs such as furnace temperature and flue gas oxygen content outputs, as well as between changes in feeder and grate speed and primary air flow.

(3) Nonlinear and time-varying characteristics

## Page 9

Typically, the designed annual operating time of the MSWI process is not less than 8000 h, making the operating process prone to changes in dynamic characteristics due to condition drift caused by equipment wear and MSW components. Additionally, seasonal and climatic changes lead to changes in the composition and characteristics of MSW fed into the furnace, also causing changes in the characteristics of the MSWI process. Clearly, the unknown time-varying characteristics of numerous disturbance factors can significantly impact and disrupt the operation of the MSWI process. Due to the complex and variable composition of MSW, condition drift in operating conditions, and factors such as equipment failure and maintenance, there are unknown nonlinear dynamic relationships between various process parameters, making it difficult to qualitatively and quantitatively describe them using mathematical and linear relationships. For example, there are obvious nonlinear dynamic relationships between primary air flow and flue gas oxygen content, secondary air flow and furnace temperature, primary and secondary air flows and flue gas oxygen content, and grate speed and boiler steam flow. Additionally, other influencing factors, such as leachate recirculation, turbine power generation, and boiler feedwater, will also change with the actual operating conditions, further exacerbating the nonlinear and time-varying characteristics affecting the MSWI process.

(4) Time-lag characteristics

The MSWI system is characterized by slow processing and large time lag system. Various process equipment and subsystems in the incineration process, such as waste grabs, grate propulsion speed, slag extractors, boiler drums, flue gas turbulence, and slag conveying processes, all exhibit typical time lag characteristics. Additionally, the basic loop control of air and material distribution also has a lag, causing a significant delay in the process from MSW incineration initiation to the final production of ash and flue gas and obtaining flue gas emission detection values.

(5) Multi-source disturbed and uncertain dynamic characteristics

The actual MSWI process has numerous disturbing factors and significant uncertain dynamic characteristics, primarily related to the composition and calorific value of MSW. Significant fluctuations in MSW composition are reflected in changes in the proportion of combustibles, causing the combustion line on the grate to move forward or backward accordingly. Accordingly, operating experts need to predict MSW composition changes based on changes in furnace flames and process data and then intervene in grate operating speed control. Additionally, if the calorific value of MSW is high enough, the incineration process can maintain furnace temperature using the flames produced by its own combustion; otherwise, auxiliary fuel is needed for combustion, introducing corresponding uncertain disturbances.

2.4. Model Predictive Control (MPC) Method and Its Advantages

Research indicates that the stable operation of the MSWI process is crucially dependent on the incinerator. The combustion process is characterized by complex physical and chemical reactions, making it a multiple input multiple output (MIMO) system with multiple loops, strong coupling, and nonlinearity, common in process industries [78]. Effective control and stability rely on coordinating various manipulated and controlled variables, while also addressing MSW variability, equipment maintenance, and operational management. Therefore, APC technologies [79–81] are essential for managing the complex and nonlinear nature of the combustion process.

Model predictive control (MPC) [82,83] is one of the most widely used APC technologies [84] and has been extensively researched and applied in fields such as urban wastewater treatment, cement kilns, and blast furnace ironmaking. MPC is a multi-objective [85] discrete control method that solves an optimization problem at each iteration to determine the optimal control law within a finite time horizon and specified constraints [86]. This iterative optimization process minimizes the objective function to derive the best control sequence, of which only the first control action is applied to the process [87].

## Page 10

The classic control structure of MPC is shown in Figure 2, where \( u \) is the control input (i.e., MV), \( y_r \) is the setpoint reference trajectory, \( y \) is the control output (i.e., CV), \( e \) is the system error, \( d \) is the external disturbance, \( \hat{y} \) is the predicted model output value, \( \varepsilon \) is the prediction error, and \( y_p \) is the feedback-corrected output value.

As shown in Figure 2, MPC mainly consists of three parts: predictive model, rolling optimization, and feedback correction. The functions of each part are as follows.

(1) Predictive model: It is used to predict the future behavior of the system. By establishing a mathematical model of the system, the predictive model can estimate future outputs based on current and past data for use in subsequent rolling optimizations. Its inputs are the historical and current state, and its output is the predicted future CV. For data-driven controlled variable predictive models, it is typically described as a nonlinear autoregressive exogenous (NARX) system:

\[
\hat{y}(t) = f[\hat{y}(t-1), \hat{y}(t-2), \dots, \hat{y}(t-n_y), u(t-1), u(t-2), \dots, u(t-n_u)]
\]  

(2) where \( f(\cdot) \) is the unknown nonlinear multiple-input multiple-output model used to construct the predictive model; \( \hat{y} \) and \( u \) are the system's output value and input vector, respectively; and \( n_y \) and \( n_u \) are the maximum lags of the system output and input, respectively.

(2) Rolling optimization: It is used to minimize a predefined objective function by optimizing the future control input sequence. Rolling optimization is performed at each sampling instant, and only the first optimized control input is executed, with the remaining parts being re-optimized at the next instant. The implementation of the optimization algorithm is based on the accurate prediction of controlled variables by the predictive model and the design of the optimization algorithm. As a necessary condition for MPC, the objective function describes various error metrics and energy usage as a quadratic function. In classic MPC, the objective function is usually set as follows:

\[
J(t) = \sum_{i=1}^{H_p} e(t+i_p)^T w_{ip}^y e(t+i_p) + \sum_{j=1}^{H_u} \Delta u(t+j_u-1)^T w_{ju}^u \Delta u(t+j_u-1)
\]  

(3) where \( H_p \) and \( H_u \) are the prediction and control horizons set by the system, respectively (i.e., the steps of the predicted values and control law sets at each system iteration, satisfying \( H_p > H_u \) [42]); \( e(t) = y_r(t) - y_p(t) \) is the system error vector at time \( t \); \( \Delta u(t) \) is the change in control law at time \( t \); \( w_{ip}^y \) and \( w_{ju}^u \) are the weight

## Page 11

parameters of the objective function; and \( J \) is the online optimization control objective function of the system.

(3) Feedback correction: It is used to adjust the predictive model output \( \hat{y} \) at each control instant to address model mismatches and external disturbances. Through real-time measured feedback, MPC can correct the predictive model's error, thereby maintaining system stability and performance. The general form of feedback correction can be expressed as

\[
y_p(t) = \hat{y}(t) + K(\hat{y}(t) - y(t))
\]  

(4)

where \( K > 0 \) is the feedback gain.

The main advantages of MPC include [41]: (1) applicability to uncertain MIMO systems with constraints, significant delays, nonlinearity, and randomness; (2) rolling optimization and feedback correction mechanisms that compensate for uncertainties due to model mismatches and external disturbances; (3) prediction of future system behavior using a predictive model, allowing potential issues to be anticipated and addressed, which ensures accurate control strategies and system stability; (4) optimization of the control input sequence at each step to improve system performance indicators (e.g., energy consumption, efficiency, quality), enhancing overall system performance and economic benefits. Consequently, MPC is widely recognized in complex industrial process control.

3. Current Status of Incinerator Modeling for Control

Combustion is a natural process that converts the chemical energy (potential energy) of materials into thermal and radiant energy (kinetic energy) through rapid heat release. As a low-quality fuel, municipal solid waste (MSW) contains high moisture, various non-combustibles, and pollutants, leading to compositional heterogeneity and size non-uniformity. Thus, the combustion complexity of MSW exceeds that of conventional fuels like coal and wood. The production of toxic gases (DXN, NOx, SO₂) during the MSWI process raises environmental concerns [89]. Effectively controlling and optimizing MSWI requires a precise understanding of the physical and chemical reactions involved [90]. The unique properties of MSW pose significant challenges. These challenges make it difficult to develop an accurate mathematical model for the combustion and heat exchange processes [91]. Therefore, understanding MSW combustion characteristics is crucial.

Complex industrial processes often involve mechanisms that are hard to describe. These processes also face high uncertainty in disturbances and fluctuating operating conditions. Therefore, constructing accurate data-driven models, guided by expert knowledge, is crucial for intelligent control research [92,93]. In the MSWI process, from a control perspective, the combustion and heat exchange processes involve manipulated variables such as feed rate, air flow rate, and grate speed; controlled variables like furnace temperature, steam flow, flue gas oxygen content, and combustion line position; and auxiliary variables (AVs) or disturbance variables (DVs) including MSW composition and calorific value, layer thickness, combustion state, equipment wear and maintenance status, and ash and slag buildup in the furnace.

Table 1 shows various modeling techniques for controlled objects for MSWI process control.

Table 1. Modeling technology of controlled objects for MSWI process control.

| Method | MSWI Parameters | Comments and Summary | Author/Year | Reference |
|--------|-----------------|----------------------|------------|-----------|
| System identification and dynamic models based on first principles | - MVs: MSW inlet flow rate, grate speed, primary air flow rate, secondary air flow rate - CVs: Steam flow rate, flue gas oxygen content | - Model verification through system identification ensures the success of the model in practical applications; dynamic models contribute to optimizing process operational performance | Leskens et al., 2002 | [94] |

## Page 12

Table 1. Cont.

| Method                                                                 | MSWI Parameters                                                                 | Comments and Summary                                                                 | Author/Year | Reference |
|--------------------------------------------------------------------------|-------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|-------------|------------|
| Auto-regressive with extra inputs (ARX) models                          | · MVs: MSW inlet flow rate, grate speed, primary air flow rate, secondary air flow rate<br>· CVs: Steam flow rate, flue gas oxygen content | · Model reduction is applied to each transfer function of the MIMO ARX model separately, which simplifies the model while maintaining its essential dynamics | Leskens et al., 2002 | [95]      |
| System identification, state-space models                             | · MVs: Input mass flow rate of Ca (OH)2<br>· CVs/Els: Outlet concentration of HCl, pressure drop across the baghouse filter | · Verified through system identification techniques, reliable and suitable for control, capable of reducing reagent consumption and optimizing control performance | Riccardo et al., 2022 | [96]      |
| Dynamic process and disturbance models obtained experimentally | · MVs: MSW inlet flow rate, grate speed, primary air flow rate, secondary air flow rate<br>· CVs: Steam flow rate, flue gas oxygen content | · Capable of handling multivariable interactive processes, multiple conflicting objectives, and constraint conditions | Leskens et al., 2005 | [97]      |
| Neural networks models                                                | · MVs: MSW inlet flow rate, grate speed, primary air flow rate, secondary air flow rate<br>· CVs: Steam flow rate, flue gas oxygen content | · Data-driven neural network models can capture and describe the unique dynamic behavior of each controlled object | Qin et al., 2008 | [98]      |
| Multi-zone, zero-dimensional modeling approach                  | · MVs: Air flow rate, MSW supply rate, steam valve<br>· CVs: Oxygen mole fraction in exhaust gas, steam generation rate, steam pressure | · Capable of simulating real plant operation data, accurately predicting system behavior, with relatively low computational resources requirements | Cho et al., 2017 | [99]      |
| Ensemble decision tree                                                | · MVs: Air flow rate, MSW feed rate<br>· CVs: Furnace temperature, flue gas oxygen concentration, steam flow | · Combines random forest and gradient boosting decision tree to construct a MIMO controlled object model with historical data | Wang et al., 2021 | [100]      |
| Cascaded transfer function, particle swarm optimization (PSO) | · MVs: Primary air flow rate<br>· CVs: Furnace temperature, flue gas oxygen content, steam flow | · The predictive values of the established system model are consistent with the actual situation, capable of reflecting the dynamic characteristics of the system under actual working conditions | Chen et al., 2023 | [101]      |
| Random forest (RF) and gradient boosting decision tree (GBDT) | · MVs: Air flow rate of the left 1 drying grate, drying grate, right 1 air flow rate, total 37 variables<br>· CVs: Furnace temperature, flue gas oxygen concentration, and steam flow | · Developed for actual industrial processes, provides a reliable engineering verification environment, and considers the MIMO characteristics of the MSWI process | Wang et al., 2023 | [102]      |
| Linear regression decision tree (LRDT)                                | · MVs: Primary air flow, secondary air flow, drying grate average speed, feeder average speed<br>· CVs: Furnace temperature | · Furnace temperature model based on LRDT with leaf predictions based on a single path as the final output, and it has high interpretability | Xia et al., 2023 | [103]      |

## Page 13

Table 1. Cont.

| Method                  | MSWI Parameters                                                                 | Comments and Summary                                                                 | Author/Year | Reference |
|-------------------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|-------------|------------|
| LRTD                     | · MVs: Primary air flow, secondary air flow, average drying grate speed, average feeder speed                                                                 | · Realize multivariable coupled control based on off-site data simulation                                 | Wang et al., 2023 | [104]     |
| Mechanical modeling based on material and energy balance | · MVs: MSW grab quantity, MSW push quantity, drying grate speed, combustion grate 1 speed, combustion grate 2 speed, ash grate speed, primary air flow and its branch flows, secondary air flow, induced draft fan flow                                                                 | · Provides a mechanistic modeling based on material and energy balance, enabling independent analysis of the internal characteristics, and achieving dynamic simulation of the whole process by calculating the inputs and outputs of each subprocess | Ding et al., 2023 | [105]     |
| T-S FNN                  | · MVs: Primary air flow, secondary air pressure, primary air heating temperature                                                                 | · Capable of reflecting the trend of furnace temperature changes with high fitting accuracy and realize furnace temperature control based on off-site data simulation | He et al., 2023 | [106]     |
| XGBoost-based serial-parallel ensemble model | · MVs: Feeder average speed, drying grate average speed, ammonia water injection amount, activated carbon injection amount, lime injection amount                                                                 | · Provides a whole-process MSWI model in terms of MVs as inputs                                                                 | Wang et al., 2024 | [107]     |

4. Current Status of Intelligent Controller Design for the MSWI Process

Effectively controlling the combustion process with numerous process parameters, strong coupling, and high nonlinearity has been a major research focus in both the industry and academia fields [108,109]. With advancements in industrial AI technology, developing intelligent control technologies for MSWI plants that match or exceed expert capabilities is essential for sustainable development.

Current reports highlight controllers aimed at achieving stable operation of key CVs in the MSWI process, including expert systems, human-simulated intelligent control, fuzzy logic control, machine learning control, and self-tuning PID control. However, these systems require significant manual adjustments and rely on precise knowledge of the MSWI process. MPC is anticipated to become the preferred method for future MSWI process control. MPC uses predictive models to forecast the system's future behavior, including disturbances, ensuring effective control. The following sections and Table 2 review controllers used in the MSWI process.

4.1. Expert Systems and Human-Simulated Intelligent Control

Early MSWI process control relied on domain experts manually managing the incineration process based on experience, which often resulted in inaccuracies and slow

## Page 14

response times. Expert systems simulate the IF-THEN rules of human reasoning [110], organizing domain experts' knowledge systematically to enable automatic adjustment of control strategies. These systems assist in real-time process control decisions within complex systems [111]. They solve problems that require expert knowledge by using data, knowledge bases, and control mechanisms, incorporating expert reasoning methods through AI techniques [112]. However, expert systems struggle with dynamic, unstructured problems in the MSWI process, as they require detailed rules and knowledge bases that are difficult to update in real time and lack reasoning and approximation capabilities under uncertainty [113].

Human-simulated intelligent control (HSIC) offers a knowledge-driven architecture to address precise control issues in complex systems [114]. HSIC leverages existing expert experience and theoretical insights to generalize human control skills and reasoning logics, proving more effective in dynamic environments compared to expert systems [115]. HSIC integrates multiple knowledge sources, identifies process dynamic features online, uses heuristic and intuitive reasoning, and combines open-loop and closed-loop control with qualitative and quantitative decision making [116]. Recent studies in the MSWI process include Li et al. [116], who addressed pollution and energy waste with a human-simulated intelligent control algorithm; Ju et al. [117], who proposed an optimization strategy for secondary flue gas pollution based on HSIC, showing rapid process stabilization; Ni et al. [118] and Xiao et al. [119], who developed furnace temperature control strategies simulating expert cognitive mechanisms; and Wu et al. [120], who improved an HSIC temperature control algorithm with a PSO algorithm for furnace control.

Due to the complex dynamics of the MSWI process and the need for precise and rapid control responses, HSIC faces limitations in these environments. More mature intelligent control technologies, such as fuzzy logic control, neural network control, and MPC, are often used to handle nonlinear behavior, environmental changes, and model uncertainties in complex industrial processes [121,122].

4.2. Fuzzy Logic Control

Given the limitations of expert systems in managing uncertainties in the MSWI process, fuzzy logic control (FLC), based on fuzzy set theory [123], provides an effective approach to address uncertainty and disturbance noise through fuzzification, fuzzy inference, and defuzzification [124]. Unlike expert systems with explicit rules, FLC uses fuzzy rules derived from expert knowledge or experience [125], allowing it to manage fuzzy concepts and uncertain information effectively, which is advantageous in complex systems [126].

Implementing a fuzzy logic controller for the MSWI process involves the following steps.

First, precise system errors are used as inputs, mapped to fuzzy numbers between 0 and 1 using predefined membership functions [127], to manage process uncertainty.

Next, the fuzzy inference process uses fuzzified inputs and a fuzzy rule base to generate fuzzy outputs [128]. Fuzzy rules, typically derived from expert experience or historical data, are expressed as "IF-THEN" statements and are categorized into two types [129]: Mamdani [130] and Takagi-Sugeno-Kang (TSK) [131], as shown in (5)–(6), respectively:

\[
\begin{align*}
\tilde{R}^j : & \text{ IF } x_1 \text{ is } \tilde{X}_1^j, x_2 \text{ is } \tilde{X}_2^j, \dots, \text{ and } x_n \text{ is } \tilde{X}_n^j, \\
& \text{ THEN } \delta_j = \tilde{Y}_j
\end{align*}
\]

(5)

\[
\begin{align*}
\tilde{R}^j : & \text{ IF } x_1 \text{ is } \tilde{X}_1^j, x_2 \text{ is } \tilde{X}_2^j, \dots, \text{ and } x_n \text{ is } \tilde{X}_n^j, \\
& \text{ THEN } \delta_j = w_0^j + w_1^j x_1 + \dots + w_n^j x_n
\end{align*}
\]

(6)

where \(\tilde{R}^j\) is the \(j\)th fuzzy rule \((j = 1, \dots, J)\), \(J\) is the total number of fuzzy rules, \(\tilde{X}_n^j\) is the fuzzy set corresponding to the \(j\)th rule for the nth input of the FLS, \(\delta_j\) is the consequent output corresponding to the \(j\)th rule, \(\tilde{Y}_j\) is the fuzzy set, and \(w^j = [w_0^j, \dots, w_n^j]\) is the weight of the consequent connection. This process enables the controller to simulate expert

## Page 15

decision making by comprehensively considering relevant fuzzy rules to manage fuzzy information and determine the corresponding control actions.

Finally, the fuzzy inference results are converted into precise control actions through defuzzification. These actions can be directly applied to the controlled object or system [132]. This process achieves the desired control effect.

To implement these steps, the design of a fuzzy logic controller involves selecting appropriate membership functions and fuzzy rules. Membership functions typically include Gaussian, elliptical, and piecewise linear types [133], while fuzzy rules mainly consist of Mamdani type and TSK type rules. The choice of different membership functions and rules directly affects the controller’s performance, so they should be selected based on the specific needs of the problem. References [129,134] provide a detailed discussion of these issues from both theoretical and practical perspectives.

Research on FLC-based MSWI intelligent control was primarily concentrated in its early stages. Qian et al. [135] addressed the compensation problem of the constructed MSW moisture content estimation model by designing a pusher control strategy based on fuzzy rules. Shen et al. [136,137] proposed a fuzzy rule controller for the furnace temperature control problem. Chang et al. [138] summarized domain engineer experience into fuzzy control rules applied to an MSWI power plant in Shenzhen and designed a fuzzy rule controller. Notably, studies focusing solely on designing control strategies using fuzzy logic for the MSWI process have become rare. This is because the performance of a fuzzy logic controller heavily depends on its structural design, making it challenging to find the optimal fuzzy rules and membership functions for complex control systems like the MSWI process. Furthermore, once fuzzy rules and membership functions are set, they remain fixed, making it difficult to adapt to complex dynamic changes in the process, highlighting a lack of adaptability in the control system. Consequently, studies have introduced adaptive mechanisms to improve the performance of fuzzy logic controllers, such as integrating fuzzy logic with machine learning algorithms [139] or intelligent optimization algorithms [140].

4.3. Machine Learning Control

Machine-learning-based controllers [141,142] interact with the control system through trial and error, adaptively searching for the optimal control law \(u^*\). In MSWI process intelligent control, machine learning controllers are mainly applied in controller design, self-tuning PID parameters, and constructing predictive models for MPC. Self-tuning PID parameters and predictive model construction for MPC will be discussed in detail in the following section. This section primarily introduces research on machine learning algorithms in controller design. Regarding its application in MSWI process intelligent control, it can be divided into neural network control and fuzzy neural control from the perspective of uncertainty handling [143].

4.3.1. Neural Network Control

Neural network control [144,145] leverages the nonlinear mapping ability and self-learning capability of artificial neural networks to achieve complex system control. It learns from data samples to simulate the system’s dynamic behavior and automatically adjusts the controller’s internal parameters based on system errors to achieve the desired control effect. Through learning, a neural network control system can continuously optimize via online learning, adapt to environmental changes and system parameter variations, and possesses nonlinear processing and adaptive learning capabilities. For the control problem of lime slurry flow at the desulfurization tower inlet of an MSWI power plant, You et al. [146] designed a neural controller using a BPNN and trained the artificial neural network with a large amount of process data accumulated under manual control mode to replace manual control. Luo et al. [147] incorporated neural network algorithms into the original traditional PID controller, effectively overcoming the problems of traditional PID control.

The adaptive capability of neural networks has led to their application in MSWI process control. However, the “black box” nature [148,149] of neural networks makes

## Page 16

their decision-making process difficult to interpret, and they face limitations in handling uncertainty. Consequently, studies focusing solely on using neural networks for intelligent control are currently rare, with most existing research combining neural networks with other intelligent control techniques in a hybrid strategy.

4.3.2. Fuzzy Neural Network Control

Given the limitations of FLC in adaptability and the self-learning and self-adaptive capabilities of neural networks, Lee et al. [150] first introduced the fuzzy concept into neurons, proposing the fuzzy neural network (FNN). Subsequently, Strefezza et al. [151] used it to construct an FNN controller, employing the backpropagation algorithm to adaptively update the controller's membership functions, achieving position tracking of a direct current motor. Since then, FNN has been widely applied in the intelligent control of industrial processes [152,153].

The FNN structure can be described as a connectionist model implementing FLC based on neural networks. It integrates traditional FLC functions into a network structure through distributed learning capabilities [154], translating control language into definite control laws while retaining the qualitative states and linguistic interpretations of fuzzy rules. Simultaneously, fuzzy rules and membership functions are adaptively optimized through backpropagation or other learning algorithms, achieving online updates of the network.

FNN combines the reasoning ability of FLC with the learning capability of NN, making it widely applicable in the MSWI process. For single-loop control of furnace temperature, Tian et al. [155] designed a furnace temperature controller based on the gradient descent method and a self-organizing algorithm of add–delete–reorganize mode; He et al. [156] designed a self-organizing FNN controller for furnace temperature and developed an event-triggered mechanism based on fixed thresholds to improve the update efficiency of the controller; Ding et al. [157] proposed an event-triggered online learning fuzzy neural robust controller, established a TS-FNN-based controlled object model and an online learning fuzzy neural controller for furnace temperature, and designed an event-triggered mechanism to reduce equipment wear while maintaining control performance. To further address uncertainty issues in furnace temperature control, Tang et al. [158] designed an IT2FNN controller to enhance interpretability and robustness against uncertainty, validating its effectiveness through simulation based on actual industrial data. For the simultaneous control of furnace temperature and flue gas oxygen content, Ding et al. [159] proposed a self-organizing FNN controller. However, the above studies apply to single operating conditions, and their generalizability requires enhancement. To reduce mechanical wear and energy consumption during the control process, Ding et al. [160] introduced an event-triggered mechanism in the controller, with experimental results showing that this control strategy reduced energy consumption by 66.23% and improved multivariable tracking control accuracy. Furthermore, to address strong coupling and time-varying dynamics in the control process, Ding et al. [161] proposed a collaborative event-triggered self-organizing FNN multivariable controller with multi-task learning to achieve adaptive multivariable control of the MSWI process, establishing an FNN multivariable controller for synchronous control of furnace temperature and flue gas oxygen content.

4.4. Self-Tuning PID Control

Due to their simple structure and ease of design, PID controllers account for about 95% of use in engineering automatic control systems [162,163] and have significant influence [164]. In actual incineration processes, the nonlinearity, time-variability, and large lag characteristics of the controlled object, combined with environmental noise and other external interference, make it difficult to establish an accurate mathematical model and determine optimal controller parameters. Under these conditions, traditional PID control methods have limitations in control accuracy, self-learning ability, and adaptability. As previously mentioned, intelligent algorithms, including fuzzy logic, neural networks, and metaheuristic algorithms, are often used for the adaptive selection of controller pa-

## Page 17

rameters [165]. Therefore, exploring PID control with online adaptive parameter tuning capabilities based on these intelligent algorithms has become a key research direction in the application of intelligent control in industrial processes [166].

Currently, PID controller parameter tuning methods are primarily divided into model-free tuning and tuning based on the controlled object model. In the MSWI process, given the difficulty in obtaining an accurate furnace temperature-controlled object model, existing research primarily focuses on model-free tuning based on intelligent algorithms. For furnace temperature control, He et al. [167] used a radial basis function neural network to tune the PID controller; Dai et al. [168] established a rule base suitable for the combustion process based on expert experience and designed a fuzzy PID controller; for multi-loop control of furnace temperature, flue gas oxygen content, and main steam flow, Wang et al. [104] designed a single-neuron adaptive PID controller; Ding et al. [169] constructed an adaptive PID controller based on a quasi-diagonal recurrent NN. Additionally, existing studies have reported research on self-tuning PID controllers based on metaheuristic algorithms [147], but these do not directly apply optimization algorithms to PID parameter tuning; instead, they adjust the PID controller by optimizing neural network parameters.

The various controller design techniques for the MSWI process mentioned above are shown in Table 2.

### Table 2. Design techniques of various intelligent controllers for the MSWI process.

| Controller Type | Process Model | MSWI Parameter | Inference | Author/Year | Reference |
|-----------------|--------------|-----------------|-----------|------------|-----------|
| **Expert systems and human-simulated intelligent control** | Transfer function | · MVs/AVs: Furnace temperature, mixing degree of MSW, flue gas residence time, excess air ratio · CVs/Els: Dioxin-like organic chloride, particulate matter, NOx, and CO, etc. | · Integrated control strategy, based on HSIC and integrated with expert knowledge · With high control accuracy, good dynamic and steady-state quality, and strong robustness | Ni et al., 2014 | [118] |
|                 | Second-order lag transfer function | · MVs/AVs: MSW quantity, air flow volume · CVs: Furnace temperature | · Demonstrated strong anti-interference capability, good control quality, fast response, and small steady-state error | Xiao et al., 2015 | [119] |
|                 | Transfer function | · MVs/AVs: Oxygen concentration, etc. · CVs: Furnace temperature, furnace pressure | · HSIC combined with PSO algorithm · The improved PSO algorithm enhances the ability to resist external pulse interference, showing strong robustness even when process parameters change significantly | Wu Qian et al., 2018 | [120] |
|                 | Transfer function | · MVs: (Not explicitly mentioned) · CVs: Furnace temperature | · Strong robustness, small overshoot and oscillation, control quality superior to traditional PID control | Li et al., 2019 | [116] |
|                 | (Not explicitly mentioned) | · MVs: (Not explicitly mentioned) · CVs: Furnace temperature | · HSIC combined with an improved PSO algorithm · Intelligent optimization control during the incineration process is achieved, improving control accuracy and the system's dynamic stability | Ju et al., 2022 | [117] |

## Page 18

Table 2. Cont.

| Controller Type | Process Model | MSWI Parameter | Inference | Author/Year | Reference |
|----------------|--------------|----------------|-----------|------------|-----------|
| Neural network | Neural network | · MVs/AVs: Pile material speed, air flow volume · CVs: Steam flow, furnace temperature, flue gas oxygen content | · Improves control performance, solves the delay problem of moisture content estimation in traditional control methods | Qian et al., 1993 | [135] |
| Fuzzy logic control | Transfer function | · MVs/AVs: MSW feeding quantity · CVs: Furnace temperature | · Fuzzy adaptive control for furnace temperature · Designed a basic fuzzy controller and an intelligent synchronous modification weight factor module | Chang et al., 2004 | [138] |
| Fuzzy logic control | Shenzhen 150 t/d MSWI power plant | · MVs/AVs: MSW feeding quantity (feeding time and stopping time) · CVs: Furnace temperature | · Fuzzy adaptive control strategy and parameter correction module to ensure the effectiveness of the adaptive factor | Shen et al., 2004 | [136] |
| Fuzzy logic control | Shenzhen 150 t/d MSWI power plant | · MVs/AVs: Waste feeding amount (feeding time and stopping time) · CVs: Furnace temperature | · Adaptive fuzzy control strategy and combining genetic algorithms and neural network technology to optimize control parameters | Shen et al., 2005 | [137] |
| Neural network control | Second-order inertia transfer function and lag delay transfer function | · MVs/AVs: (Not explicitly mentioned) · CVs: Furnace temperature | · Combining BPNN with PID for adjusting PID parameters · Optimizing the BPNN through PSO to improve the global optimality of control parameters | Luo et al., 2023 | [147] |
| Neural network control | BPNN | · MVs: Lime slurry flow · CVs/Els: Emission concentration of acidic gases (SO2 and HCl) | · Using a BPNN genetic algorithm strategy, replacing manual control by training an artificial neural network · The control output is smoother than the PID mode, can achieve the effect of manual control, and can reduce workload at the same time | You et al., 2024 | [146] |
| Neural network control | LRDT | · MVs: Primary air flow, secondary air flow, average feeder speed, average drying grate speed, and ammonia water injection amount · CVs: Furnace temperature | · Adaptive TS-FNN controller · Good decoupling performance, robustness, and anti-interference capabilities | Tian et al., 2023 | [155] |
| Fuzzy neural control | TS-FNN | · MVs: Secondary air pressure, primary air heating temperature · CVs: Furnace temperature | · Event-triggered self-organizing FNN control | He et al., 2023 | [156] |
| Fuzzy neural control | TS-FNN | · MVs: Primary air flow, drying grate speed · CVs: Furnace temperature | · Event-triggering mechanism · Controller convergence based on Lyapunov's second law | Ding et al., 2023 | [157] |
| Fuzzy neural control | MISO-LRDT | · MVs: Primary air flow, secondary air flow, feeder average speed, drying grate average speed, ammonia water injection amount · CVs: Furnace temperature | · Interval type-2 FNN controller · Stability analysis | Tang et al., 2023 | [158] |

## Page 19

Table 2. Cont.

| Controller Type | Process Model | MSWI Parameter | Inference | Author/Year | Reference |
|----------------|--------------|----------------|-----------|------------|-----------|
| Fuzzy neural control | MIMO-TSFNN | · MVs: Primary air flow, drying grate speed, secondary air flow · CVs: Furnace temperature, flue gas oxygen content | · Data-driven modeling and self-organizing control method · Effectiveness of the model and controller was verified | Ding et al., 2023 | [159] |
|                | MIMO-TSFNN | · MVs: Primary air flow, drying grate speed · CVs: Furnace temperature, flue gas oxygen content | · Event-triggered FNN multivariable controller | Ding et al., 2023 | [160] |
|                | MIMO-TSFNN | · MVs: Primary air flow, drying grate speed · CVs: Furnace temperature, flue gas oxygen content | · Dynamic self-organizing mechanism | Ding et al., 2023 | [161] |
|                | Transfer function | · MVs: MSW feeding quantity (feeding time and stopping time), primary air flow · CVs: Furnace temperature | · Fuzzy control method, rule base established based on operator experience · Compare fuzzy control with PID control algorithms | Dai et al., 2019 | [168] |
| Self-tuning PID control | TS-FNN | · MVs: Primary air flow · CVs: Furnace temperature | · Event-triggered RBF-PID controller · Online updating of network parameters through gradient descent algorithm and recursive least squares algorithm | He et al., 2022 | [167] |
|                | MIMO-TSFNN | · MVs: Primary air flow, secondary air flow, drying grate speed · CVs: Flue gas oxygen content, furnace temperature, steam flow | · Multi-loop PID controller based on quasi-diagonal recurrent neural network · Adaptively adjusting PID parameters | Ding et al., 2022 | [169] |
|                | Tikhonov-LRDT | · MVs: Primary air flow, secondary air flow, feeder average speed, drying grate average speed · CVs: Furnace temperature, steam flow, flue gas oxygen content | · Multi-input multi-output control method based on single-neuron adaptive PID controller · Online continuous adjustment of neuron weight coefficients through supervised Hebb learning algorithm to achieve set-point tracking control | Wang et al., 2023 | [104] |

While intelligent control algorithms, with their self-learning and adaptive capabilities, are effective at handling unknown dynamic changes in the MSWI process, they still face certain shortcomings. The main challenge lies in their limitations in systematically addressing the following characteristics of MSWI control problems.

(1) Multi-dimensional and conflicting objectives: In the MSWI process, economic, environmental, and production indicators must be considered simultaneously, often leading to conflicting objectives. For instance, in furnace temperature control, increasing the combustion temperature can enhance energy recovery efficiency but may also damage the incineration equipment and increase emissions of harmful gases. This multi-objective optimization problem makes it challenging for a single control algorithm to find the optimal balance among all objectives.

(2) Multivariable and interaction characteristics: The MSWI process involves multiple interacting process variables, and the complex coupling relationships between these variables make multi-loop control difficult to achieve. Existing intelligent controllers have limitations in handling multivariable interactions and must rely on advanced MIMO methods to effectively manage these complex relationships [117].

## Page 20

(3) Constraints on process variables: Most process variables have strict operating ranges, and exceeding these ranges can lead to equipment damage or safety issues. Therefore, control algorithms must consider these constraints during execution to ensure that all MVs remain within safe limits. This requires control algorithms suitable for the MSWI process to have strong constraint-handling capabilities [44].

As analyzed in Section 2.4, the control strategy that can provide such a systematic approach is MPC [97], which is reviewed and detailed as follows.

5. Current Status of Model Predictive Controller for the MSWI Process

5.1. MPC Controller Design

MPC is an advanced control method that uses process models to predict the future behavior of the controlled object. By solving a constrained optimization problem, MPC implicitly determines the control law through rolling optimization, thereby shifting the challenge of controller design to modeling the controlled object [88].

The main advantage of MPC is its intuitive handling of multivariable situations, system constraints, and nonlinearity. Therefore, MPC has been successfully applied in various industrial fields, including blast furnace ironmaking [170], wastewater treatment [171,172], and refining processes [173]. These successful applications in other process industries suggest that MPC can effectively manage the dynamic and complex nature of processes, predicting future behavior and optimizing control signals to improve the efficiency and stability of the MSWI process while reducing pollutant emissions.

Early research on the MSWI process often used mechanistic models to construct predictive models for MPC. For example, Leskens et al. [97] proposed a linear MPC (LMPC) strategy for the simultaneous control of steam flow and flue gas oxygen content, using state-space equations to construct the model of the controlled object. To address the challenge posed by strong nonlinearity, which makes it difficult for LMPC to achieve optimal control effects, Leskens et al. [174,175] proposed a nonlinear MPC (NMPC) strategy by estimating the parameters of nonlinear state equations through a rolling horizon state estimator.

It is worth noting that the complex nonlinearity and dynamic characteristics of the MSWI process make it difficult to obtain precise mechanistic expressions for its predictive model, rendering conventional MPC methods based on dynamic matrix control and quadratic dynamic matrix control unsuitable [176]. Specifically, MPC methods that use linear state–space forms with observers or describe nonlinear quadratic matrix control forms cannot accurately predict future behavior and optimize control signals [177,178]. With the advent of AI technologies and industrial big data, extracting the essential characteristics of system dynamics through advanced machine learning techniques and constructing predictive models driven by large-scale, high-dimensional, and dynamically changing data has become a key focus in MSWI process research and application. Designing and constructing a typical MPC controller involves building a predictive model and selecting an objective function. By establishing a mathematical model that predicts the future behavior of the system, the controller can optimize current and future control inputs to achieve the best control effect. The objective function is typically quadratic, incorporating input terms, output terms (error terms), and special terms [84]. The input and output terms of the objective function evaluate the deviation of MV and CV from their reference trajectories to optimize tracking performance and limit energy usage. Special terms are additional components added to the objective function to address issues related to strict constraints, often using equal constraints and severe penalties to replace inequality constraints. Table 3 provides an analysis of predictive model construction methods and objective function selection in MPC, based on mechanistic and data-driven approaches reported in the reference.

## Page 21

Table 3. Statistical results of constructing prediction models and selecting objective functions in MSWI process MPC.

| Prediction Model Type | Prediction Model Design | Objective Function Form | Special Term | Reference |
|----------------------|------------------------|------------------------|--------------|------------|
| Mechanism driven     | Rolling time-domain state estimator, nonlinear state-space equations | Output terms | \ | [174] |
|                      | Linear state-space equations | Input and output terms | \ | [97,175,179] |
|                      | Subspace identification, partial differential equations | Input and output terms | \ | [180] |
|                      | Linear state-space equations | Input and output terms | Terminal constraint terms | [181] |
| Data driven          | IT2FNN | Output terms | \ | [158] |
|                      | SOFNN | Input and output terms | \ | [182] |
|                      | Improved long short-term memory (LSTM) | Input and output terms | \ | [183] |
|                      | Improved LSTM | Input and output terms | \ | [184] |
|                      | Improved random weight neural network (RWNN) | Input and output terms | \ | [185] |
|                      | RWNN | Input and output terms | \ | [186] |
|                      | LSTM | Input and output terms | \ | [187] |
|                      | RBFNN | Input and output terms | \ | [188] |
|                      | BPNN | Output terms | \ | [189] |

As shown in Table 3, the choice of the MPC objective function is largely independent of the predictive model type. Whether the predictive model is constructed using mechanistic or data-driven methods, the standard form of the objective function, composed of input and output terms, is predominantly used. Only Riccardo et al. [181] consider terminal constraints within the objective function. In early MSWI process research, challenges in data acquisition resulted in a scarcity of industrial process data, leading to the use of mechanistic models for predictive modeling. While these models can accurately represent physical and chemical processes, their high complexity, limited adaptability, and strong reliance on experimental data restrict their practical application. Recently, the advancement of industrial big data and machine learning technologies has led to an increased use of data-driven methods for predictive modeling in the MSWI process, primarily utilizing various neural network models. These models are highly valued for their ability to adapt to changing conditions through online updates and their rapid construction and application in industrial processes.

The MPC controllers reported for the MSWI process incorporate online updates of the predictive model, rolling optimization, and feedback correction. Rolling optimization applies the optimization results only for the current moment in each control cycle and updates the optimization window continuously to respond to real-time changes in the system state. Feedback correction involves comparing actual measurements with predicted values to adjust the controller's behavior. This process corrects model errors, preventing system deviations from the desired trajectory and ensuring stable operation. Online updating of the predictive model is a fundamental requirement for MPC in the MSWI process. Designing an MPC controller typically requires an accurate predictive model, but inevitable model mismatches in the actual MSWI process necessitate real-time adjustments to model parameters.

## Page 22

5.2. MPC Controller Online Update

This section presents the content of online updates for MPC, including predictive models, rolling optimization, and feedback correction [84]. We have modified it in terms of the MSWI process, which is shown in Figure 3.

![Figure 3. MPC design and online update flow chart.](image)

Optimization technology is primarily used to design MPC online update algorithms and evaluate improvement through these updates [84]. Initially, process data describing incineration dynamics is collected from industrial data acquisition platforms in MSWI power plants. Next, correlation analysis identifies MV and CV, and a model of the controlled object is constructed, using other less relevant parameters as external disturbance variables. Then, models describing input–output relationships and time-domain dynamics are then built using data-driven modeling techniques and machine learning algorithms. The selected model is used to implement the MPC controller. The objective function describes standard controller performance indicators, including input, output, and special terms, which also serve as constraints to prevent instability and untunable parameters. Optimization algorithms are also used for online MPC updates, which can be done sequentially or in parallel, with formulated constraint conditions. This allows for the selection of parameters for optimization according to industrial demands, such as output accuracy and energy savings. The performance of the online-updated MPC replaces the default MPC controller based on historical data. Finally, performance evaluation based on different operational indicators is conducted, and industrial application in the MSWI process is realized.

This section surveys various MPC online update algorithms, determining their feasibility in MSWI process applications and identifying challenges related to MPC updates in disturbance scenarios.

## Page 23

### 5.2.1. Online Update of Prediction Model

Current research constructs predictive models using machine learning algorithms, updating parameters with gradient methods. To fully utilize historical sample data containing prior knowledge and expert experience from MSWI plants, researchers have improved learning algorithms to enhance feature extraction and learning capabilities. Qiao et al. [183] proposed an event-triggered adaptive MPC strategy for flue gas oxygen content control, using time-based gradient descent (GD) for online model parameter updates to handle uncertainties and employing the PSO algorithm to optimize hyperparameters. Sun et al. [184] proposed an MPC strategy based on dual LSTM neural networks, employing self-organizing LSTM to construct a compact model for flue gas oxygen content and using time-based GD for online parameter updates. Wang et al. [185] developed a nonlinear predictive model for NOx emissions using an improved RWNN, employing recursive least squares for online updating of the RWNN hidden layer's output weights. Hu et al. [186] proposed a nonlinear MPC method for furnace temperature, using RWNN to establish an offline static nonlinear predictive model and employing recursive least squares to update the RWNN hidden layer neurons' output weights, thus creating a dynamic nonlinear predictive model. To adapt models to frequent fluctuations in MSWI process conditions, researchers have introduced structural update strategies into the online update process. Sun et al. [187] proposed a data-driven method for predicting and controlling flue gas oxygen content in the MSW increment process, designing a self-organizing LSTM-based predictive model that dynamically adjusts the hidden layer structure based on neuron activity and significance, improving prediction accuracy and using GD to solve control laws. Meng et al. [181] developed a self-organizing FNN using self-organizing add–delete neuron mechanisms and the Levenberg–Marquardt (LM) algorithm, resulting in a predictive model with a simplified structure and high accuracy, and they designed an MPC method for MSWI furnace temperature based on this model. Tang et al. [158] developed an IT2FNN predictive model with online parameter learning and self-organizing mechanisms and designed an MPC control strategy for furnace temperature. Table 4 analyzes the online update methods used for predictive models and models requiring online updates.

### Table 4. Statistical analysis of prediction models and methods used for online model updating in MSWI process MPC.

| Prediction Model | Parameter Update | Structure Update | Performance Improvement | Author/Year | Reference |
|------------------|------------------|------------------|----------------------------|-------------|------------|
| IT2FNN           | GD               | ✓                | - Dynamic optimization of model parameters and adjustment of network structure | Tang et al., 2023 | [158]     |
|                  |                  | ✓                | - Designed to improve prediction effects, enhance anti-interference capabilities, and ensure the closed-loop stability of the control system |             |            |
| SOFNN             | LM algorithm     | ✓                | - Obtained a prediction model with streamlined structure and higher prediction accuracy | Meng et al., 2023 | [181]     |
|                  |                  | ✓                | - Enhancing control precision and robustness |             |            |
| Improve LSTM      | Back propagation algorithm | ✓ | - Self-organization of network structure based on neuron activity and importance | Sun et al., 2023 | [184]     |
| Improved RWNN     | Recursive least squares | ✓ | - Online update of RWNN hidden layer output weights using recursive least squares to adapt to the dynamic characteristics of the MSWI process | Wang et al., 2023 | [185]     |

## Page 24

Table 4. Cont.

| Prediction Model | Parameter Update | Structure Update | Performance Improvement | Author/Year | Reference |
|------------------|-------------------|-----------------|-------------------------|-------------|-----------|
| RWNN              | Recursive least squares | \(\backslash\) | Improved the accuracy of the furnace temperature prediction model, adapting to the time-varying characteristics | Hu et al., 2023 | [186] |
| LSTM              | GD                | \(\backslash\) | Used adaptive fuzzy C-means algorithm to assist in determining RBF network parameters and online updating | Sun et al., 2023 | [187] |
| RBFNN             | GD                | \(\backslash\) | Improved the accuracy of the prediction model, enhancing the adaptability and stability of the control method | Sun et al., 2023 | [188] |
| BPNN              | GD                | \(\backslash\) | Real-time adjustment of BPNN weight parameters to improve tracking performance and interference capability | Wang et al., 2023 | [189] |
| Improved LSTM     | Backpropagation through time algorithm | \(\backslash\) | Dynamic parameter adjustment based on prediction error and model parameter changes | Qiao et al., 2024 | [183] |

5.2.2. Online Update of Rolling Optimization

MPC dynamically solves the control law through rolling optimization, enabling system behavior prediction and online updates in each control cycle. Traditionally, this relies on mechanistic numerical methods, requiring an in-depth understanding and precise mathematical description of the system's physical or chemical processes. Due to the MSWI process's complexity and uncertainty, its predictive model is constructed using "black box" machine learning models, making conventional mechanistic numerical methods challenging to apply directly. Therefore, control strategies now rely on optimization algorithms. Among these, GD is widely used for its simplicity and applicability. Qiao et al. [183], Sun et al. [184,187,188], Tang et al. [158], and Wang et al. [189] all utilize GD to solve control laws in rolling optimization. To further expand the search scope and achieve optimal performance, metaheuristic algorithms are also applied to the rolling optimization process. Yan et al. [185] designed a PSO method to calculate the optimal control law for each control sequence in constraint-backward layer optimization. Hu et al. [186] combined an improved seagull optimization algorithm with a set-point evaluation and learning model, resulting in an enhanced rolling optimization strategy to improve NMPC solution performance. Table 5 analyzes the online update methods used in rolling optimization.

Table 5. Statistical results of online update methods used for MPC rolling optimization in the MSWI process.

| Manipulated Variable | Rolling Optimization Method | Prediction Horizon | Control Horizon | Performance | Author/Year | Reference |
|-----------------------|----------------------------|---------------------|-----------------|-------------|------------|-----------|
| MSW feed rate, grate speed, primary air flow, secondary air flow | Quadratic programming (QP) | \(\backslash\) | \(\backslash\) | Improved performance compared to conventional MSWI control systems, especially in handling large temporary disturbances | Leskens et al., 2005 | [97] |
| MSW feed rate, grate speed, primary air flow, secondary air flow | QP, state estimation | 5 | 5 | Demonstrated good closed-loop performance | Leskens et al., 2005 | [174] |

## Page 25

Table 5. Cont.

| Manipulated Variable | Rolling Optimization Method | Prediction Horizon | Control Horizon | Performance | Author/Year | Reference |
|----------------------|----------------------------|---------------------|----------------|--------------|-------------|-----------|
| MSW feed rate, grate speed, primary air flow, secondary air flow | Gradient method, sequential quadratic programming (SQP) | \ | \ | Demonstrated better disturbance rejection capabilities compared to multivariable PID and linear MPC | Leskens et al., 2008 | [175] |
| Throttle valve position, pump speed, flu gas speed, air flow speed | System identification, QP | 10 | 10 | Achieved good transient and steady-state responses, as well as decoupling performance and satisfactory disturbance rejection | Zhang et al., 2013 | [179] |
| MSW feed rate, feedwater, primary air flow, secondary air flow | QP, feedforward Control | \ | \ | MPC with feedforward provided superior performance, maintaining stable temperatures throughout the process | Nathan et al., 2018 | [180] |
| Drying grate speed, combustion grate 1 speed, combustion grate 2 speed | Improved seagull optimization algorithm | 3 | 2 | Achieved smooth control of furnace temperature in the MSWI process | Hu et al., 2022 | [186] |
| Secondary air flow | GD | 8 | 1 | Demonstrated effective control of furnace temperature, ensuring safe and stable operation and reducing pollutant emissions in flue gas | Tang et al., 2023 | [158] |
| \ | GD | \ | \ | Validated by actual industrial data, the proposed method is effective and excellent in furnace temperature prediction modeling and control | Meng et al., 2023 | [181] |
| Drying grate primary air flow, combustion grate 1 primary air flow, secondary air flow | Adaptive mutation PSO, GD | 1-5 | 1-5 | Achieved promising tracking control performance for flue gas oxygen content and improved operational performance | Sun et al., 2023 | [184] |
| Drying grate 1 primary air flow, combustion grate 1 primary air flow, secondary air flow | PSO | 5 | 1 | Exhibited small control errors and good tracking performance | Wang et al., 2023 | [185] |
| Primary air flow and combustion grate 1 section primary flow | GD | 5 | 1 | Demonstrated better control performance in flue gas oxygen content control, with fast response and stable performance | Sun et al., 2023 | [187] |
| Drying grate primary air flow, combustion grate 1 primary air flow, secondary air flow | GD | 5 | 1 | Demonstrated better adaptability and disturbance rejection capabilities, achieving more precise control of flue gas oxygen content | Sun et al., 2023 | [188] |
| Secondary air flow | GD | \ | \ | Demonstrated the effectiveness of the method, showing enhanced tracking and anti-interference capabilities | Wang et al., 2023 | [189] |

## Page 26

Table 5. Cont.

| Manipulated Variable | Rolling Optimization Method | Prediction Horizon | Control Horizon | Performance | Author/Year | Reference |
|----------------------|----------------------------|---------------------|----------------|--------------|-------------|-----------|
| Drying grate, primary air flow, combustion grate 1 primary air flow | Event-triggered GD | 5 | 1 | Achieved satisfactory tracking control performance with fewer triggering events | Qiao et al., 2024 | [183] |

As shown in Table 5, for the MSWI process, existing MPC methods mainly use GD and its variants for parameter updates and rolling optimization, with limited application of metaheuristic algorithms [183,185]. However, this does not necessarily mean that gradient-based algorithms are optimal, as their performance depends on the actual application.

5.2.3. Online Update of Feedback Correction

System disturbances or model mismatches inevitably cause deviations between predicted and actual outputs. To reduce these deviations, the difference between predicted and actual outputs at the last moment is typically used for error feedback compensation [190]. References [185–188] employ error compensation-based feedback correction methods. However, these methods have significant lag and lack adaptability to complex nonlinear systems [191]. To address this, only Sun et al. [184] proposed a data-driven optimal control scheme with a hierarchical control structure, using the superior time series analysis capability of LSTM to establish another LSTM for predicting and correcting compensation errors. Table 6 analyzes the online update methods used for feedback correction in the reference.

Table 6. Statistical analysis of online update methods used for feedback correction in MPC for the MSWI process.

| Whether Feedback Correction | Methods | Formula | Author/Year | Reference |
|-------------------------------|--------|--------|-------------|-----------|
| Not explicitly mentioned        |        |        | Leskens, et al., 2005 | [97] |
| Not explicitly mentioned        |        |        | Leskens, et al., 2005 | [174] |
| Not explicitly mentioned        |        |        | Leskens et al., 2008 | [175] |
| Not explicitly mentioned        |        |        | Zhang et al., 2013 | [179] |
| Not explicitly mentioned        |        |        | Nathan, et al., 2018 | [180] |
| ✓                           | Error Feedback | \(e(k) = T(k) - T_m(k)\) \(T_p(k + j) = T_m(k + j) + \eta e(k)\) | Hu et al., 2022 | [186] |
| ✓                           | Error Feedback | \(\bar{e}(t) = y(t) - \hat{y}(t)\) \(\hat{y}(t + i) = \hat{y}(t + i) + \hat{e}(t)\) | Tang, et al., 2023 | [158] |
| Not explicitly mentioned        |        |        | Meng et al., 2023 | [181] |
| ✓                           | Error Feedback | \(\bar{e}(k + 1) = \bar{f}(y(k), u(k), e(k), e(k - 1), \ldots, e(k - kd))\) \(\hat{y}(k + i) = y_p(k + i) + \bar{e}(k + 1)\) | Sun et al., 2023 | [184] |
| ✓                           | Error Feedback | \(e(k) = y(k) - y_p(k)\) \(y_m(k + j) = y_m(k + j) + \lambda e(k)\) | Wang et al., 2023 | [185] |
| ✓                           | Error Feedback | \(err(t - 1) = y_d(t - 1) - y_p(t - 1)\) \(\hat{y}(t) = y_p(t) + err(t - 1)\) | Sun, et al., 2023 | [187] |
| ✓                           | Error Feedback | \(err(t - 1) = y(t - 1) - \hat{y}_p(t - 1)\) \(\hat{y}(t + 1) = \hat{y}_p(t + j) + err(t)\) | Sun, et al., 2023 | [188] |
| ✓                           | Error Feedback | \(e(t) = y(t) - \hat{y}_p(t)\) \(\hat{y}(t + j) = \hat{y}_p(t + j) + e(t)\) | Wang et al., 2023 | [189] |
| ✓                           | LSTM, PSO | Refer to Part IV of the reference for details | Qiao, et al., 2024 | [183] |

As shown in Table 6, feedback correction of the predictive model compensates for deviations between actual and predicted values. Most existing research uses simple cu-

## Page 27

mulative methods for compensation. Most of the studies in Table 6 are based on error compensation; only [184] designed an adaptive compensation strategy using LSTM. Thus, more research should be done in this area.

Abbreviations and their meanings are as Abbreviations in the back matter.

6. Conclusions

Developed and developing countries differ in their focus on MSWI research. Developed countries resolved MSWI process control problems under stable MSW calorific value 20 years ago based on their MSW characteristics, successfully applying MPC strategies. However, MPC control research is just beginning in developing countries due to the highly uncertain composition of MSW. Given its importance, this article systematically reviews existing MPC research on the MSWI process globally. The main findings include: (1) Through the analysis of the MSWI process, selecting appropriate MV, AV, and CV is an important foundation for achieving its optimized control. (2) Against the backdrop of the rapid development of industrial big data and artificial intelligence, data-driven predictive modeling is the current main trend in MSWI process MPC. (3) The application of meta-heuristic algorithms in the rolling optimization and feedback correction of MSWI process MPC is still rarely reported. As an effective optimization strategy, its application in MPC can be a key research direction in the future.

Author Contributions: Conceptualization, J.T; Methodology, J.T.; Formalanalysis, J.T.; Writing-review & editing, J.T.; Supervision, J.T.; Investigation, H.T.; Resources, H.T.; Writing-original draft, H.T.; Validation, T.W; Data curation, T.W. All authors have read and agreed to the published version of the manuscript.

Funding: This research received no external funding.

Conflicts of Interest: The authors declare that they have no known competing financial interest or personal relationship that could have appeared to influence the work reported in this article.

Abbreviations

| Abbreviations | Detailed Meaning |
|-----------------|------------------|
| MSWI            | Municipal solid waste incineration |
| APC             | Advanced process control |
| MPC             | Model predictive control |
| MSW             | Municipal solid waste |
| WTE             | Waste-to-energy |
| NIMBY           | Not in my backyard |
| EI               | Environmental indicator |
| MV              | Manipulated variables |
| CV              | Controlled variable |
| AV              | Auxiliary variable |
| ACC             | Automatic combustion control |
| AI              | Arificial intelligence |
| WoS             | Web of Science |
| SNCR            | Selective non-catalytic reduction |
| CEMS            | Continuous emission monitoring system |
| FT              | Furnace temperature |
| FGOC            | Flue gas oxygen content |
| SF              | Steam flow |
| DXN             | Dioxin |
| HRGC/HRMS       | High-resolution gas chromatography/high-resolution mass spectrometry |
| MIMO            | Multiple input multiple output |

## Page 28

### Abbreviations

| Abbreviations | Detailed Meaning |
|----------------|------------------|
| ARX            | Auto-regressive with extra inputs |
| NARX           | Nonlinear auto-regressive with extra inputs |
| T-S FNN        | T-S fuzzy neural network |
| PSO            | Particle swarm optimization |
| RF             | Random forest |
| GBDT           | Gradient boosting decision tree |
| LRDT           | Linear regression decision tree |
| HSIC           | Human simulated intelligent control |
| FLC            | Fuzzy logic control |
| TSK            | Takagi-Sugeno-Kang |
| LMPC           | Linear MPC |
| NMPC           | Nonlinear MPC |
| LSTM           | Long short-term memory |
| RWNN           | Random weight neural network |
| GD             | Gradient descent |
| LM             | Levenberg-Marquardt |
| QP             | Quadratic programming |
| SQP            | Sequential quadratic programming |

### References

1. Gómez-Sanabria, A.; Kiesewetter, G.; Klimont, Z.; Schoepp, W.; Haberl, H. Potential for future reductions of global GHG and air pollutants from circular waste management systems. *Nat. Commun.* 2022, 13, 106. [CrossRef] [PubMed]

2. Ali, K.; Kausar, N.; Amir, M. Impact of pollution prevention strategies on environment sustainability: Role of environmental management accounting and environmental proactivity. *Environ. Sci. Pollut. Res.* 2023, 30, 88891-88904. [CrossRef]

3. Prasad, M.N.V. Recovery of resources from biowaste for pollution prevention. In *Environmental Materials and Waste*; Elsevier: Amsterdam, The Netherlands, 2024; pp. 1-34. [CrossRef]

4. Lu, J.S.; Chang, Y.; Poon, C.S.; Lee, D.J. Slow pyrolysis of municipal solid waste (MSW): A review. *Bioresour. Technol.* 2020, 312, 123615. [CrossRef]

5. Tang, J.; Xia, H.; Yu, W.; Qiao, J.F. Research status and prospects of intelligent optimization control for municipal solid waste incineration process. *Acta Autom. Sin.* 2023, 49, 2019-2059. [CrossRef]

6. Song, Y.; Xian, X.; Zhang, C.; Zhu, F.; Yu, B.; Liu, J. Residual municipal solid waste to energy under carbon neutrality: Challenges and perspectives for China. *Resour. Conserv. Recycl.* 2023, 198, 107177. [CrossRef]

7. Liu, J.; Zheng, L. Structure characteristics and development sustainability of municipal solid waste treatment in China. *Ecol. Indic.* 2023, 152, 110391. [CrossRef]

8. Tang, L.; Guo, J.; Wan, R.; Jia, M.; Qu, J.; Li, L.; Bo, X. Air pollutant emissions and reduction potentials from municipal solid waste incineration in China. *Environ. Pollut.* 2023, 319, 121021. [CrossRef] [PubMed]

9. Ding, Y.; Zhao, J.; Liu, J.W.; Zhou, J.; Cheng, L.; Zhao, J.; Shao, Z.; Iris, C.; Pan, B.; Li, X.; et al. A review of China's municipal solid waste (MSW) and comparison with international regions: Management and technologies in treatment and resource utilization. *J. Clean. Prod.* 2021, 293, 126144. [CrossRef]

10. Walser, T.; Limbach, L.K.; Brogioli, R.; Erismann, E.; Flamigni, L.; Hattendorf, B.; Juchli, M.; Krumeich, F.; Ludwig, C.; Prikopsky, K.; et al. Persistence of engineered nanoparticles in a municipal solid-waste incineration plant. *Nat. Nanotechnol.* 2012, 7, 520-524. [CrossRef]

11. Istrate, I.R.; Galvez-Martos, J.L.; Vázquez, D.; Guillén-Gosálbez, G.; Dufour, J. Prospective analysis of the optimal capacity, economics and carbon footprint of energy recovery from municipal solid waste incineration. *Resour. Conserv. Recycl.* 2023, 193, 106943. [CrossRef]

12. Sharma, B.; Goswami, Y.; Sharma, S.; Shekhar, S. Inherent roadmap of conversion of plastic waste into energy and its life cycle assessment: A frontrunner compendium. *Renew. Sustain. Energy Rev.* 2021, 146, 111070. [CrossRef]

13. Fernando, Y.; Tseng, M.L.; Aziz, N.; Ikhsan, R.B.; Wahyuni-TD, I.S. Waste-to-energy supply chain management on circular economy capability: An empirical study. *Sustain. Prod. Consum.* 2022, 31, 26-38. [CrossRef]

14. Bajić, B.Ž.; Dodić, S.N.; Vučurović, D.G.; Dodić, J.M.; Grahovac, J.A. Waste-to-energy status in Serbia. *Renew. Sustain. Energy Rev.* 2015, 50, 1437-1444. [CrossRef]

15. Kalyani, K.A.; Pandey, K.K. Waste to energy status in India: A short review. *Renew. Sustain. Energy Rev.* 2014, 31, 113-120. [CrossRef]

16. Gabrielli, P.; Rosa, L.; Gazzani, M.; Meys, R.; Bardow, A.; Mazzotti, M.; Sansavini, G. Net-zero emissions chemical industry in a world of limited resources. *One Earth* 2023, 6, 682-704. [CrossRef]

17. Cho, B.H.; Nam, B.H.; An, J.; Youn, H. Municipal solid waste incineration (MSWI) ashes as construction materials—A review. *Materials* 2020, 13, 3143. [CrossRef]

## Page 29

18. Liu, J.; Hu, L.; Tang, L.; Ren, J. Utilisation of municipal solid waste incinerator (MSWI) fly ash with metakaolin for preparation of alkali-activated cementitious material. J. Hazard. Mater. 2021, 402, 123451. [CrossRef]
19. Fan, C.; Wang, B.; Qi, Y.; Liu, Z. Characteristics and leaching behavior of MSWI fly ash in novel solidification/stabilization binders. Waste Manag. 2021, 131, 277–285. [CrossRef]
20. Song, L.; Sun, Y.; Song, J.; Feng, Z.; Gao, J.; Yao, Q. From “not in my backyard” to “please in my backyard”: Transforming the local responses toward a waste-to-energy incineration project in China. Sustain. Prod. Consum. 2024, 45, 104–114. [CrossRef]
21. Liang, X.; Kurniawan, T.A.; Goh, H.H.; Zhang, D.; Dai, W.; Liu, H.; Goh, K.C.; Othman, M.H.D. Conversion of landfillded waste-to-electricity (WTE) for energy efficiency improvement in Shenzhen (China): A strategy to contribute to resource recovery of unused methane for generating renewable energy on-site. J. Clean. Prod. 2022, 369, 133078. [CrossRef]
22. Liang, D.; Wang, F.; Lv, G. The resource utilization and environmental assessment of MSWI fly ash with solidification and stabilization: A review. Waste Biomass Valorization 2024, 15, 37–56. [CrossRef]
23. Huang, B.; Gan, M.; Ji, Z.; Fan, X.; Wang, G.; Sun, Z.; Zhao, Q.; Wu, Y.; Lu, S. Co-treating MSWI fly ash in iron ore sintering process: Influence of water-washing and roll forming pretreatment on dioxins emission. Process Saf. Environ. Prot. 2023, 173, 143–153. [CrossRef]
24. Jia, T.; Chen, S.; Teng, L.; Zhang, R.; Yuan, G.; Chen, Y.; Yin, L. Characteristics and mechanism of slagging in a 500 t/d MSW incinerator. J. Energy Inst. 2024, 114, 101585. [CrossRef]
25. Tang, Y.; Chen, D.; Feng, Y.; Hu, Y.; Yin, L.; Qian, K.; Yuan, G.; Zhang, R. MSW pyrolysis volatiles' reforming by incineration fly ash for both pyrolysis products upgrading and fly ash stabilization. Chemosphere 2023, 313, 137536. [CrossRef] [PubMed]
26. Hunsinger, H.; Jay, K.; Vehlow, J. Formation and destruction of PCDD/F inside a grate furnace. Chemosphere 2002, 46, 1263–1272. [CrossRef] [PubMed]
27. Dan, Z.; Che, Y.; Wang, X.; Zhou, P.; Han, Z.; Bu, D.; Lu, X.; Ma, W.; Chen, G. Environmental, economic, and energy analysis of municipal solid waste incineration under anoxic environment in Tibet Plateau. Environ. Res. 2023, 216, 114681. [CrossRef]
28. Oischinger, J.; Kohl, M.; Meiller, M.; Walberer, J.; Daschner, R.; Hornung, A.; Grafmans, F.; Warnecke, R.; Breitenberger, R.; Dannerbeck, F.; et al. Characterization of different solid fuels from waste for an advanced online fuel control system designed for large-scale incineration plants. Waste Manag. Res. 2024, 42, 126–134. [CrossRef]
29. Falconi, F.; Guillard, H.; Capitanenau, S.; Raissi, T. Control strategy for the combustion optimization for waste-to-energy incineration plant. IFAC-PapersOnLine 2020, 53, 13167–13172. [CrossRef]
30. Fan, Y.; Shao, J.; Sun, G.; Shao, X. Proportional-integral-derivative controller design using an advanced levy-flight salp swarm algorithm for hydraulic systems. Energies 2020, 13, 459. [CrossRef]
31. Tong, C.; Yang, X.; Chen, G.; Zhang, Y.; Chen, L.; Zhou, Y.; He, T.; Jin, B. Experimental investigation for the combustion characteristics of blends of three kinds of coal. Fuel 2021, 300, 120937. [CrossRef]
32. Ping, X.; Wang, F.; Wang, H.; Pan, J.; Lu, L.; Qiu, J. High temperature melting of municipal solid waste incineration (MSWI) fly ash and co-disposal technology with blast furnaces. Waste Manag. 2024, 183, 191–198. [CrossRef]
33. Yamada, T.; Asari, M.; Miura, T.; Niijima, T.; Yano, J.; Sakai, S.I. Municipal solid waste composition and food loss reduction in Kyoto City. J. Mater. Cycles Waste Manag. 2017, 19, 1351–1360. [CrossRef]
34. Nemitallah, M.A.; Nabhan, M.A.; Alowaifeer, M.; Haeruman, A.; Alzahrani, F.; Habib, M.A.; Elshafei, M.; Abouheaf, M.I.; Aliyu, M.; Alfarraj, M. Artificial intelligence for control and optimization of boilers' performance and emissions: A review. J. Clean. Prod. 2023, 417, 138109. [CrossRef]
35. Piltz, G.; Annema, J.A.; Pesch, U. Experts' perspectives on the sustainability and risks of freely applicable MSWI bottom ash: A Q-methodology study in the Netherlands. Environ. Dev. Sustain. 2023, 25, 1–25. [CrossRef]
36. Gui, W.; Yue, W.; Xie, Y.; Zhang, H.; Yang, C. A review of intelligent optimal manufacturing for aluminum reduction production. Acta Autom. Sin. 2018, 44, 1957–1970. [CrossRef]
37. Jan, Z.; Ahamed, F.; Mayer, W.; Patel, N.; Grossmann, G.; Stumptner, M.; Kuusk, A. Artificial intelligence for industry 4.0: Systematic review of applications, challenges, and opportunities. Expert Syst. Appl. 2023, 216, 119456. [CrossRef]
38. Seraj, S.; Nikravan, M.; Ramezanianpour, A.A.; Zendehdel, P.; Student, P. Evaluation of the application of municipal solid waste incinerator (MSWI) ash in civil engineering using a sustainability approach. Detritus 2020, 9, 113–124. [CrossRef]
39. Marques, F.H.; Alvarez, L.A. Advanced process control system with MPC as a new approach for layer of protection analysis. J. Loss Prev. Process Ind. 2023, 83, 104993. [CrossRef]
40. Skogestad, S. Advanced control using decomposition and simple elements. Annu. Rev. Control 2023, 56, 100903. [CrossRef]
41. Shengli, D.U.; Qingda, Z.; Boqi, C.A.; Junfei, Q. A review of model predictive control for urban wastewater treatment process. Inf. Control 2022, 51, 41–53. [CrossRef]
42. Wang, Y.J.; Huang, J.Q.; Zhou, W.X.; Lu, F.; Xu, W.H. Neural network-based model predictive control with fuzzy-SQP optimization for direct thrust control of turbofan engine. Chin. J. Aeronaut. 2022, 35, 59–71. [CrossRef]
43. Schwedersky, B.B.; Flesch, R.C.; Rovea, S.B. Echo state networks for online, multi-step MPC relevant identification. Eng. Appl. Artif. Intell. 2022, 108, 104596. [CrossRef]
44. Ding, H.; Tang, J.; Qiao, J. Control methods of municipal solid wastes incineration process: A survey. In Proceedings of the 2021 40th Chinese Control Conference (CCC), Shanghai, China, 26–28 July 2021; IEEE: New York, NY, USA, 2021; pp. 662–667. [CrossRef]

## Page 30

45. Tang, J.; Wang, T.; Xia, H.; Cui, C. An Overview of Artificial Intelligence Application for Optimal Control of Municipal Solid Waste Incineration Process. *Sustainability* 2024, 16, 2042. [CrossRef]  
46. Khan, S.; Anjum, R.; Raza, S.T.; Bazai, N.A.; Ihtisham, M. Technologies for municipal solid waste management: Current status, challenges, and future perspectives. *Chemosphere* 2022, 288, 132403. [CrossRef]  
47. Ilic, O.; Bermel, P.; Chen, G.; Joannopoulos, J.D.; Celanovic, I.; Soljačić, M. Tailoring high-temperature radiation and the resurrection of the incandescent source. *Nat. Nanotechnol.* 2016, 11, 320–324. [CrossRef]  
48. Kong, B.; Wang, E.; Li, Z. The effect of high temperature environment on rock properties—An example of electromagnetic radiation characterization. *Environ. Sci. Pollut. Res.* 2018, 25, 29104–29114. [CrossRef]  
49. Margallo, M.; Aldaco, R.; Irabien, A. A case study for environmental impact assessment in the process industry: Municipal Solid Waste Incineration (MSWI). *Chem. Eng. 2014*, 39, 613–618. [CrossRef]  
50. Xin, M.; Sun, Y.; Li, W.; Yin, J.; Wu, Y.; Long, Y.; Bian, R.; Wang, Y.-N.; Wang, H.; Yang, Y.; et al. Exposure levels of PCDD/Fs from co-landfill scenario with MSW and stabilized fly ash during hydrolysis-adiogenesis. *J. Clean. Prod.* 2023, 394, 136343. [CrossRef]  
51. Liu, J.; Xie, G.; Wang, Z.; Zeng, C.; Fan, X.; Li, Z.; Ren, J.; Xing, F.; Zhang, W. Manufacture of alkali-activated cementitious materials using municipal solid waste incineration (MSWI) ash: Immobilization of heavy metals in MSWI fly ash by MSWI bottom ash. *Constr. Build. Mater.* 2023, 392, 131848. [CrossRef]  
52. Fan, C.; Wang, B.; Ai, H.; Qi, Y.; Liu, Z. A comparative study on solidification/stabilization characteristics of coal fly ash-based geopolymer and Portland cement on heavy metals in MSWI fly ash. *J. Clean. Prod.* 2021, 319, 128790. [CrossRef]  
53. Lan, T.; Meng, Y.; Ju, T.; Chen, Z.; Du, Y.; Deng, Y.; Song, M.; Han, S.; Jiang, J. Synthesis and application of geopolymers from municipal waste incineration fly ash (MSWI FA) as raw ingredient-A review. *Resour. Conserv. Recycl.* 2022, 182, 106308. [CrossRef]  
54. Srivastava, V.K.; Syal, P. Implementation of RAM feeder cycles and their steps logic in waste to energy plant. In *Intelligent Systems and Smart Infrastructure*; CRC Press: Boca Raton, FL, USA, 2023; pp. 490–499.  
55. Ram, C.; Kumar, A.; Rani, P. Municipal solid waste management: A review of waste to energy (WtE) approaches. *Bioresources* 2021, 16, 4275. [CrossRef]  
56. Zhang, Q.; Cao, J.; Wu, Y.; Zhao, J.; Guo, W.; Huang, W.; Feng, Q.; Fang, F.; Aleem, M.; Luo, J. Shifts of microbial community and metabolic function during food wastes and waste activated sludge co-fermentation in semi-continuous-flow reactors: Effects of fermentation substrate and zero-valent iron. *Bioresour. Technol.* 2020, 313, 123686. [CrossRef]  
57. Magnanelli, E.; Tranás, O.L.; Carlsson, P.; Mosby, J.; Becián, M. Dynamic modeling of municipal solid waste incineration. *Energy* 2020, 209, 118426. [CrossRef]  
58. Liu, J.; Goel, A.; Kua, H.W.; Wang, C.H.; Peng, Y.H. Evaluating the urban metabolism sustainability of municipal solid waste management system: An extended exergy accounting and indexing perspective. *Appl. Energy* 2021, 300, 117254. [CrossRef]  
59. Qi, W.; Geng, C.; Zhu, F.; Zhang, C.; Du, B.; Ji, Y.; Wang, F.; Zhang, S.; Liu, J. Complementary vitrification of municipal solid waste incineration fly ash from grate furnaces and fluidised bed incinerators via a co-reduction process. *Waste Manag.* 2024, 184, 92–100. [CrossRef] [PubMed]  
60. Hu, F.; Li, P.; Cheng, P.; Liu, Y.; Shi, G.; Gao, Y.; Liu, Z. A pilot-scale experimental study on MILD combustion of sawdust and residual char solid waste blend using low-temperature preheating air. *Fuel* 2023, 342, 127768. [CrossRef]  
61. Jiang, P.; Parvez, A.M.; Meng, Y.; Dong, X.; Xu, M.; Luo, X.; Shi, K.; Wu, T. Novel two-stage fluidized bed-plasma gasification integrated with SOFC and chemical looping combustion for the high efficiency power generation from MSW: A thermodynamic investigation. *Energy Convers. Manag.* 2021, 236, 114066. [CrossRef]  
62. Zhang, M.; Wei, J.; Li, H.; Chen, Y.; Liu, J. Comparing and optimizing municipal solid waste (MSW) management focused on air pollution reduction from MSW incineration in China. *Sci. Total Environ.* 2024, 907, 167952. [CrossRef]  
63. Zhao, Y.; Feng, J.; Chen, Y.; Fan, H.; Bai, W. Thermal process and NO emission reduction characteristics of a new-type coke oven regenerator coupled with SNCR process. *Fuel* 2021, 305, 121510. [CrossRef]  
64. Sorrentino, G.P.; Zanoletti, A.; Ducoli, S.; Zacco, A.; Iora, P.; Invernizzi, C.M.; Di Marcoberardino, G.; Depero, L.E.; Bontempi, E. Accelerated and natural carbonation of a municipal solid waste incineration (MSWI) fly ash mixture: Basic strategies for higher carbon dioxide sequestration and reliable mass quantification. *Environ. Res.* 2023, 217, 114805. [CrossRef] [PubMed]  
65. Hu, D.; Wang, Y.; Li, J.; Wang, J.; Yang, Q. Energy saving control of waste heat utilization subsystem for fuel cell vehicle. *IEEE Trans. Transp. Electrif.* 2023, 10, 3192–3205. [CrossRef]  
66. Zoghi, M.; Habibi, H.; Choubari, A.Y.; Ehyaei, M.A. Exergoeconomic and environmental analyses of a novel multi-generation system including five subsystems for efficient waste heat recovery of a regenerative gas turbine cycle with hybridization of solar power tower and biomass gasifier. *Energy Convers. Manag.* 2021, 228, 113702. [CrossRef]  
67. Patel, P.; Vaezi, M.; Billal, M.M.; Kumar, A. Development of data-intensive techno-economic models for the assessment of a biomass, waste heat, and MSW integrated waste-to-electricity facility. *Resour. Conserv. Recycl. Adv.* 2023, 20, 200188. [CrossRef]  
68. Malik, S.; Verma, S.; Gupta, A.; Sharma, G.; Singla, S. Performability evaluation, validation and optimization for the steam generation system of a coal-fired thermal power plant. *MethodsX* 2022, 9, 101852. [CrossRef]  
69. Wang, B.; Gupta, R.; Bei, L.; Wan, Q.; Sun, L. A review on gasification of municipal solid waste (MSW): Syngas production, tar formation, mineral transformation and industrial challenges. *Int. J. Hydrogen Energy* 2023, 48, 26676–26706. [CrossRef]  
70. Lu, M.; Ge, W.; Xia, Y.; Sun, C.; Lin, X.; Tsang, D.C.; Ling, T.-C.; Hu, Y.; Wang, L.; Yan, J. Upcycling MSWI fly ash into green binders via flue gas-enhanced wet carbonation. *J. Clean. Prod.* 2024, 440, 141013. [CrossRef]

## Page 31

71. Cai, P.T.; Chen, T.; Chen, B.; Wang, Y.C.; Ma, Z.Y.; Yan, J.H. The impact of pollutant emissions from co-incineration of industrial waste in municipal solid waste incinerators. Fuel 2023, 352, 129027. [CrossRef]  
72. Sun, W.; Shao, Y.; Zhao, L.; Wang, Q. Co-removal of CO₂ and particulate matter from industrial flue gas by connecting an ammonia scrubber and a granular bed filter. J. Clean. Prod. 2020, 257, 120511. [CrossRef]  
73. Chai, T.Y. Challenges of optimal control for plant-wide production processes in terms of control and optimization theories. Acta Autom. Sin. 2009, 35, 641–649. [CrossRef]  
74. Leskens, M.; Van't Veen, P.P.; Van Kessel, L.B.M.; Bosgra, O.H.; Van den Hof, P.M.J. Improved economic operation of mswc plants with a new model based pid control strategy. IFAC Proc. Vol. 2010, 43, 655–660. [CrossRef]  
75. Hershkowitz, A.; Salerni, E. Municipal solid waste incineration in Japan. Environ. Impact Assess. Rev. 1989, 9, 257–278. [CrossRef]  
76. Tian-You, C. Development directions of automation science and technology. Acta Autom. Sin. 2018, 44, 1923–1930. [CrossRef]  
77. Falandysz, J.; Nose, K.; Ishikawa, Y.; Lukaszewicz, E.; Yamashita, N.; Noma, Y. HRGC/HRMS analysis of chloronaphthalenes in several batches of Halowax 1000, 1001, 1013, 1014 and 1099. J. Environ. Sci. Health Part A 2006, 41, 2237–2255. [CrossRef]  
[PubMed]  
78. El Asri, R.; Baxter, D. Process control in municipal solid waste incinerators: Survey and assessment. Waste Manag. Res. 2004, 22, 177–185. [CrossRef]  
79. Zhu, L.; Ji, J.; Liu, J.; Mine, S.; Matsuoka, M.; Zhang, J.; Xing, M. Designing 3D-MoS2 sponge as excellent cocatalysts in advanced oxidation processes for pollutant control. Angew. Chem. 2020, 132, 14072–14080. [CrossRef]  
80. Hassan, S.I.; Alam, M.M.; Illahi, U.; Al Ghamdi, M.A.; Almotiri, S.H.; Su'ud, M.M. A systematic review on monitoring and advanced control strategies in smart agriculture. IEEE Access 2021, 9, 32517–32548. [CrossRef]  
81. Nian, R.; Liu, J.; Huang, B. A review on reinforcement learning: Introduction and applications in industrial process control. Comput. Chem. Eng. 2020, 139, 106886. [CrossRef]  
82. Yao, Y.; Shekhar, D.K. State of the art review on model predictive control (MPC) in Heating Ventilation and Air-conditioning (HVAC) field. Build. Environ. 2021, 200, 107952. [CrossRef]  
83. Arroyo, J.; Manna, C.; Spiessens, F.; Helsen, L. Reinforced model predictive control (RL-MPC) for building energy management. Appl. Energy 2022, 309, 118346. [CrossRef]  
84. Ramasamy, V.; Kannan, R.; Muralidharan, G.; Sidharthan, R.K.; Veerasamy, G.; Venkatesh, S.; Amirtharajan, R. A comprehensive review on Advanced Process Control of cement kiln process with the focus on MPC tuning strategies. J. Process Control 2023, 121, 85–102. [CrossRef]  
85. Tamashiro, K.; Omine, E.; Krishnan, N.; Mikhaylov, A.; Hemeida, A.M.; Senjyu, T. Optimal components capacity based multi-objective optimization and optimal scheduling based MPC-optimization algorithm in smart apartment buildings. Energy Build. 2023, 278, 112616. [CrossRef]  
86. Zhang, J.; Li, Q.; Chen, D. Integrated adaptive cruise control with weight coefficient self-tuning strategy. Appl. Sci. 2018, 8, 978. [CrossRef]  
87. Moharana, P.K.; Guruprasath, M.; Ramkumar, K.; Gomathi, V.; Balasubramanian, G. A comparison study on residuals and estimated residuals in Spyrometer of a cement rotary kiln using Kalman Filter Estimation. In Proceedings of the 2015 International Conference on Smart Technologies and Management for Computing, Communication, Controls, Energy and Materials (ICSTM), Chennai, India, 6–8 May 2015; IEEE: New York, NY, USA, 2015; pp. 650–658.  
88. Schwenzer, M.; Ay, M.; Bergs, T.; Abel, D. Review on model predictive control: An engineering perspective. Int. J. Adv. Manuf. Technol. 2021, 117, 1327–1349. [CrossRef]  
89. Ryu, C.; Shin, D.; Choi, S. Effect of fuel layer mixing in waste bed combustion. Adv. Environ. Res. 2001, 5, 259–267. [CrossRef]  
90. Wurzenberger, J.C.; Wallner, S.; Raupenstrauch, H.; Khinast, J.G. Thermal conversion of biomass: Comprehensive reactor and particle modeling. AIChE J. 2002, 48, 2398–2411. [CrossRef]  
91. Di Blasi, C. Modeling and simulation of combustion processes of charring and non-charring solid fuels. Prog. Energy Combust. Sci. 1993, 19, 71–104. [CrossRef]  
92. Bardi, S.; Astolfi, A. Modeling and control of a waste-to-energy plant [applications of control]. IEEE Control Syst. Mag. 2010, 30, 27–37.  
93. Sun, B.; Zhang, B.; Yang, C.H.; Gui, W.H. Discussion on modeling and optimal control of nonferrous metallurgical purification process. Acta Autom. Sin 2017, 43, 880–892.  
94. Van Kessel, L.B.M.; Leskens, M.; Brem, G. On-line calorific value sensor and validation of dynamic models applied to municipal solid waste combustion. Process Saf. Environ. Prot. 2002, 80, 245–255. [CrossRef]  
95. Leskens, M.; Van Kessel, L.B.M.; Van den Hof, P.M.J. MIMO closed-loop identification of an MSW incinerator. Control Eng. Pract. 2002, 10, 315–326. [CrossRef]  
96. di Capaci, R.B.; Pannocchia, G.; Dal Pozzo, A.; Antonioni, G.; Cozzani, V. Data-driven models for advanced control of acid gas treatment in waste-to-energy plants. IFAC-PapersOnLine 2022, 55, 869–874. [CrossRef]  
97. Leskens, M.; van Kessel, L.; Bosgra, O.H. Model predictive control as a tool for improving the process operation of MSW combustion plants. Waste Manag. 2005, 25, 788–798. [CrossRef] [PubMed]  
98. Qin, Y.F.; Bai, Y.; Shen, Z.L.; Zhang, K.M. Design of combustion control system for urban waste-to-energy incineration plants. In Proceedings of the 2008 International Conference on Intelligent Computing Technology and Automation (ICICTA), Changsha, China, 20–22 October 2008; pp. 341–344. [CrossRef]

## Page 32

99. Cho, J.; Kim, Y.; Song, J.; Lee, T.K.; Song, H.H. Design of dynamic plant model and model-based controller for a heat recovery system with a swirling flow incinerator. Energy 2018, 147, 1016–1029. [CrossRef]
100. Wang, T.; Tang, J.; Xia, H. Key controlled variable model of MSWI process based on ensembled decision tree algorithm. In Proceedings of the 2021 China Automation Congress (CAC), Beijing, China, 22–24 October 2021; IEEE: New York, NY, USA, 2021; pp. 5038–5043.
101. Chen, J.; Tang, J.; Xia, H.; Wang, D.; Wang, T.; Xu, W. Cascade transfer function models of MSWI process based on weight adaptive particle swarm optimization. In Proceedings of the 2021 China Automation Congress (CAC), Beijing, China, 22–24 October 2021; IEEE: New York, NY, USA, 2021; pp. 5553–5558.
102. Wang, T.; Tang, J.; Xia, H.; Qiao, J. Hardware-in-the-loop simulation platform of loop control for municipal solid waste incineration process. J. Syst. Simul. 2023, 35, 241–253. [CrossRef]
103. Xia, H.; Tang, J.; Wang, T.; Tian, H.; Cui, C.; Xu, W. Interpretable controlled object model of furnace temperature for MSWI process based on a novel linear regression decision tree. In Proceedings of the 2023 35th Chinese Control and Decision Conference (CCDC), Yichang, China, 20–22 May 2023; IEEE: New York, NY, USA, 2023; pp. 325–330. [CrossRef]
104. Wang, T.; Tang, J.; Xia, H. Multiple Input Multiple Output Control Method Based on Single Neuron Adaptive PID for Municipal Solid Waste Incineration Process. In Proceedings of the 2023 35th Chinese Control and Decision Conference (CCDC), Yichang, China, 20–22 May 2023; IEEE: New York, NY, USA, 2023; pp. 331–336. [CrossRef]
105. Ding, H.; Tang, J.; Qiao, J. Dynamic modeling of multi-input and multi-output controlled object for municipal solid waste incineration process. Appl. Energy 2023, 339, 120982. [CrossRef]
106. He, H.J.; Meng, X.; Tang, J.; Qiao, J. Research on Modeling and Control of Furnace Temperature for Municipal Solid Waste Incineration Process. Control Eng. 2023, 30, 1852–1862. (In Chinese) [CrossRef]
107. Wang, T.Z.; Tang, J.; Xia, H.; Qiao, J.F. Data driven modeling of mswi whole process based on XGBoost serial and parallel ensemble. Comput. Integr. Manuf. Syst. 2024, 29, 1–20. (In Chinese)
108. Wu, X.; Wang, M.; Liao, P.; Shen, J.; Li, Y. Solvent-based post-combustion CO₂ capture for power plants: A critical review and perspective on dynamic modelling, system identification, process control and flexible operation. Appl. Energy 2020, 257, 113941. [CrossRef]
109. Aliramezani, M.; Koch, C.R.; Shahbakhti, M. Modeling, diagnostics, optimization, and control of internal combustion engines via modern machine learning techniques: A review and future directions. Prog. Energy Combust. Sci. 2022, 88, 100967. [CrossRef]
110. Fezzani, D.; Piquet, H.; Foch, H. Expert system for the CAD in power electronics-application to UPS. IEEE Trans. Power Electron. 1997, 12, 578–586. [CrossRef]
111. Wu, B.P. The application of expert systems to process control. JOM 1991, 43, 13–16. [CrossRef]
112. Yaghmai, N.S.; Maxin, J.A. Expert systems: A tutorial. J. Am. Soc. Inf. Sci. 1984, 35, 297–305. [CrossRef]
113. Partridge, D. The scope and limitations of first generation expert systems. Future Gener. Comput. Syst. 1987, 3, 1–10. [CrossRef]
114. Chen, J.; Sun, D.; Zhao, M.; Li, Y.; Liu, Z. A new lane keeping method based on human-simulated intelligent control. IEEE Trans. Intell. Transp. Syst. 2021, 23, 7058–7069. [CrossRef]
115. Zhu, H.H.; Chen, D. Research of Humanoid Intelligent Control System Based on Knowledge Driving. In Proceedings of the 2006 1ST IEEE Conference on Industrial Electronics and Applications, Singapore, 24–26 May 2006; IEEE: New York, NY, USA, 2006; pp. 1–4.
116. Li, H.J. Application research on intelligent control strategy for municipal solid waste incineration. J. Chongqing Univ. Technol. Nat. Sci. 2019, 33, 64–68. (In Chinese)
117. Ju, Y. Intelligent Optimization Control Strategy for Secondary Pollution of Flue Gas in Municipal Solid Waste Incineration. Wirel. Commun. Mob. Comput. 2022, 2022, 6125760. [CrossRef]
118. Ni, Y.M.; Li, L. Garbage incineration and intelligent fusion strategy of secondary pollution control. Adv. Mater. Res. 2014, 853, 323–328. [CrossRef]
119. Xiao, Q.; Xu, H. Algorithm for human-simulated intelligent temperature control of incinerator combustion process of urban household garbage. CAAI Trans. Intell. Syst. 2015, 10, 881–885. (In Chinese)
120. Wu, Q. Application study of PSO improving based intelligent algorithm in incineration pollution control. J. Chongqing Univ. Technol. Nat. Sci. 2018, 12, 133–138. (In Chinese)
121. Kawamura, K.; Gordon, S.M.; Ratanaswad, P.; Erdemir, E.; Hall, J.F. Implementation of cognitive control for a humanoid robot. Int. J. Humanoid Robot. 2008, 5, 547–586. [CrossRef]
122. Kumar, P.; Nagapushpa, K.; Raj, V.; Kumar, V.; Kumaraswamy, R. Multi-functional intelligent humanoid using speech processing. In Proceedings of the 2017 International Conference on Communication and Signal Processing (ICCSP), Tamilnadu, India, 6–8 April 2017; IEEE: New York, NY, USA, 2017; pp. 0244–0248.
123. Sharma, S.; Obaid, A.J. Mathematical modelling, analysis and design of fuzzy logic controller for the control of ventilation systems using MATLAB fuzzy logic toolbox. J. Interdiscip. Math. 2020, 23, 843–849. [CrossRef]
124. Gopi, B.; Ramesh, G.; Logeshwaran, J. The fuzzy logical controller based energy storage and conservation model to achieve maximum energy efficiency in modern 5g communication. ICTACT J. Commun. Technol. 2022, 13, 2774–2779.
125. Chen, C.T.; Peng, S.T. Intelligent process control using neural fuzzy techniques. J. Process Control 1999, 9, 493–503. [CrossRef]

## Page 33

126. Davis, A.J.; Salameh, Z.M. Fuzzy logic modeling of a grid-connected wind/photovoltaic system with battery storage. In Proceedings of the 2004 Large Engineering Systems Conference on Power Engineering (IEEE Cat. No. 04EX819), Halifax, NS, Canada, 28–30 July 2004; IEEE: New York, NY, USA, 2004; pp. 129–135. [CrossRef]  
127. Sellitto, M.A.; Balugani, E.; Gamberini, R.; Rimini, B. A fuzzy logic control application to the cement industry. IFAC-PapersOnLine 2018, 51, 1542–1547. [CrossRef]  
128. Nguyen, A.T.; Taniguchi, T.; Eciolaza, L.; Campos, V.; Palhares, R.; Sugeno, M. Fuzzy control systems: Past, present and future. IEEE Comput. Intell. Mag. 2019, 14, 56–68. [CrossRef]  
129. Wu, D.R.; Zeng, Z.G.; Mo, H.; Wang, F.Y. Interval type-2 fuzzy sets and systems: Overview and outlook. ACTA Autom. Sin. 2020, 46, 1539–1556. [CrossRef]  
130. Tavoozi, J.; Mohammadzadeh, A.; Jermsittiparsert, K. A review on type-2 fuzzy neural networks for system identification. Soft Comput. 2021, 25, 7197–7212. [CrossRef]  
131. Takagi, T.; Sugeno, M. Fuzzy identification of systems and its applications to modeling and control. IEEE Trans. Syst. Man Cybern. 1985, 1, 116–132. [CrossRef]  
132. Tian, Y.; Chu, Z.; Ma, G. Fuzzy logic control theory in clinical anesthesia. Expert Syst. 2022, 39, e12761. [CrossRef]  
133. Wu, D.; Mendel, J.M. Recommendations on designing practical interval type-2 fuzzy systems. Eng. Appl. Artif. Intell. 2019, 85, 182–193. [CrossRef]  
134. Wu, D. Twelve considerations in choosing between Gaussian and trapezoidal membership functions in interval type-2 fuzzy logic controllers. In Proceedings of the 2012 IEEE International Conference on Fuzzy Systems, Brisbane, Australia, 10–15 June 2012; IEEE: New York, NY, USA, 2012; pp. 1–8.  
135. Qian, D.Q.; Sun, Z.F. An intelligent control system for waste incineration. Inf. Control 1993, 22, 374–377. (In Chinese)  
136. Shen, K.; Lu, J.; Chang, P.; Li, Z.; Liu, G. Application of adaptive fuzzy control method in combustion Temperature Process Control System of Incinerator. Power Eng. 2004, 2004, 366–369. (In Chinese)  
137. Shen, K.; Lu, J.; Li, Z.; Liu, G. An adaptive fuzzy approach for the incineration temperature control process. Fuel 2005, 84, 1144–1150. [CrossRef]  
138. Chang, P.; Lu, J.D.; Shen, K.; Li, Z.H. Research on the adaptive control method of furnace temperature weighted factor for waste incineration boilers. Boil. Technol. 2004, 35, 77–81. (In Chinese)  
139. Cervantes, J.; Yu, W.; Salazar, S.; Chairez, I. Time-varying output-based Takagi–Sugeno fuzzy controller of uncertain nonlinear systems. Int. J. Syst. Sci. 2020, 51, 1495–1510. [CrossRef]  
140. Han, H.; Sun, C.; Wu, X.; Yang, H.; Qiao, J. Training fuzzy neural network via multiobjective optimization for nonlinear systems identification. IEEE Trans. Fuzzy Syst. 2021, 30, 3574–3588. [CrossRef]  
141. Usuga Cadavid, J.P.; Lamouri, S.; Grabot, B.; Pellerin, R.; Fortin, A. Machine learning applied in production planning and control: A state-of-the-art in the era of industry 4.0. J. Intell. Manuf. 2020, 31, 1531–1558. [CrossRef]  
142. Norouzi, A.; Heidarifar, H.; Borhan, H.; Shahbakhti, M.; Koch, C.R. Integrating machine learning and model predictive control for automotive applications: A review and future directions. Eng. Appl. Artif. Intell. 2023, 120, 105878. [CrossRef]  
143. Yang, S.; Wan, M.P.; Chen, W.; Ng, B.F.; Dubey, S. Model predictive control with adaptive machine-learning-based model for building energy efficiency and comfort optimization. Appl. Energy 2020, 271, 115147. [CrossRef]  
144. Liu, Q.; Li, D.; Ge, S.S.; Ji, R.; Ouyang, Z.; Tee, K.P. Adaptive bias RBF neural network control for a robotic manipulator. Neurocomputing 2021, 447, 213–223. [CrossRef]  
145. Liu, Y.J.; Zhao, W.; Liu, L.; Li, D.; Tong, S.; Chen, C.P. Adaptive neural network control for a class of nonlinear systems with function constraints on states. IEEE Trans. Neural Netw. Learn. Syst. 2021, 34, 2732–2741. [CrossRef] [PubMed]  
146. You, M. Application of BP Neural Network in Acid Gas Emission Control of Waste Incineration Power Plant. Autom. Appl. 2024, 65, 35–37. (In Chinese) [CrossRef]  
147. Luo, D.B.; Yang, C.H.; Zhou, D.; Ma, W.Q. Research on improved BP neural network PID control for waste incineration based on particle swarm optimization. Electron. Mak. 2023, 31, 114–117. (In Chinese)  
148. Liang, Y.; Li, S.; Yan, C.; Li, M.; Jiang, C. Explaining the black-box model: A survey of local interpretation methods for deep neural networks. Neurocomputing 2021, 419, 168–182. [CrossRef]  
149. Buhrmester, V.; Münch, D.; Arens, M. Analysis of explainers of black box deep neural networks for computer vision: A survey. Mach. Learn. Knowl. Extr. 2021, 3, 966–989. [CrossRef]  
150. Lee, S.C.; Lee, E.T. Fuzzy neural networks. Math. Biosci. 1975, 23, 151–177. [CrossRef]  
151. Dote, Y. Fuzzy and neural network controller. In Proceedings of the IECON’90: 16th Annual Conference of IEEE Industrial Electronics Society, Pacific Grove, CA, USA, 27–30 November 1990; pp. 1314–1343.  
152. Yao, Q. Adaptive fuzzy neural network control for a space manipulator in the presence of output constraints and input nonlinearities. Adv. Space Res. 2021, 67, 1830–1843. [CrossRef]  
153. Fei, J.; Chen, Y.; Liu, L.; Fang, Y. Fuzzy multiple hidden layer recurrent neural control of nonlinear system using terminal sliding-mode controller. IEEE Trans. Cybern. 2021, 52, 9519–9534. [CrossRef]  
154. Berenji, H.R. A reinforcement learning—Based architecture for fuzzy logic control. Int. J. Approx. Reason. 1992, 6, 267–292. [CrossRef]

## Page 34

155. Tian, H.; Tang, J.; Xia, H.; Wang, T.; Cui, C.; Pan, X. Furnace Temperature Control based on Adaptive TS-FNN for Municipal Solid Waste Incineration Process. In Proceedings of the 2023 35th Chinese Control and Decision Conference (CCDC), Yichang, China, 20–22 May 2023; IEEE: New York, NY, USA, 2023; pp. 360–365. [CrossRef]  
156. He, H.; Meng, X.; Tang, J.; Qiao, J. Event-triggered-based self-organizing fuzzy neural network control for the municipal solid waste incineration process. Sci. China Technol. Sci. 2023, 66, 1096–1109. [CrossRef]  
157. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Event-triggered online learning fuzzy-neural robust control for furnace temperature in municipal solid waste incineration process. IEEE Trans. Autom. Sci. Eng. 2023, 21, 1201–1213. [CrossRef]  
158. Tang, J.; Tian, H.; Xia, H.; Qiao, J.F. Interval Type-II FNN-based furnace temperature control for municipal solid waste incineration (MSWI) process. J. Beijing Univ. Technol. 2023, 51, 1–11. (In Chinese)  
159. Ding, H.; Tang, J.; Qiao, J. Data-driven modeling and self-organizing control of municipal solid waste incineration process. Acta Autom. Sin. 2023, 49, 550–566. [CrossRef]  
160. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Event-triggered fuzzy neural multivariable control for a municipal solid waste incineration process. Sci. China Technol. Sci. 2023, 66, 3115–3128. [CrossRef]  
161. Ding, H.; Qiao, J.; Huang, W.; Yu, T. Cooperative Event-Triggered Fuzzy-Neural Multivariable Control with Multi-Task Learning for Municipal Solid Waste Incineration Process. IEEE Trans. Ind. Inform. 2023, 20, 765–774. [CrossRef]  
162. Borase, R.P.; Maghade, D.K.; Sondkar, S.Y.; Pawar, S.N. A review of PID control, tuning methods and applications. Int. J. Dyn. Control 2021, 9, 818–827. [CrossRef]  
163. Liu, N.; Chai, T.Y. An optimal tuning method of PID controller parameters. Acta Autom. Sin-ica 2023, 49, 2272–2285. [CrossRef]  
164. Chai, T.Y.; Zhou, Z.; Zheng, R.; Liu, N.; Jia, Y. PID tuning intelligent system based on end-edge-cloud collaboration. ACTA Autom. Sin. 2023, 49, 514–526. [CrossRef]  
165. El-Gendy, E.M.; Saafan, M.M.; Elksas, M.S.; Saraya, S.F.; Areed, F.F. Applying hybrid genetic-PSO technique for tuning an adaptive PID controller used in a chemical process. Soft Comput. 2020, 24, 3455–3474. [CrossRef]  
166. Somefun, O.A.; Akingbade, K.; Dahunsi, F. The dilemma of PID tuning. Annu. Rev. Control 2021, 52, 65–74. [CrossRef]  
167. He, H.J.; Meng, X.; Tang, J.; Qiao, J.F. ET-RBF-PID-based control method for furnace temperature of municipal waste incineration process. Control Theory Appl. 2022, 39, 2262–2273.  
168. Dai, S.; Zhang, W.; Zhang, X.H. Fuzzy control and simulation of waste incineration furnace combustion system. Sci. Technol. Innov. 2019, 22, 21–22. (In Chinese)  
169. Ding, H.; Tang, J.; Qiao, J. MIMO modeling and multi-loop control based on neural network for municipal solid waste incineration. Control Eng. Pract. 2022, 127, 105280. [CrossRef]  
170. Zeng, J.S.; Gao, C.H.; Su, H.Y. Data-driven predictive control for blast furnace ironmaking process. Comput. Chem. Eng. 2010, 34, 1854–1862. [CrossRef]  
171. Han, H.G.; Zhang, L.; Qiao, J.F. Data-based predictive control for wastewater treatment process. IEEE Access 2017, 6, 1498–1512. [CrossRef]  
172. Han, H.; Liu, Z.; Hou, Y.; Qiao, J. Data-driven multiobjective predictive control for wastewater treatment process. IEEE Trans. Ind. Inform. 2019, 16, 2767–2775. [CrossRef]  
173. Li, M.; Zhou, P.; Wang, L.; Yuan, Y. Data-driven multiobjective predictive optimal control of refining process with non-Gaussian stochastic distribution dynamics. IEEE Trans. Ind. Inform. 2021, 17, 7269–7278. [CrossRef]  
174. Haverbeke, N.; Van Herpe, T.; Diehl, M.; Van den Berghe, G.; De Moor, B. Nonlinear model predictive control with moving horizon state and disturbance estimation-application to the normalization of blood glucose in the critically ill. IFAC Proc. Vol. 2008, 41, 9069–9074. [CrossRef]  
175. Leskens, M.; van der Linden, R.J.P.; van Kessel, R.L.; Bosgra, O.H.; Van den Hof, P.M.J. Nonlinear model predictive control of municipal solid waste combustion plants. In Proceedings of the International Workshopon Assessment & Future Directions of NMPC, Pavia, Italy, 5–9 September 2008.  
176. Piga, D.; Forgione, M.; Formentin, S.; Bemporad, A. Performance-oriented model learning for data-driven MPC design. IEEE Control Syst. Lett. 2019, 3, 577–582. [CrossRef]  
177. Yu, K.; Zhuo, F.; Wang, F.; Jiang, X.; Gou, Y. MPC-based startup current shaping strategy with state-space model of DAB in DC distribution system. IEEE J. Emerg. Sel. Top. Power Electron. 2021, 10, 4073–4089. [CrossRef]  
178. Lawryńczuk, M. MPC Algorithms Using State-Space Wiener Models. In Nonlinear Predictive Control Using Wiener Models: Computationally Efficient Approaches for Polynomial and Neural Structures; Springer: Berlin/Heidelberg, Germany, 2022; pp. 285–308.  
179. Zhang, J.; Zhou, Y.; Li, Y.; Hou, G.; Fang, F. Generalized predictive control applied in waste heat recovery power plants. Appl. Energy 2013, 102, 320–326. [CrossRef]  
180. Zimmerman, N.; Kyprianidis, K.; Lindberg, C.F. Waste fuel combustion: Dynamic modeling and control. Processes 2018, 6, 222. [CrossRef]  
181. Meng, X.; Peng, Y.H.; Sun, Z.J.; Qiao, J.F. Model predictive control of furnace temperature in the incineration process of urban solid waste. In Proceedings of the 34th Chinese Conference on Process Control 2023, Hefei, China, 15–17 August 2022; pp. 1–11. (In Chinese).  
182. di Capaci, R.B.; Vaccari, M.; Pannocchia, G. Enhancing sustainability of acid gas treatment in a Waste-to-Energy plant via Model Predictive Control. J. Clean. Prod. 2023, 410, 137222. [CrossRef]

## Page 35

183. Qiao, J.; Sun, J.; Meng, X. Event-triggered adaptive model predictive control of oxygen content for municipal solid waste incineration process. IEEE Trans. Autom. Sci. Eng. 2022, 21, 463–474. [CrossRef]  
184. Sun, J.; Meng, X.; Qiao, J. Data-driven optimal control for municipal solid waste incineration process. IEEE Trans. Ind. Inform. 2023, 19, 11444–11454. [CrossRef]  
185. Wang, R.; Yan, A. R-SCN based Model Predictive Control for NOx Emissions of MSWI Process. In Proceedings of the 2023 CAA Symposium on Fault Detection, Supervision and Safety for Technical Processes (SAFEPROCESS), Yibin, China, 22–24 September 2023; IEEE: New York, NY, USA, 2023; pp. 1–5.  
186. Hu, K.C.; Yan, A.J.; Wang, D.H. Nonlinear model predictive control of furnace temperature in the incineration process of urban solid waste. Control. Theory Appl. 2024, 40, 1–9. (In Chinese)  
187. Sun, J.; Meng, X.; Qiao, J.F. Data-driven predictive control of oxygen content in flue gas for municipal solid waste incineration process. Control Theory Appl. 2024, 41, 484–495. (In Chinese)  
188. Sun, J.; Meng, X.; Qiao, J. Adaptive Predictive Control of Oxygen Content in Flue Gas for Municipal Solid Waste Incineration Process. Acta Autom. Sin 2023, 49, 2338–2349. [CrossRef]  
189. Wang, B.; Tang, J.; Xia, H.; Tian, H.; Wang, T.; Wu, Z. Furnace Temperature Control for MSWI Process Based on Neural Network Predictive Controller. In Proceedings of the 2024 36th Chinese Control and Decision Conference (CCDC), Xi'an, China, 25–27 May 2024; IEEE: New York, NY, USA, 2024; pp. 1731–1736.  
190. Zhou, P.; Guo, D.; Chai, T. Data-driven predictive control of molten iron quality in blast furnace ironmaking using multi-output LS-SVR based inverse system identification. Neurocomputing 2018, 308, 101–110. [CrossRef]  
191. Xie, S.; Xie, Y.; Huang, T.; Gui, W. Multiobjective-based optimization and control for iron removal process under dynamic environment. IEEE Trans. Ind. Inform. 2020, 17, 569–577. [CrossRef]  

Disclaimer/Publisher's Note: The statements, opinions and data contained in all publications are solely those of the individual author(s) and contributor(s) and not of MDPI and/or the editor(s). MDPI and/or the editor(s) disclaim responsibility for any injury to people or property resulting from any ideas, methods, instructions or products referred to in the content.

