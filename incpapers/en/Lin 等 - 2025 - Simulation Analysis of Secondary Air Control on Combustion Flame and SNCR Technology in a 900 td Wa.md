## Page 1

Simulation Analysis of Secondary Air Control on Combustion Flame and SNCR Technology in a 900 t/d Waste Incineration Furnace

Tao Lin, \(^{*, \S}\) Tong-hua Dai, \(^{S}\) Chengdai chen, Haoqi Xian, Fengqin Han, and Yan-fen Liao \(^{*, \S}\)

Cite This: ACS Omega 2025, 10, 49984–49996

ACCESS | Metrics & More | Article Recommendations | Supporting Information

ABSTRACT: The stable and efficient combustion of large-capacity waste incinerators is a critical factor in improving the operational efficiency and safety of the equipment. The present study employs numerical simulation methods to comprehensively analyze the combustion flame characteristics, temperature field distribution, temperature uniformity, and the distance between the high-temperature region and the water-cooled wall in a 900 t/d large-capacity waste incinerator. This is achieved by adjusting the secondary air distribution ratios at the front and rear walls. The findings suggest that under constant secondary air inlet angle conditions, optimizing the secondary air velocity can significantly enhance combustion stability within the furnace. It has been demonstrated that modifying the secondary air distribution ratio significantly enhances the flame separation within the furnace, leading to a 25.85% increase in the combustion efficiency of the combustible gases in the primary air zone. Furthermore, an increase in the average temperature of the first flue gas duct by 4.73% is observed, thereby ensuring a uniform temperature distribution in the subsequent burnout zone and reducing the risk of high-temperature corrosion. Furthermore, the optimization of the arrangement of the selective noncatalytic reduction (SNCR) injectors results in an enhancement of denitrification efficiency to 61.76%. The findings of this study provide theoretical support and practical guidance for improving the combustion efficiency and environmental friendliness of large-capacity waste incinerators, offering significant engineering application value.

1. INTRODUCTION

In recent years, the rapid growth of the global population, advancements in technology and the economy, and the acceleration of urbanization and industrialization have led to a significant increase in resource consumption, and this growth trend is expected to continue. \(^{1}\) As resources are overexploited, the volume of waste generated has also increased, particularly urban solid waste. \(^{2,3}\) This not only leads to severe environmental issues but also exacerbates the pressure on waste management. \(^{4}\) In 2023, the global generation of urban solid waste reached 2.3 billion tons, and it is projected to exceed 2.6 billion tons by 2027. \(^{5}\) In comparison, China has seen the fastest growth in the production of urban solid waste. The increasing scarcity of land for landfills, along with the large land area required for constructing new landfills, has led many cities to close existing ones and seek more efficient waste management solutions. \(^{6,7}\) Therefore, proper treatment of urban solid waste and the realization of resource recycling have become critical issues that need urgent resolution.

The commonly used management technologies for urban solid waste at present include landfilling, \(^{8-10}\) composting, \(^{11}\) pyrolysis, \(^{12}\) anaerobic digestion by bacteria, \(^{13}\) and incineration. \(^{14,15}\) Each method has its advantages and disadvantages. \(^{16,17}\) Among these, incineration has been the fastest-developing treatment method in recent years. It effectively reduces the volume of waste, and the heat and electricity generated can be reused. \(^{14}\) Its coverage area is second only to landfilling. With the continuous advancement of technology, the efficiency and environmental performance of waste incineration furnaces have been improving. \(^{18}\) However, despite significant progress in incineration technology, there remain several issues that require further improvement, including further reduction of the total amount of urban solid waste, enhancing the recovery efficiency of heat and recyclable materials, and ensuring that the emissions meet current environmental standards. \(^{19}\)

The existing research on waste incineration furnaces is primarily supported by two methodologies: numerical simulation and experimental studies. Numerical simulation, due to its low cost, high repeatability, and ease of parameter optimization, has become the preferred approach for most researchers. \(^{20}\) Liu et al. \(^{21}\) designed a waste incineration furnace with an arched structure for a mixture of kitchen waste and branches, achieving an \(\alpha\)-shaped flame combustion, and

Received: July 1, 2025
Revised: October 11, 2025
Accepted: October 15, 2025
Published: October 18, 2025

## Page 2

determined the optimal operating parameters through cold-state experiments. Xu et al., based on high-temperature low-oxygen diffusion combustion technology, used numerical models to investigate the impact of different flue gas duct structures and air supply modes on the temperature field, flow distribution, and NOx concentration field within the furnace flue. They proposed a new fuel structure and combustion method that effectively reduced the level of NOx emissions. Furnace shape and flow characteristics are important factors influencing combustion efficiency and pollutant emissions in waste incineration furnaces. Many studies have focused on the impact of in-furnace airflow characteristics on the combustion process. Zhou et al., through comprehensive CFD simulations, investigated the combustion process of a medium-arch double-channel incinerator, addressing NOx emissions and in-furnace overheating issues. The study showed that optimizing the ratio of primary air to secondary air, adjusting the air speed and distribution, significantly reduced NOx emissions, improved the in-furnace temperature distribution, and had a minimal impact on furnace load. Yang et al. established a numerical model of a 350 t/d waste incineration furnace using CFD to analyze the impact of different air supply methods on NOx formation, demonstrating that reducing the proportion of primary air helps to reduce NOx emissions, leading to a cleaner combustion process. Yan et al. studied the impact of primary air temperature on combustion characteristics using a coupled FLIC-FLUENT program and found that the preheated primary air temperature has an optimal range. Exceeding this range not only fails to improve efficiency but also may lead to increased pollutant emissions and damage to the grate. Although significant progress has been made in studying the impact of primary air, research on secondary air remains relatively limited. In recent years, researchers have gradually focused on the effect of secondary air on combustion behavior within the furnace. Choi et al. used CFD simulations to study the impact of modifying secondary air nozzles on CO emissions during the combustion of wood waste in a grate-type incinerator, showing that modification of the secondary air nozzles resulted in more uniform combustion inside the furnace, and the simulation results were significant for predicting in-furnace flow and combustion phenomena. Zeng et al. established a numerical model of a 375 t/d mechanical grate incinerator to analyze the effects of air supply methods and grate speed on the combustion process. They proposed strategies for adjusting the secondary air layout under different primary air temperature conditions, providing a reference for the optimized operation of low-capacity waste incinerators. Liu et al. conducted numerical simulations using CFD on a 750 t/d waste incineration furnace, focusing on the impact of secondary air nozzle layout and wind speed on in-furnace combustion. However, this study neglected the impact of the secondary air injection angle and simulated a relatively small capacity furnace.

This study focuses on the issue of low single-unit processing capacity in small to medium-sized waste incinerators. In comparison, large waste incinerators have a significant advantage in terms of daily processing capacity. Numerical simulation and analysis of the combustion process within large-capacity waste incinerators (e.g., 900 t/d) remain relatively scarce. The present study employs ANSYS FLUENT computational fluid dynamics (CFD) software to conduct meticulous numerical simulations of the thermal flow field within the furnace of a 900 t/d large-capacity waste incinerator. The temperature and flow fields under different operating conditions are compared, and the impact of varying the secondary air velocity at the front and rear walls on the combustion flame characteristics, temperature distribution, and temperature uniformity is explored under optimal primary-to-secondary air ratios. Furthermore, an investigation was conducted into the layout of the Secondary Combustion Nozzle Ring (SCNR). The present study analyzes the causes of high-temperature wall attachment phenomena and proposes effective preventive and optimization measures. The present study provides a theoretical foundation for the optimization of the design of large-capacity waste incinerators. Furthermore, it offers novel insights and methodologies for the synergistic control of associated pollutants.

2. METHOD

The Guangdong garbage incinerator, which has a processing capacity of 900 tonnes per day, is the focus of the research project. The incinerator body measures around 32.5 m in height and 17 m in depth. It has three flue gas channels measuring 6, 4.1, and 3.9 m in width from left to right. The chamber width is approximately 15 m, and the flue width is 14 m. The grate's entire length is around 14 m. It is made up of four components, each 3.5 m long. The incinerator grate comprises three sections: the drying zone, the combustion zone, and the burnout zone. Each zone is equipped with a wind chamber below, with a primary air wind temperature of 220 °C. There are 12 blowing gun ports on the front and rear

## Page 3

arcs of the furnace, with vertical angles of \(53^\circ\) and \(45^\circ\), respectively, and a wind temperature of \(25^\circ \text{C}\). Two layers of secondary air are blasted into the front and rear walls. There is a certain height difference: the front and rear wall elevations are \(6.5 \text{m}\). There are 12 blowing gun ports on each side, and the air intake is shown in the Figure 1. The secondary air temperature is \(25^\circ \text{C}\).

The computational procedure reduces the complexity of the incinerator's geometric model and creates a mesh division model, as seen in Figure 1, that splits the boiler into three zones: each of the three, the grate, combustion chamber, and flue, has a unique set of boundary conditions. The structure of the grid type is a hexahedron, encrypted at the air outlet and in areas where the flow field changes greatly, with an overall number grid size of around 3.42 million. Before computation, grid independence has been confirmed. As shown in Table 1,

### Table 1. Grid Independence Verification

| items | 1 | 2 | 3 | 4 | 5 |
|-------|----|----|----|----|----|
| number of grids | \(10 \times 4\) | 127 | 244 | 292 | 353 | 423 |
| average temperature (K) | 1061 | 1068 | 1078 | 1084 | 1086 |

The average temperature error between the five grid numbers is less than \(5\%\). Below is an illustration of the garbage incinerator's structural model and the Layout of the secondary air inlet in Figure 1.

The research procedure is structured as follows. Initially, the distributions of the temperature and flow fields under air supply conditions are examined to establish the optimal primary-to-secondary air ratio. Subsequently, at this predetermined optimal ratio, the effect of varying the secondary air velocities \((\text{SA}_1, \text{SA}_2)\) at the front and rear walls is investigated with a focus on combustion flame characteristics, temperature distribution, and uniformity. Furthermore, the layout configuration of the SCNR is studied. Finally, the underlying causes of high-temperature wall adhesion phenomena are thoroughly analyzed, leading to the proposal of effective preventive and optimization strategies.

### 3. MATHEMATICAL MODELING AND BOUNDARY CONDITIONS

The specific mathematical modeling is classical. More details can be found in Supporting Information 1.1. Table 2 summarizes the formulas and boundary conditions utilized in the simulated model. Detailed model information can be found in the appendix file.

In this study, modeling of \(\text{NO}_x\) formation and emissions is of critical importance. Specifically, during municipal solid waste (MSW) incineration, fuel-\(\text{NO}_x\) and thermal-\(\text{NO}_x\) constitute the dominant contributors to total \(\text{NO}_x\) emissions. This study employed distinct modeling approaches for different \(\text{NO}_x\) pathways. The thermal-\(\text{NO}_x\) model was established by using an equilibrium approach to calculate the O and OH radicals. For fuel-\(\text{NO}_x\) formation, the model employs an additional transport equation to simulate the intermediate species (HCN and \(\text{NH}_3\)).

Where \(\text{NO}\) from thermal-\(\text{NO}_x\) primarily originates from \(\text{N}_2\) conversion, which can be determined by the Zeldovich mechanism \(^{31,32}\)

\[\text{N}_2 + \text{O} \rightleftharpoons \text{N} + \text{NO}\]

(1)

### Table 2. Summary of the Formulas and Boundary Conditions Utilized in the Simulated Model

| model | application scene |
|-------|-------------------|
| coupling the bed model | fluid dynamic incinerator code (FLIC) of the inlet profile |
| turbulence model | realizable \(k - \epsilon\) model |
| gaseous combustion | realizable \(k-\epsilon\) model with standard wall function, finite rate/eddy-dissipation model for turbulence-chemistry interaction |
| radiation model | P-1 model |
| \(\text{NO}_x\) formation and emissions | thermal and fuel-\(\text{NO}_x\) partial-equilibrium approach used for calculation of O atom. |
| SCNR Denitrification | the decomposition of the urea solution is based on the rate-limiting mechanism proposed by Rota1. |
| boundary conditions | velocity inlet, exit boundary, and temperature thermal condition for walls. |
| numerical methods | SIMPLE algorithm; second-order upwind scheme for all transport equations. |

\[\text{O}_2 + \text{N} \rightleftharpoons \text{O} + \text{NO}\]

(2)

\[\text{N} + \text{OH} \rightleftharpoons \text{H} + \text{NO}\]

(3)

\[\frac{\text{d}[\text{NO}]}{\text{dt}} = k_{f,1}[\text{O}][\text{N}_2] + k_{f,2}[\text{N}][\text{O}_2] + k_{f,3}[\text{N}][\text{OH}] - k_{r,1}[\text{NO}][\text{N}] - k_{r,2}[\text{NO}][\text{O}] - k_{r,3}[\text{NO}][\text{H}]\]

(4)

In the formula, \(k_{f,1} = 1.8 \times 10^8 \text{e}^{-38370/T}\), \(k_{f,2} = 1.8 \times 10^4 \text{Te}^{-4680/T}\), and \(k_{f,3} = 7.1 \times 10^7 \text{e}^{-450/T}\) represent the forward reaction rate constants, respectively; \(k_{r,1} = 3.8 \times 10^7 \text{e}^{-425/T}\), \(k_{r,2} = 3.81 \times 10^3 \text{e}^{-20820/T}\), and \(k_{r,3} = 1.7 \times 10^8 \text{e}^{-24560/T}\) represent the reverse reaction rate constants, respectively.

The fuel-\(\text{NO}_x\) model is based on the global reaction mechanism proposed by Soete. \(^{33}\) The reaction rate of fuel-\(\text{NO}_x\) is strongly influenced by the local combustion temperature and the nitrogen content in the fuel. During the reaction process, nitrogen is released into the gas phase as intermediate species such as HCN, \(\text{NH}_3\), N, CN, and NH radicals, which are subsequently converted into \(\text{NO}_x\). In the present model, nitrogen allocation is specified as follows: \(55\%\) converts to intermediate HCN, and \(5\%\) transforms into \(\text{NH}_3\). The remainder is assumed to form NO directly. \(^{34}\)

In the simulation software, key model parameters are configured as follows. The feed rate is set at \(36,030 \text{ kg/h}\). The theoretical air requirement was \(2.67 \text{ N m}^3/\text{kg}\). The excess air coefficient, defined as the reciprocal of the equivalence ratio, yields an actual air supply of \(4.26 \text{ N m}^3/\text{kg}\). The total air flow rate reaches \(153,646 \text{ N m}^3/\text{h}\). For fuel nitrogen, the heterogeneous conversion ratio is \(0.34\%\), while the homogeneous conversion rate is \(0.66\%\). Additionally, urea served as the reducing agent. It is mixed with water at a \(35\%:65\%\) mass ratio to form an aqueous solution, which is introduced as atomized droplets.

3.1. Validation of the Numerical Model. To validate the accuracy of the model, the average temperature values from multiple measurement points at various locations were compared with the continuous operational results of the numerical model under a maximum power thermal load. The temperature variation curves of the measured data and simulation results are shown in Figure 2, with the simulation error being less than the \(5\%\) error margin specified by industry standards.

## Page 4

Table 3. Secondary Air Velocity Settings for Front and Rear Walls (m/s)

| items | \(A_1\) | \(A_2\) | \(A_3\) | \(A_4\) | \(A_5\) |
|-------|--------|--------|--------|--------|--------|
| \(SA_1\) | 58     | 56     | 54     | 52     | 50     |
| \(SA_2\) | 58     | 60     | 62     | 64     | 66     |

As shown in Table 4, the operating parameters of the waste incineration furnace meet the '3T' standard for waste incineration and comply with the actual combustion conditions under five different conditions. Figure 3(a) shows the rate of gas-phase combustion in the first flue. It indicates that the flame is initially ignited at the primary air inlet and then separated by the secondary air. This forms a "U" shape, which fully combusts the combustible gases. The temperature during the combustion process is closely related to the chemical reaction rate. Figure 3(b) shows that the distribution of high temperatures in the temperature field closely matches that in the combustion zone. Following the complete combustion of the combustible gases, a high-temperature flow forms in an upward direction. The five conditions exhibit two distinct high-temperature flue gas flow patterns under different operating conditions: in conditions A1, A2, and A3, the high-temperature flue gas flow shows a single-sided inclination; in conditions A4 and A5, however, the flue gas flow retains the "U"-shaped flame characteristic.

As shown in Figure 4(a,b), the mass fraction of combustible gases and the combustion reaction rate both decrease as the combustible gases in the first flue are combusted with primary and secondary air. When the flame height reaches \(y = 12,000\) mm, the mass fraction of combustible gases drops almost to zero, and the combustion reaction rate approaches zero. This indicates that the combustible gases have been completely combusted at this height. Comparing the various operating conditions, the trends observed for conditions A4 and A5 are almost identical. The mass fraction of combustible gases is lower than in conditions A1, A2, and A3, suggesting more complete combustion and an improvement in combustion efficiency of 25.85% under conditions A4 and A5. Additionally, the mass fraction of combustible gases and the combustion reaction rate vary across conditions A1, A2, and A3. Therefore, this study will further explore the impact of combustible gas content and the combustion reaction rate on the performance of the waste incineration furnace.

4.2. Effect of Secondary Air Velocity Ratio on Flow Field and Temperature Field. As shown in Figure 5(a), the five operating conditions each undergo two combustion stages at the primary and secondary air inlets with the first flue. Due to incomplete combustion at the primary air inlet and the introduction of secondary air, the temperature in the first flue significantly decreases in the height range of 3500–6500 mm. The introduction of secondary air at \(y = 6500\) mm promotes the reignition of combustible gases, causing the temperature to rise rapidly and reach a peak at \(y = 9000\) mm before decreasing. The temperatures under conditions A4 and A5 are higher than those under conditions A1, A2, and A3, with an

Table 4. Operating Parameters of the Waste Incineration Furnace

| Items | simulation output |
|-------|------------------|
| operating conditions | \(A_1\) | \(A_2\) | \(A_3\) | \(A_4\) | \(A_5\) |
| third flue outlet temperature/K | 918.74 | 925.03 | 925.86 | 932.93 | 935.29 |
| residence time at 850 °C/s | 3.71 | 4.19 | 4.14 | 4.14 | 4.10 |
| third flue outlet oxygen concentration content/% | 6.34% | 6.35% | 6.41% | 6.41% | 6.37% |
| \(NO_x\) emission concentration/(mg/Nm³) | 315.82 | 294.82 | 308.68 | 308.33 | 303.22 |

## Page 5

average temperature increase of 4.73%. The zoomed-in view in Figure 5(a) shows that the heights of the highest temperature points in the primary air combustion zone vary: for A1 and A2 conditions, they are located at \(y = 5500 \text{ mm}\) and \(y = 4500 \text{ mm}\), respectively, while for A3, A4, and A5 conditions, they are consistently located at \(y = 4000 \text{ mm}\). Figure 5(b) further

## Page 6

demonstrates that the combustion reaction rates at the primary air combustion stage and \( y = 6000 \) mm are higher for A4 and A5 than for the other conditions, indicating that adjusting the secondary air flow rate can enhance the completeness of primary air combustion and reduce combustion instability in the postsecondary air stage. Therefore, conditions A4 and A5 exhibit better thermal uniformity during the burnout phase.

As shown in Figure 5(b), the region below 6500 mm is characterized by continuous single-flame combustion, while the region above 6500 mm is dominated by separated dual-flame combustion. In general, the temperature uniformity \( eq(5) \) in the dual-flame region is superior to that in the single-flame region. Within the single-flame combustion zone, the temperature uniformity for all five operating conditions is similar, with a fluctuating downward trend. However, in the dual-flame combustion zone, temperature uniformity improves with increasing height. Compared to conditions A1, A2, and A3, conditions A4 and A5 exhibit a more uniform temperature distribution across the region. Notably, above \( y = 10000 \) mm, there is a significant difference between the temperature distributions of conditions A1, A2, A3, A4, and A5. Conditions A1, A2, and A3 show large fluctuations around \( y = 8000 \) mm and \( y = 14000 \) mm, indicating instability in their combustion process. By adjusting the secondary air flow rate, conditions A4 and A5 demonstrate a more stable combustion state and exhibit better temperature uniformity across the cross-section of the first flue, with smaller fluctuations in the average temperature.

The temperature uniformity index quantifies the spatial variation of a specified field variable across a surface. A value of 1 indicates the highest degree of uniformity. For the designated field variable \( T \), the area-weighted uniformity index \( (\gamma_a) \) is calculated using the following equation.

\[
\gamma_a = 1 - \frac{\sum_{i=1}^n [(T_i - \bar{T}_a)A_i]}{2\bar{T}_a \sum_{i=1}^n A_i}
\]  

where \( \bar{T}_a \) represents the average value of the field variable on the facet.

As shown in Figure 6(a), the temperature isosurface of 1400 K within the furnace and the first flue reveals the flame morphology under various operating conditions. Under the influence of secondary air separation, the flames exhibit a helical upward shape. The main differences between the operating conditions lie in the fact that for the A1, A2, and A3 cases, the flame on the left side is lifted, while the flame on the right side is suppressed, resulting in an asymmetric phenomenon with differing flame sizes on both sides. This asymmetry is closely related to the instability of the combustion process. In contrast, the A4 and A5 cases do not

## Page 7

exhibit such asymmetry, with both sides of the flame having a similar size and shape, indicating a more stable combustion process. Figure 6(b) shows the flow field distribution on the cross-section of the furnace's first flue. The combustible gases, after combustion, rise along the trend of the flame with a velocity higher than that of the surrounding gases. Since the viscosity of high-temperature gases is lower than that of low-temperature gases, this creates a velocity gradient across the boundary layer between the high- and low-temperature gases, which eventually develops into vortices. Specifically, in the A1 case, two vortices are formed on both sides, while in A2 and A3, a single vortex is formed on the right side. In contrast, the A4 and A5 cases do not show any vortices. The vortices in the A1, A2, and A3 cases are located above the flame, affecting the flow direction of the high-temperature flue gases and leading to a "U" shaped high-temperature region displaced to one side, a phenomenon that has been theoretically validated by Yang T and other scholars. The strength of the vortices is significantly influenced by the gas viscosity, with high-viscosity gases effectively suppressing vortex formation, as shown in Figure 6(c). Figure 7 illustrates the turbulent viscosity of the gas between the two flames, with the results indicating that after the combustible gases are consumed, the flue gas viscosity in the A4 and A5 cases is generally higher than in the other cases. The A1 case has the lowest gas viscosity and forms two vortices, while the viscosities of A2 and A3 are similar and form a single vortex.

To further investigate the differences between the two operating conditions, this study selected Condition A2, which exhibited the poorest temperature uniformity, for comparison with Condition A4, which demonstrated the best temperature uniformity. As shown in Figure 8(a), during the temperature diffusion process, Condition A2 eventually resulted in the formation of a high-temperature flue gas plume accumulating on the left side of the incinerator flue duct, whereas no such accumulation phenomenon was observed under Condition A4. Notably, in Condition A4 (see Figure 8(b)), the volume expansion of the accumulated high-temperature flue gas caused it to approach closer to the water-cooled wall surface. Examination of the 1200 K isothermal surface revealed that the contact area between the high-temperature flue gas and the wall was significantly larger for Condition A4 compared to Condition A2.

A comprehensive analysis indicates that the wall-fouling phenomenon of high-temperature flue gas in the primary flue duct of the incinerator is influenced by three key factors. First, the accumulation of high-temperature flue gas leads to expansion in volume, bringing it closer to the furnace wall. Second, the distribution pattern of secondary air on the front and rear walls affects the trajectory of the flame flow; variations in air velocity cause the flame to deflect toward the wall, resulting in high-temperature wall fouling. Third, since combustion of the combustible gases primarily occurs in the front arch region of the furnace, the propulsive force generated during this process pushes the flame forward. This exacerbates the tendency of the high-temperature flue gas to adhere to the wall, as illustrated in Figure 9(a).

## Page 8

Figure 9(b) and (c) shows how temperature regions and the temperature field are distributed in the rear wall under different operating conditions. As the secondary air velocity increases, the area of the high-temperature regions on the rear wall decreases significantly. For operating conditions A1, A2, and A3, the temperature distribution fluctuates between 950 and 1,300 K, with a relatively high proportion of high-temperature regions. By contrast, for conditions A4 and A5, temperatures predominantly range between 950 and 1,100 K, with the area of temperatures exceeding 1,200 K decreasing by an average of 44.18%. Adjusting the secondary air velocity on the front and rear walls helps to reduce the risk of high-temperature corrosion on the water-cooled walls.

4.3. NOx Change Patterns in SNCR Denitrification Reactions. This study employs Selective Non-Catalytic Reduction (SNCR) technology to reduce nitrogen oxide (NOx) emissions in the first flue gas duct of a municipal solid waste incinerator, utilizing urea as a reducing agent. Figure 10 shows the injector arrangement, and Table 5 provides the operational parameters of the injectors.

As shown in Figure 11, the NOx concentration distribution before denitrification is similar across the five different operating conditions. However, after denitrification, the NOx concentration gradually decreases from operating conditions A1 to A5. At the outlet of the third flue gas duct, the NOx concentration is highest under the A1 condition and lowest under the A5 condition. The urea solution is distributed in the first flue gas duct, with an installation height of 17,000 mm. In this duct, the droplets formed by atomized urea solution undergo evaporation and pyrolysis, transforming the liquid urea into a gaseous state, which then reacts with the NOx in the flue gas. As a result, the denitrification effect is primarily observed in the region above the urea injection zone.

As shown in Figure 12, the NOx distribution before denitrification is more concentrated for operating conditions A1, A2, and A3, while the NOx distribution is relatively uniform for conditions A4 and A5. This phenomenon is attributed to the formation of thermal NOx due to higher flue gas temperatures, and its distribution pattern resembles the temperature distribution shown in Figure 6(a). After denitrification, Figure 12 indicates that high NOx concen-

Figure 9. (a) 1400 K temperature isosurfaces, (b) distribution of temperature values at the back wall of the first flue for each operating condition, and (c) temperature field plot.

## Page 9

Figure 11. Overall NOx changes before and after denitrification of the incinerator cross-section (z = 5000 mm).

Figure 12. Variation of NOx before and after denitrification in the first flue section (y = 18000 mm).

4.4. Component Distribution and Denitrification Efficiency. The particle movement trajectory of the urea solution can be observed in Figure 13. Under the A1 condition, the particles exhibit upward movement in the center while moving downward on both sides. Under the A2 and A3 conditions, the particles move upward on the left side, whereas on the right side, they move downward. Under the A4 and A5

## Page 10

conditions, the particles move uniformly upward. Notably, under the A5 condition, due to the more concentrated flue gas after separation compared to A4, the upward velocity is higher, and the upward movement of the urea solution particles on both sides of the duct is slightly greater than under the A4 condition. The movement of the urea solution particles is significantly influenced by the flue gas flow. The gas flow field distribution shown in Figure 6(b) indicates that large vortex regions exist on both sides under the A1 condition, causing the urea particles to flow downward in these areas. Under A2 and A3 conditions, the particles are primarily affected by the vortex on the right side. For the A4 and A5 conditions, due to the absence of vortices, the urea particles' movement is not influenced by such flow fields.

The urea solution decomposes into ammonia gas in the flame and subsequently diffuses. By observation of the isosurface at a mass fraction of ammonia gas (1.5e-4) in Figure 13, it is evident that, at this ammonia concentration, the distribution range of ammonia under conditions A1, A2, and A3 is significantly larger than that under A4 and A5. Moreover, within the larger distribution range, the ammonia concentration is higher but this ammonia does not effectively mix and react with the NOx in the flue gas, as confirmed in Figure 14. Further analysis of the ammonia concentration distribution in the first flue, which does not react with NOx, reveals that under conditions A1, A2, and A3, a large amount of ammonia is concentrated in the region where the urea solution particles move downward. In contrast, under conditions A4 and A5, ammonia is mainly distributed along the wall opposite the urea injection and the injection path. The trajectory of the urea solution particles is closely related to the flow state of the combustion flue gas. As shown in Figure 15(a), under conditions A1, A2, and A3, the downward motion of the urea solution particles is primarily influenced by vortices. Due to the lower NOx concentration in the vortex zone, the urea fails to fully mix with the flue gas in this region. In comparison, the ammonia concentration under conditions A4 and A5 is lower, with better mixing between ammonia and flue gas. Furthermore, Figure 15(b) presents the ammonia concentration distribution in the second and third flues. The results show that under conditions A1, A2, and A3, the ammonia escape concentration at the third flue exit is greater than 8 ppm, whereas under conditions A4 and A5, it is below 8 ppm. In conclusion, due to the uneven distribution of flue gas in the flue under conditions A1, A2, and A3, high-temperature flue gas creates vortices that affect the adequate mixing of the injected urea solution with the flue gas. This factor leads to a significantly lower SNCR denitrification efficiency and

Figure 13. Trajectory of urea solution particles and distribution of insufficiently mixed ammonia gas.

Figure 14. Ammonia concentration distribution in the first flue section (y = 18000 mm).

## Page 11

Table 6 presents the denitrification results for five operational conditions. It is evident that the denitrification temperature field distribution, uniformity changes, and variation in the distance between high-temperature zones and the water-cooled wall surfaces. Under fixed incident angles, by optimizing the secondary air velocity, the following conclusions are drawn:

1. Improved combustion efficiency and temperature uniformity: Optimizing the secondary air distribution and velocity increased the combustion efficiency of combustible gases in the primary air region by 25.85%. This improvement not only enhanced the stability of the secondary air flow field but also significantly improved the temperature uniformity in the burnout region, ensuring a more efficient and stable combustion process.

2. Flame separation and temperature rise: Adjusting the secondary air distribution ratio effectively increased the degree of flame separation, resulting in a 4.73% increase in the overall furnace temperature. Furthermore, optimizing the secondary air flow field helped prevent the aggregation of high-temperature flue gases, thereby enhancing flame stability and reducing localized overheating.

3. Flame shift reduction and wall temperature decrease: By adjusting the secondary air velocity, the flame shift was effectively controlled, reducing the contact between the flame and the furnace wall. As a result, the area of high-temperature zones (above 1200 K) on the wall decreased by 44.18%, effectively reducing the thermal load on the walls and extending the service life of the water-cooled walls.

Optimizing the secondary air distribution ratio not only improves combustion efficiency but also enhances temperature uniformity, reduces high-temperature flue gas aggregation, improves the SNCR denitrification efficiency, and reduces the risk.

### Table 6. SNCR Denitrification Results for A1–A5 Flow Conditions

| flow conditions | A1 | A2 | A3 | A4 | A5 |
|----------------|----|----|----|----|----|
| NOx emission before SNCR (mg/Nm³) | 301 | 302 | 306.54 | 308 | 306 |
| NOx emission after SNCR (mg/Nm³) | 174.96 | 158.12 | 138.26 | 134 | 117 |
| SNCR efficiency ammonia escape (ppm) | 41.87% | 47.64% | 54.90% | 56.49% | 61.76% |
|                | 19.65 | 19.2 | 11.79 | 1.26 | 5.96 |

efficiency gradually increases from A1 to A5, with the A5 condition achieving a denitrification efficiency of 61.76%, which is close to the maximum efficiency of the actual SNCR process. This suggests that improving the flue gas flow dynamics and the uniformity of the distribution in the combustion furnace can significantly enhance denitrification efficiency. Furthermore, the ammonia slip concentrations for conditions A1, A2, and A3 far exceed the 8 ppm emission standard, whereas the ammonia slip concentrations for conditions A4 and A5 are within the emission limits.

### 5. CONCLUSION

This study conducts a detailed analysis of the secondary air distribution at the front and rear walls of a 900 t/day large-capacity waste incinerator under different air distribution ratios. It investigates the combustion flame characteristics, temperature field distribution, uniformity changes, and variation in the distance between high-temperature zones and the water-cooled wall surfaces. Under fixed incident angles, by optimizing the secondary air velocity, the following conclusions are drawn:

1. Improved combustion efficiency and temperature uniformity: Optimizing the secondary air distribution and velocity increased the combustion efficiency of combustible gases in the primary air region by 25.85%. This improvement not only enhanced the stability of the secondary air flow field but also significantly improved the temperature uniformity in the burnout region, ensuring a more efficient and stable combustion process.

2. Flame separation and temperature rise: Adjusting the secondary air distribution ratio effectively increased the degree of flame separation, resulting in a 4.73% increase in the overall furnace temperature. Furthermore, optimizing the secondary air flow field helped prevent the aggregation of high-temperature flue gases, thereby enhancing flame stability and reducing localized overheating.

3. Flame shift reduction and wall temperature decrease: By adjusting the secondary air velocity, the flame shift was effectively controlled, reducing the contact between the flame and the furnace wall. As a result, the area of high-temperature zones (above 1200 K) on the wall decreased by 44.18%, effectively reducing the thermal load on the walls and extending the service life of the water-cooled walls.

Optimizing the secondary air distribution ratio not only improves combustion efficiency but also enhances temperature uniformity, reduces high-temperature flue gas aggregation, improves the SNCR denitrification efficiency, and reduces the risk.

## Page 12

of all overheating. These measures contribute to the overall performance of the combustion process and the operational safety of the furnace. These optimization strategies provide valuable references for the design and operation of high-capacity waste incinerators.

5.1. Future Outlook. Future research should focus on intelligent multiobjective cooperative optimization of secondary air, such as AI-based real-time control of velocity and angle to enhance SNCR denitrification efficiency and suppress dioxin generation. Additionally, integrating high-parameter steam cycles with advanced materials could maximize the energy output while improving incineration performance.

ASSOCIATED CONTENT

Supporting Information
The Supporting Information is available free of charge at https://pubs.acs.org/doi/10.1021/acsomega.5c06296.

Declarations of the model's core equations and boundary conditions; gaseous reactions and their kinetic models; and solid-phase reaction models (PDF)

AUTHOR INFORMATION

Corresponding Authors
Tao Lin – School of Electrical Engineering, Guangzhou City University of Technology, Guangzhou City, Guangdong Province 510800, China; © orcid.org/0000-0002-5025-6261; Email: kunqianlintao@163.com
Yan-fen Liao – School of Electric Power, South China University of Technology, Guangzhou, Guangdong 510640, China; Email: yfliao@scut.edu.cn

Authors
Tong-hua Dai – School of Electrical Engineering, Guangzhou City University of Technology, Guangzhou City, Guangdong Province 510800, China
Chengdai chen – School of Electrical Engineering, Guangzhou City University of Technology, Guangzhou City, Guangdong Province 510800, China
Haoqi Xian – School of Electrical Engineering, Guangzhou City University of Technology, Guangzhou City, Guangdong Province 510800, China; School of Electric Power, South China University of Technology, Guangzhou, Guangdong 510640, China
Fengqin Han – School of Electrical Engineering, Guangzhou City University of Technology, Guangzhou City, Guangdong Province 510800, China

Complete contact information is available at: https://pubs.acs.org/10.1021/acsomega.5c06296

Author Contributions
T.L. and T.H.D. contributed equally to this work

Notes
The authors declare no competing financial interest.

ACKNOWLEDGMENTS
This research work has been financially supported by Key Laboratory of Efficient and Clean Energy Utilization in Guangdong Province (2013A061401005), the State Administration for Market Regulation Science and Technology Project (No.2017QK152), and the Engineering Research Center for Digital Grid Technology for Coordinating New Energy under Grant (2021GCZX003).

REFERENCES
(1) Nanda, S.; Berruti, F. A technical review of bioenergy and resource recovery from municipal solid waste. J. Hazard. Mater. 2021, 403, No. 123970.
(2) Zhao, W.; Wang, Y.; Liu, W.; et al. Enhancing waste treatment: Co-melting of MSWI fly ash and biomass ash for lower melting point and efficient vitrification. J. Energy Inst. 2025, 120, No. 102102.
(3) Zhang, R.; Zhao, H.; Lv, G.; et al. Advanced ex-situ carbon stabilization technology using municipal solid waste incineration fly ash: A review. Renewable Sustainable Energy Rev. 2025, 218, No. 115763.
(4) Wong, G.; Ji, Z.; Gan, M.; et al. Insight into the clean and sustainable co-treatment of hazardous municipal solid waste incineration fly ash and metallurgical iron-bearing waste. Process Saf. Environ. Prot. 2025, 195, No. 106773.
(5) Global Waste Management Outlook 2024; Daniel Ternald, 2024.
(6) Sun, H. T.; Li, W.; Wang, J.; Qin, X. P.; Jin, L. J.; Tian, F. et al. Integrated assessment of environmental and economic impact of municipal solid waste incineration for power generation: A case study in China. Heliyon 2024; Vol. 10 13 DOI: 10.1016/j.heliyon.2024.e33700.
(7) Zhao, X.; Peng, Y.; Ying, S.; et al. Degradation of dioxins in chelated municipal solid waste incineration fly ash by low-temperature pyrolysis. Chemosphere 2024, 367, No. 143677.
(8) Di Maria, A.; Eyckmans, J.; Van Acker, K. Downcycling versus recycling of construction and demolition waste: Combining LCA and LCC to support sustainable policy making. Waste Manage. 2018, 75, 3–21.
(9) Morello, L.; Cossu, R.; Raga, R.; Pivato, A.; Lavagnolo, M. C. Recirculation of reverse osmosis concentrate in lab-scale anaerobic and aerobic landfill simulation reactors. Waste Manage. 2016, 56, 262–270.
(10) Jun, M.; Tao, G.; Lidan, H. Research on Resource Utilization of Municipal Solid Waste Landfill. IOP Conf Ser, Earth Environ. Sci. 2021, 651, No. 042010.
(11) Cui, D. Y.; Xi, B. D.; Tan, W. B. Composting industry under the Chinese municipal solid waste sorting policy: challenges, opportunities, and directions. Environ. Sci. Pollut. Res. 2023, 30 (8), 19513–19519.
(12) Biakhmetov, B.; Dostiyarov, A.; Ok, Y. S.; You, S. M. A review on catalytic pyrolysis of municipal plastic waste. WIREs Energy Environ. 2023, 12 (6), No. e495, DOI: 10.1002/wene.495.
(13) Gao, Q. W.; Li, L. L.; Wang, K.; Zhao, Q. L. Mass Transfer Enhancement in High-Solids Anaerobic Digestion of Organic Fraction of Municipal Solid Wastes: A Review. Bioengineering 2023, 10 (9), No. 1084, DOI: 10.3390/bioengineering10091084.
(14) Xu, S.; Li, H.; Wang, Y.; et al. Effect of chlorides on the melting behavior of municipal solid waste incineration fly ash. J. Environ. Chem. Eng. 2025, 13, No. 116009.
(15) Wang, Y.; Liang, Y.; Wang, X.; et al. Chlorine removal technologies for resource utilization of municipal solid waste incineration fly ash. Environ. Res. 2025, 268, No. 120784.
(16) Cui, W. J.; Su, H. L.; Liu, X. S.; Ji, N. N.; Wei, Y. Resource utilization potential of municipal solid waste affects the sustainable development goals progress in China. Resour. Conserv. Recycl. 2024, 205, No. 107562, DOI: 10.1016/j.resconrec.2024.107562.
(17) Ding, Y.; Zhao, J.; Liu, J. W.; Zhou, J. Z.; Cheng, L.; Zhao, J.; et al. A review of China's municipal solid waste (MSW) and comparison with international regions: Management and technologies in treatment and resource utilization. J. Cleaner Prod. 2021, 293, No. 126144, DOI: 10.1016/j.jclepro.2021.126144.
(18) Rashad, M. A.; Hussain, M.; Akhter, P. et al. Transforming municipal solid waste management: Current status of segregation challenges, waste-to-energy technologies, and circular economy strategies. J. Ind. Eng. Chem. 2025 DOI: 10.1016/j.jiec.2025.06.009.
(19) Sondh, S.; Upadhyay, D. S.; Patel, S.; Patel, R. N. A strategic review on Municipal Solid Waste (living solid waste) management system focusing on policies, selection criteria and techniques for waste-to-value. J. Cleaner Prod. 2022, 356, No. 131908.

## Page 13

(20) Liu, X. Z.; Zhu, G. Y. Experimental investigation on arches structural optimization of corn stalk incinerator based on a novel momentum design method. Biomass Convers. Biorefin. 2023, 13 (9), 8209-8222.  
(21) Liu, X. Z.; Zhu, G. Y.; Asim, T.; Mishra, R. Application of momentum flux method for the design of an α-shaped flame incinerator fueled with two-component solid waste. Energy 2022, 248, No. 123647, DOI: 10.1016/j.energy.2022.123647.  
(22) Xu, Q.; Zou, Z. W.; Chen, Y. S.; Wang, K.; Du, Z. W.; Feng, J. X.; et al. Performance of a novel-type of heat flue in a coke oven based on high-temperature and low-oxygen diffusion combustion technology. Fuel 2020, 267, No. 117160, DOI: 10.1016/j.fuel.2020.117160.  
(23) Guo, X. W.; Bai, J. Q.; Liu, J.; Tang, Y. Y.; Long, J. S.; Bai, L.; et al. Numerical Optimization Study of Combustion and Heat Transfer Characteristics in Municipal Solid Waste Incinerators. Acs Omega 2024, 9 (14), 16063-16070.  
(24) Zhou, H. Q.; Zhang, R. Z.; Wang, L. Z.; Luo, Y. H. Comprehensive Assessment and Optimization of a Middle-Arch Dual-Channel Municipal Solid Waste Incinerator Using Numerical Simulation Methods; Acs Omega, 2024.  
(25) Yang, X. C.; Liao, Y. F.; Ma, X. Q.; Zhou, J. P. Effects of air supply optimization on NOx reduction in a structurally modified municipal solid waste incinerator. Appl. Therm. Eng. 2022, 201, No. 117706, DOI: 10.1016/j.applthermaleng.2021.117706.  
(26) Yan, M.; Antoni; Wang, J. Y.; Hantoko, D.; Kanchanatip, E. Numerical investigation of MSW combustion influenced by air preheating in a full-scale moving grate incinerator. Fuel 2021, 285, No. 119193, DOI: 10.1016/j.fuel.2020.119193.  
(27) Yan; Tian, M.; Antoni, X. Y.; Yu, C. M.; Zhou, Z. H.; Hantoko, D.; et al. Influence of multi-temperature primary air on the characteristics of MSW combustion in a moving grate incinerator. J. Environ. Chem. Eng. 2021, 9 (6), No. 106690, DOI: 10.1016/j.jece.2021.106690.  
(28) Choi, C.; Choi, W. S.; Choi, J. H.; Kim, W. J.; Shin, D. Reducing CO emissions through a secondary air nozzle retrofit based on the jet penetration factor and the momentum flux ratio of a commercial wood waste incinerator. Appl. Therm. Eng. 2017, 118, 101-112.  
(29) Zeng, W. Q.; Wang, Y.; Bu, Q. G.; Ma, S.; Hu, H. R.; Ma, D. D.; Ma, H. Influence of main operating parameters on the incineration characteristics of municipal solid waste (MSW). Process Saf. Environ. Prot. 2024, 185, 325-339.  
(30) Liu, R.-M.; Liu, Y.-K.; Wang, Z.-H.; Liu, Y.-Z.; Hu, L.-H.; Shag, Z.-R.; et al. CFD simulation and optimization of secondary air distribution for waste combustion in grate furnace. J. Zhejiang Univ, Eng. Sci. 2017, 51 (3), 500-507.  
(31) Liu, S. L.; Fan, W. D.; Guo, H.; Wu, X. F.; Chen, J.; Liu, Z.; Wang, X. Relationship between the N2O decomposition and NO formation in H2O/CO2/NH3/NO atmosphere under the conditions of simulated air-staged combustion in the temperature interval of 900-1600°C. Energy 2020, 211, No. 118647.  
(32) Y, Z. The oxidation of nitrogen in combustion and explosions. Acta Physicochem USSR 1946, 21, 577-628.  
(33) Zhang, Z.; Wu, Y. X.; Chen, D. G.; Shen, H. S.; Li, Z. S.; Cai, N. S.; et al. A semi-empirical NOx model for LES in pulverized coal air-staged combustion. Fuel 2019, 241, 402-409.  
(34) Stadler, H.; Toporov, D.; Förster, M.; Kneer, R. On the influence of the char gasification reactions on NO formation in flameless coal combustion. Combust. Flame 2009, 156, 1755-1763.  
(35) Xucong, Y.; Yanfen, L.; Yuqing, W.; Xinfei, C.; Xiaoqian, M.; et al. Research of Coupling Technologies on NOx Reduction in a Municipal Solid Waste Incinerator. Fuel 2022, 314, No. 122769, DOI: 10.1016/j.fuel.2021.122769.  
(36) Lin, T.; Ma, X. Q.; Liao, Y. F.; Dai, T. H. Co-disposal technology for sludge and municipal solid waste based on SNCR optimization. Energy 2024, 292, No. 130582.  
(37) Yang, T.; Xia, X.; Zhang, P. Vortex-dynamical interpretation of anti-phase and in-phase flickering of dual buoyant diffusion flames. Phys. Rev. Fluids 2019, 4 (5), No. 53202.  

(38) Xia, X.; Zhang, P. A vortex-dynamical scaling theory for flickering buoyant diffusion flames. J. Fluid Mech. 2018, 855, 1156-1169.

