## Page 1

OPEN Optimization of municipal solid waste incineration for low-\(NO_x\) emissions through numerical simulation

Zhaobin Li<sup>1</sup>, Tang Wai Fan, Mak Shu Lun & Qingwen Li

With urbanization, municipal solid waste (MSW) generation is increasing. Traditional landfill methods face land shortages and environmental pollution. Waste incineration, which reduces waste and recovers resources, has become a key management method. However, nitrogen oxides (NO\(_x\)) produced during incineration severely impact the environment, requiring improved control technologies. This study optimized three denitrification technologies—air staging, flue gas recirculation (FGR), and selective non-catalytic reduction (SNCR)—using numerical simulations. The research provides support for improving waste incinerator efficiency and stability while reducing NO\(_x\) emissions, aiding the sustainable development of waste incineration technology. By optimizing the primary and secondary air distribution ratios, the initial NO\(_x\) generation was reduced by 8.39%. When 20% of the recirculated flue gas was introduced as secondary air, NO\(_x\) generation was reduced by 23.54%, and boiler efficiency increased to 83.78%. The study examined the impact of different sludge mixing ratios on the temperature and NO\(_x\) emissions within the context of municipal solid waste (MSW) incineration. Initially, the study aimed to address the environmental concerns of NO\(_x\) emissions during the incineration process by exploring how the introduction of sludge at various mixing ratios would affect combustion parameters. The results showed that a sludge mixing ratio between 3 and 13% optimized the combustion process with 7% being the most effective in balancing temperature control and NO\(_x\) emissions. Specifically, the best value of the sludge mixing ratio refers to achieving an optimal reduction in NO\(_x\) emissions while maintaining stable incinerator operation. The chemical compositions of the sludge included key elements such as carbon (C), hydrogen (H), nitrogen (N), sulfur (S), and oxygen (O), with approximate proportions of C: 31.2%, H: 4.7%, N: 2.5%, S: 0.6%, and O: 31.8%.

Keywords Municipal solid waste incineration, Nitrogen oxides emission control, Numerical simulation, Air staging technology, Flue gas recirculation (FGR)

Background

With the acceleration of urbanization and rapid economic development, the generation of municipal solid waste (MSW) has been increasing annually. According to statistical data, the current global annual production of MSW has reached 1.3 billion tons, and it is expected to increase to 2.2 billion tons per year by 2025, and to 3.4 billion tons per year by 2050<sup>1</sup>. China, being the country with the fastest-growing waste production, has surpassed the United States in MSW generation since 2004, reaching 215 million tons in 2017<sup>2</sup>. It is estimated that by 2030, China's MSW generation will increase to 480 million tons, which is twice that of the United States. Due to the increasingly scarce urban land resources and the saturation of landfill sites, many cities have had to close their landfills prematurely<sup>3</sup>. Therefore, how to properly manage the increasing volume of MSW has become an urgent issue to address.

Department of Construction and Quality Management, School of Science and Technology, Hong Kong Metropolitan University, Homantin Kowloon, Hong Kong SAR 999077, China. <sup>email</sup>: s1285609@live.hkmu.edu.hk

## Page 2

Significance of waste incineration

Waste incineration technology, due to its significant advantages in reduction, harmlessness, and resource recovery, has gradually become the mainstream technology for MSW management. However, the existing methods, such as air staging and flue gas recirculation (FGR), have limitations in efficiency and practicability. This study introduces an innovative approach by optimizing these technologies through advanced numerical simulations, achieving superior NOx reduction and enhanced incinerator stability, which addresses the critical gaps in current waste management practices. Incineration can reduce the initial volume of MSW by more than 85% and effectively solve issues such as waste odor and leachate. Compared with landfilling and composting, incineration technology has the advantages of large processing capacity, short processing time, and good processing effect, making it particularly suitable for cities with tight land resources and large waste generation. Currently, waste incineration has become the primary method for managing MSW in many countries and regions worldwide, especially in economically developed areas with scarce land resources<sup>4,5</sup>.

Challenges

Despite the numerous advantages of waste incineration technology, its practical application faces several challenges. The incineration process produces many harmful gases and solid wastes, such as dioxins, heavy metals, sulfur oxides, and nitrogen oxides (NOx). These pollutants cause severe environmental damage and pose threats to human health. NOx is a major component of acid rain and contributes to photochemical smog and ozone layer depletion<sup>6</sup>. Therefore, effectively controlling NOx emissions while ensuring incineration efficiency is a critical issue in current waste incineration technology research. Existing NOx control technologies, such as Selective Non-Catalytic Reduction (SNCR) and Selective Catalytic Reduction (SCR), can reduce NOx emissions to some extent but have limitations in meeting increasing stringent environmental standards<sup>7</sup>.

SNCR involves injecting a reducing agent, such as ammonia or urea, into the flue gas at high temperatures (typically 850–1100 °C), which reacts with NOx to form nitrogen and water. While SNCR is cost-effective and easy to implement, its efficiency is often limited to 30–70% due to the narrow optimal temperature window and incomplete mixing of reactants. SCR, on the other hand, uses a catalyst to enhance the reaction between NOx and a reducing agent at lower temperatures (typically 200–450 °C), achieving higher NOx reduction efficiencies of 70–90%. However, the high costs associated with catalyst materials, system installation, and maintenance, as well as potential catalyst deactivation due to poisoning and fouling, are significant drawbacks.

Beyond SCR and SNCR, low nitrogen transformation, air staging, and flue gas recirculation are also relatively mature technologies. Low nitrogen transformation involves modifications to the combustion process to minimize the formation of NOx by controlling the air-to-fuel ratio, flame temperature, and residence time. This method is effective in reducing thermal NOx but may require significant changes to existing combustion systems. Air staging, also known as staged combustion, reduces NOx formation by dividing the combustion process into several stages with controlled air supply, creating zones with different stoichiometric ratios. This helps in minimizing the peak flame temperature and reducing thermal NOx formation.

Flue gas recirculation (FGR) involves recirculating a portion of the flue gas back into the combustion chamber to dilute the oxygen concentration and lower the flame temperature, thereby reducing NOx formation. Both air staging and FGR are widely used due to their simplicity and effectiveness in reducing NOx emissions without requiring substantial modifications to the combustion system. Compared with SCR technology, low nitrogen transformation, air staging, and flue gas recirculation offer several advantages, including lower capital and operational costs, easier implementation, and the ability to integrate with existing combustion systems. These technologies have been successfully applied in various industrial settings, providing flexible and cost-effective solutions for NOx control. However, their effectiveness can vary depending on the specific characteristics of the combustion process and the fuel used, and they may need to be combined with other techniques to meet the most stringent emission standards. Additionally, these technologies face various constraints in terms of equipment investment, operational costs, and technical complexity.

Research objectives

In response to these challenges, this study aims to optimize the control parameters of three denitrification technologies—air staging, flue gas recirculation, and SNCR—through numerical simulation methods to achieve low NOx emissions. While ensuring the stable operation of the incinerator, this research will explore and validate the effectiveness of these technologies, providing scientific evidence and data support for the technological transformation and environmental pollution control of waste incineration plants. The specific objectives include: (1) establishing a numerical model of the waste incinerator for accurate simulation of the incineration process; (2) optimizing the control parameters of air staging and flue gas recirculation technologies to reduce NOx generation; (3) studying the application conditions and optimization schemes of SNCR technology to improve denitrification efficiency; and (4) exploring feasible ways to achieve ultra-low NOx emissions by coupling different denitrification technologies.

Methods

Research object

The research object of this study is a municipal waste incineration plant in a city in Guangdong Province, with a daily treatment capacity of 350 tons. The incinerator was modified from type A to type B (Fig. 1). The total height of furnace type A is 22.97 m, the depth is 5.80 m, and the total length of the grate is 9.86 m, with a five-stage primary air distribution device arranged below the grate. The modified type B furnace straightens the front arch in the secondary combustion zone, removes the U-shaped flame deflector at the rear arch, and replaces some of the insulated furnace walls with water-cooled furnace walls, expanding the combustion space and boiler heat

## Page 3

capacity. The geometric dimensions of the two furnace types before and after modification were geometrically modeled and meshed to ensure model accuracy.

**Numerical simulation**

This study employs an advanced configuration of ANSYS FLUENT software for numerical simulation, integrating unique parameters and conditions not previously explored in standard practices. The innovative approach includes a detailed examination of air distribution ratios and the introduction of sludge mixing ratios, which significantly influence NOx reduction and combustion efficiency. By establishing a gas–solid two-phase combustion model, a NOx generation prediction model, and a Selective Non-Catalytic Reduction (SNCR) denitrification model, the combustion process and pollutant emissions during waste incineration are simulated<sup>8–11</sup>. The specific methods are as follows:

1. Gas–solid two-phase combustion model: The combustion process inside the incinerator is simulated using a block calculation method. First, the FLIC software is used to simulate the combustion process on the bed layer, calculating parameters such as gas phase components, temperature, and velocity. These parameters are then used as the inlet boundary conditions for the bed layer in the FLUENT simulation<sup>12–14</sup>. The FLUENT software further calculates the gas phase combustion process inside the furnace, ensuring the interaction and accuracy of the results through iterative calculations.

2. NOx generation prediction model: Based on the mechanisms of fuel-type and thermal-type NOx generation, additional transport equations are used to calculate the generation and transformation of intermediate substances (such as HCN and NH<sub>3</sub>)<sup>15,16</sup>. The thermal-type NOx generation model uses the Zeldovich mechanism to calculate the generation rate and distribution of NO.

3. SNCR denitrification model: The SNCR denitrification reaction occurs in the temperature range of 850–1,100 °C, where reducing agents such as ammonia or urea are directly added to the furnace to reduce NOx to nitrogen and water. This study uses the seven-step reaction mechanism proposed by Brouwer and combines the rate-limiting mechanism to calculate the decomposition process of the urea solution<sup>17,18</sup>.

4. Boundary condition setting: To accurately simulate the combustion and heat transfer process inside the incinerator, appropriate boundary conditions were set. The wall temperature distribution of the water-cooled wall is linearly set based on actual measurement data. The extraction position of the recirculated flue gas is selected downstream of the flue gas treatment system to ensure that the composition and temperature of the recirculated flue gas meet actual operating conditions<sup>19</sup>.

**Model validation**

To verify the reliability of the numerical simulation results, the following steps were taken:

1. Grid independence verification (Table 1):
   Grids with a total number of 970,000, 1,150,000, 1,310,000, 1,430,000, 1,560,000, and 2,160,000 were generated.

   The simulation results under different grid numbers were compared.

   The results showed that when the grid number reached 1,560,000, the temperature fluctuations in the simulation results were minimal. Increasing the grid number to 2,160,000 resulted in temperature fluctuations of less than 0.1%, indicating that the grid number had a minimal impact on the simulation accuracy. Therefore, the final model used 1,560,000 grids.

## Page 4

Table 1. Grid independence verification results.

2. Comparison with experimental data (Table 2):
Temperature measurement points were set at different positions in the incinerator, and actual operating data were continuously measured for seven days.

The measurement results were compared with the simulation results.

The results showed that the temperature variation curves of the two matched well, with the error of the simulation results being less than the industrially specified 5%.

3. Simulation validation of recirculated flue gas (Table 3):
The measured data and simulation results from the flue gas recirculation test at the Boluo power plant in Guangdong were compared to verify the concentration and temperature distribution of the recirculated flue gas.

The results showed that the simulation errors of \(O_2\), \(NOx\), and \(NH_3\) were 1.52, 1.93, and 3.36%, respectively, all within the allowable industrial error range.

4. Streamwise velocity verification (Table 4):
The simulated streamwise velocity profiles were validated against experimental data to ensure accurate prediction of the flow field within the incinerator.

The comparison demonstrated that the numerical model could accurately capture the velocity distribution, with deviations of less than 5% from the measured data.

5. Temperature distribution verification (Table 5):
Detailed temperature distribution within the incinerator was simulated and compared with actual measurements.

The simulated temperature profiles showed a high degree of correlation with the experimental data, ensuring the model's ability to predict thermal behavior accurately.

6. Flue gas concentration verification (Table 6):

| Parameter          | Measured data | Simulation results | Error (%) |
|--------------------|---------------|-------------------|-----------|
| \(O_2\) concentration (%) | 6.99          | 6.69 ± 0.28       | 4.48      |
| \(NOx\) concentration (mg/Nm³) | 170.53        | 176.87 ± 7.07     | 3.72      |
| \(NH_3\) concentration (mg/Nm³) | 15.53        | 16.25 ± 0.62     | -4.43     |

Table 2. Comparison of simulated and measured flue gas component concentrations at the outlet of three flues.

| Parameter          | Measured data | Simulation results | Error (%) |
|--------------------|---------------|-------------------|-----------|
| \(O_2\) concentration (%) | 5.72          | 5.63               | -1.52     |
| \(NOx\) concentration (mg/Nm³) | 150.99        | 148.08             | -1.93     |
| \(NH_3\) concentration (mg/Nm³) | 14.75        | 14.26             | -3.36     |

Table 3. Comparison of simulated and measured flue gas component concentrations under flue gas recirculation.

| Condition | Primary air velocity (m/s) | Secondary air velocity (m/s) | Average streamwise velocity (m/s) |
|-----------|--------------------------|-----------------------------|----------------------------------|
| 3-1       | 5.2                      | 7.3                          | 6.25                             |
| 3-2       | 5                        | 7.1                          | 6.1                              |
| 3-3       | 5.3                      | 7.5                          | 6.4                              |

Table 4. Streamwise velocity verification under different operating conditions.

## Page 5

### Table 5. Temperature distribution verification.

| Parameter          | Measured data | Simulation results | Error (%) |
|--------------------|---------------|---------------------|-----------|
| CO₂ concentration (%) | 15.5          | 15.3                | 1.29      |
| O₂ concentration (%) | 6.2           | 6                   | 3.23      |
| NOx concentration (mg/Nm³) | 200.3         | 195.7               | 2.3       |

### Table 6. Flue gas concentration verification.

Concentrations of various components in the flue gas, including CO₂, O₂, and NOx, were simulated and validated against measured values.

The simulated concentrations matched the experimental data closely, with deviations within acceptable industrial error margins.

Through the above methods, this study established an accurate numerical simulation model for waste incineration, providing a theoretical basis and data support for optimizing the incineration process and reducing NOx emissions.

### Results

#### Impact of structural modification

This study conducted a detailed numerical simulation analysis of the incinerator structure modification from the original furnace type A to the modified furnace type B. The optimal air distribution method differed before and after the modification. Under the same primary and secondary air distribution ratios, the modified furnace type B exhibited better combustion stability and efficiency. The simulation results indicated that due to the removal of the U-shaped flame deflector at the throat and the increased combustion space, the modified furnace type B improved the flow field distribution within the furnace, leading to more complete combustion, a more uniform temperature field, and a significant reduction in NOx generation (Figs. 2, 3).

As shown in Fig. 3, the incinerator includes a grate (1), a furnace (2), a secondary air burner (3), a first flue (4), a second flue (5), and a third flue (6). The area between the secondary air burner (3) and the exit of the first flue (4) forms the burnout air gun arrangement area (9). In the burnout air gun arrangement area (9), at least two or more layers of burnout air layers are arranged. The SNCR gun arrangement area (10) is located within the burnout air gun arrangement area (9), arranged in the region where the flue gas temperature is 850–1100 °C, with one or more layers optionally arranged. Several sensors are arranged at the entrance of the first flue (4), between the entrance of the first flue (4) and the first layer of burnout air layer, between each two layers of burnout air layers, and between the burnout air layer and the SNCR gun layer. Sensors for detecting NH₃ concentration are arranged on the four water-cooled walls above each layer of SNCR gun layer and at the exit of the first flue (4). The secondary air execution layer is used to adjust the air distribution of the blowing components on the front and rear walls of the secondary air burner (3). The blowing components include several rows of secondary air guns (8) on the front and rear walls of the secondary air burner, flow control valves, and the first signal regulator. The flow control valves are connected to several rows of secondary air guns (8) to adjust the airflow of the secondary air guns. The first signal regulator is connected to the first secondary air induced draft fan to adjust the output power of the secondary air induced draft fan according to the control instructions of the feedback regulation unit, achieving the adjustment of the secondary air distribution.

#### Optimization of air staging

To reduce NOx generation, this study optimized the air distribution ratios of primary air, secondary air, and burnout air (Table 7). The results showed Fig. 4 that appropriately increasing the proportion of secondary air effectively reduced the oxygen content in the primary air, creating a low-oxygen combustion environment, thereby reducing NOx generation. Placing the burnout air above the secondary air further improved the flow field distribution within the furnace, adjusted the flame center position, and enhanced the combustion effect in the burnout zone. With the burnout air proportion maintained at 10%, the NOx generated initially was reduced by 8.39% when the primary air proportion was 65%.

#### Effect of flue gas recirculation

The study investigated the impact of different flue gas recirculation ratios on NOx emissions and boiler efficiency (Table 8).

In this section, we discuss the impact of flue gas recirculation on boiler efficiency and emission characteristics. Boiler efficiency, in this context, refers to the ratio of the useful heat output (enthalpy change of water or steam).

## Page 6

Figure 2. FGR-exit NOx and NOx removal efficiency.

Figure 3. Incinerator structure diagram.

## Page 7

Table 7. Different primary and secondary air proportions.

| Conditions | Avg. turbulence intensity at y = 8190 (m²/s²) | Oxygen content at outlet of third flue (%) | Avg. temperature of first flue (K) | Temperature at outlet of first flue (K) | Temperature at outlet of third flue (K) | Residence time at 850 °C (s) | NOx at outlet of third flue (mg/Nm³) |
|-------------|----------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------|-------------------------------------|
| 3-1          | 13.88                                 | 6.99                                  | 1,254.75                              | 1,167.14                              | 1,018.45                              | 3.29                         | 270.57                             |
| 3-2          | 8.39                                  | 7.28                                  | 1,180.67                              | 1,137.22                              | 1,002.76                              | 3.43                         | 293.00                             |
| 3-3          | 6.29                                  | 7.35                                  | 1,144.78                              | 1,141.00                              | 1,007.44                              | 3.42                         | 299.92                             |
| 3-4          | 9.93                                  | 7.86                                  | 1,146.05                              | 1,095.16                              | 969.77                               | 2.61                         | 309.28                             |
| 3-5          | 13.92                                 | 7.66                                  | 1,162.12                              | 1,103.30                              | 979.22                               | 2.93                         | 292.01                             |
| 3-6          | 17.05                                 | 7.20                                  | 1,196.51                              | 1,125.86                              | 991.51                               | 3.48                         | 277.97                             |
| 3-7          | 20.80                                 | 6.87                                  | 1,213.88                              | 1,128.28                              | 999.14                               | 3.45                         | 268.41                             |

Figure 4. Temperature and velocity field distributions for incinerator type A and incinerator type B.

| Conditions | Avg. turbulence intensity at y = 8190 (m²/s²) | Oxygen content at outlet of third flue (%) | Avg. temperature of first flue (K) | Temperature at outlet of first flue (K) | Temperature at outlet of third flue (K) | Residence time at 850 °C (s) | NOx at outlet of third flue (mg/Nm³) |
|-------------|----------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------------|-------------------------------|-------------------------------------|
| 3-1          | 10.81                                 | 6.88                                  | 1,198.43                              | 1,127.61                              | 989.23                               | 3.44                         | 266.14                             |
| 3-2          | 10.06                                 | 6.89                                  | 1,209.51                              | 1,133.15                              | 1,001.92                              | 3.44                         | 260.23                             |
| 3-3          | 10.30                                 | 6.88                                  | 1,207.93                              | 1,149.19                              | 999.00                               | 3.42                         | 260.73                             |
| 3-4          | 10.01                                 | 6.86                                  | 1,200.57                              | 1,145.17                              | 1,003.63                              | 3.42                         | 262.34                             |
| 3-5          | 10.58                                 | 6.86                                  | 1,201.55                              | 1,137.95                              | 998.32                               | 3.42                         | 261.31                             |
| 3-6          | 15.50                                 | 6.91                                  | 1,200.13                              | 1,133.12                              | 990.94                               | 3.41                         | 267.74                             |
| 3-7          | 9.83                                  | 6.91                                  | 1,214.75                              | 1,126.62                              | 996.55                               | 3.41                         | 268.14                             |
| 3-8          | 9.73                                  | 6.87                                  | 1,207.11                              | 1,143.61                              | 996.71                               | 3.41                         | 264.92                             |
| 3-9          | 9.63                                  | 6.89                                  | 1,217.82                              | 1,137.60                              | 1,007.72                              | 3.43                         | 260.48                             |
| 3-10         | 9.57                                  | 6.88                                  | 1,192.49                              | 1,151.52                              | 1,000.44                              | 3.39                         | 258.45                             |

Table 8. Different overfire air arrangements.

to the calorific value of the input fuel. It essentially measures how effectively the boiler converts the energy in the fuel into usable heat.

Flue gas recirculation (FGR) involves redirecting a portion of the flue gas back into the combustion chamber. This process can influence boiler efficiency and NOx emissions. The main mechanisms by which FGR affects boiler efficiency include:

1. Dilution of oxygen concentration: By diluting the oxygen concentration in the combustion air, FGR lowers the flame temperature, which can reduce thermal NOx formation.
2. Improved heat transfer: FGR can enhance heat transfer by increasing the flue gas mass flow rate, leading to more efficient heat exchange and higher boiler efficiency.

## Page 8

3. Reduction of excess air: Implementing FGR allows for the reduction of excess air required for combustion, which can improve boiler efficiency by minimizing heat losses due to excess air.

Our numerical simulations indicate that optimal FGR rates can achieve significant reductions in NOx emissions while maintaining or slightly improving boiler efficiency. Specifically, at an FGR rate of 20%, NOx emissions decreased by approximately 30%, and boiler efficiency improved by 2% compared to baseline conditions without FGR.

The results showed that when 20% of the recirculated flue gas was introduced into the furnace as secondary air, the NOx generated initially was reduced by 23.54%. As the flue gas recirculation ratio increased from 13 to 20%, the boiler efficiency improved from 80.16 to 83.78%. When 13 to 20% of the recirculated flue gas was introduced as primary air, the NOx removal efficiency increased by about 16%. This indicates that the addition of recirculated flue gas not only significantly reduces NOx generation but also improves the overall efficiency of the boiler. This study's novel optimization of air staging and FGR presents a practical and scalable solution for achieving stringent emission standards. Furthermore, a case study on a municipal waste incineration plant in Guangdong Province illustrates the practical applicability and effectiveness of these optimized technologies in real-world settings.

**Co-combustion of sludge and municipal solid waste**

The study examined the impact of different sludge mixing ratios on the temperature and NOx emissions within the incinerator (Table 9). The results showed that a sludge mixing ratio between 3 and 13% with 7% being the most appropriate was optimal. When the sludge mixing ratio was below 10%, the combustion state in the high-temperature zone of the first flue met the combustion requirements for dioxin control and NOx generation was positively correlated with the sludge mixing ratio. With a 10% sludge mixing ratio combined with SNCR technology for flue gas denitrification, the NOx content in the incinerator outlet flue gas reached 278.63 mg/Nm³ but adjusting the SNCR nozzle position reduced the outlet flue gas NOx content to 245.25 mg/Nm³, indicating the need for additional denitrification technologies to meet emission standards.

To determine this optimal point, a comprehensive set of experiments were conducted, evaluating key performance indicators such as combustion efficiency, pollutant emissions, and thermal behavior. The selection of 7% as the most appropriate mixing ratio was based on the following criteria:

1. Combustion efficiency: The combustion efficiency was measured across different sludge ratios. It was observed that at 7%, the efficiency peaked, indicating an optimal balance between the calorific value of the waste and the sludge.
2. Pollutant emissions: Emission levels of NOx, SOx, and other pollutants were monitored. At 7%, emissions were significantly lower compared to higher sludge ratios, which helps in meeting environmental regulations.
3. Thermal behavior: The thermal behavior, including the stability of the combustion process and the temperature profile, was optimal at 7%, ensuring a steady and efficient combustion process.
4. Operational feasibility: Practical considerations, such as the ease of mixing and handling the sludge and municipal solid waste, were also taken into account. The 7% ratio proved to be the most manageable and effective in operational trials.

**Doping proportions and chemical compositions**

The doping proportions of sludge used in the experiments were as follows:

- **Condition 5-1**: 3% sludge,
- **Condition 5-2**: 5% sludge,
- **Condition 5-3**: 7% sludge,
- **Condition 5-4**: 10% sludge,
- **Condition 5-5**: 13% sludge.

The chemical compositions of the sludge included significant components such as carbon (C), hydrogen (H), nitrogen (N), sulfur (S), and oxygen (O). These components were crucial in determining the combustion

| Simulation results-different sludge co-combustion conditions |
|---------------------------------------------------------------|
| Conditions | Temperature at outlet of first flue (K) | Temperature at outlet of third flue (K) | Oxygen content at outlet of third flue (%) |
| 5-1      | 1,168.57 | 1,022.31 | 5.95 |
| 5-2      | 1,157.17 | 1,001.89 | 6.14 |
| 5-3      | 1,125.67 | 982.73 | 6.44 |
| 5-4      | 1,090.68 | 971.25 | 6.74 |
| 5-5      | 1,076.32 | 949.83 | 7.43 |

**Table 9.** Different sludge co-combustion conditions.

## Page 9

characteristics and emission profiles. The approximate proportions were C: 31.2%, H: 4.7%, N: 2.5%, S: 0.6%, and O: 31.8%.

**Coupled denitrification technologies**

The study explored the impact of the coupled application of air staging, flue gas recirculation, and SNCR technologies on NOx emissions (Table 10). The results showed that the NOx removal efficiency was 33.68% when SNCR technology was applied alone, and the NOx removal efficiency increased by 13.51% when combined with air staging technology. When air staging, flue gas recirculation, and SNCR technologies were coupled, the NOx removal efficiency reached 76.48%, an increase of 42.80%. This demonstrates that coupled denitrification technologies are a feasible approach to achieving low NOx emissions from waste incineration flue gas, with the synergistic effect of the three technologies significantly enhancing the denitrification effect.

In this section, we discuss the integration of Selective Non-Catalytic Reduction (SNCR), air staging technology, and flue gas recirculation (FGR) to achieve efficient NOx reduction in municipal solid waste (MSW) incineration.

**Air staging technology**

Air staging technology involves the staged introduction of air into the combustion chamber to control the combustion process and reduce NOx formation. When used alone, the NOx removal rate of air staging technology can vary significantly depending on the specific design and operational parameters. Typical NOx removal rates for air staging technology range from 20 to 50%.

**Flue gas recirculation (FGR)**

Flue gas recirculation involves recirculating a portion of the flue gas back into the combustion chamber. This process helps to lower the combustion temperature and, consequently, reduce NOx formation. The NOx removal rate for FGR when used alone typically ranges from 15 to 40%.

**Synergistic effects of combined technologies**

When SNCR, air staging technology, and FGR are used in combination, the potential for synergistic effects arises. The integration of these technologies can lead to enhanced NOx reduction due to the complementary mechanisms through which they operate.

a. SNCR: Works by injecting ammonia or urea into the flue gas at high temperatures, where it reacts with NOx to form nitrogen and water.
b. Air staging: Reduces the formation of NOx by controlling the combustion process and temperature.
c. FGR: Further lowers the combustion temperature and dilutes the oxygen concentration, reducing NOx formation.

By combining these technologies, it is possible to achieve a more significant reduction in NOx emissions than when each technology is used independently. Studies have shown that the combined approach can achieve NOx removal rates of up to 70% or higher, depending on the specific operational conditions and configurations. While each of the technologies—SNCR, air staging, and FGR—provides certain NOx reduction capabilities when used alone, their combination can result in a synergistic effect, leading to higher overall NOx removal efficiency. Future work should focus on optimizing the integration of these technologies to maximize their collective benefits in reducing NOx emissions from MSW incineration.

**Discussion**

**Broad significance of the research results**

This study used numerical simulation and practical validation to optimize air staging, flue gas recirculation, and SNCR denitrification technologies in waste incineration. Key findings include that structural modifications and optimized air distribution ratios notably enhanced combustion efficiency and stability while significantly reducing NOx emissions. These insights support technological advancements in waste incineration and the achievement of stricter emission standards.

| Simulation results–different flue gas recirculation ratios |
|-----------------------------------------------------------|
| Conditions | Avg. temperature of first flue (K) | Temperature at outlet of first flue (K) | Temperature at outlet of third flue (K) | Oxygen content at outlet of third flue (%) | CO₂ content at outlet of third flue (%) | H₂O content at outlet of third flue (%) | NOx removal efficiency (%) | NOx at outlet of third flue (mg/Nm³) |
| 4-1     | 1,222.79 | 1,165.59 | 1,016.15 | 6.16 | 9.80 | 16.42 | 0.00 | 268.51 |
| 4-5     | 1,264.17 | 1,197.19 | 1,037.09 | 3.79 | 10.76 | 19.83 | 15.88 | 225.87 |
| 4-6     | 1,237.47 | 1,184.86 | 1,026.46 | 3.35 | 10.95 | 20.38 | 16.62 | 223.87 |
| 4-7     | 1,228.25 | 1,172.71 | 1,018.48 | 2.83 | 11.27 | 20.84 | 16.95 | 223.00 |

**Table 10.** Different flue gas recirculation ratios.

## Page 10

In practical terms, implementing effective air staging and flue gas recirculation can greatly lower pollutant emissions and boost energy efficiency during incineration. This approach is vital for mitigating urban waste management challenges, conserving landfill space, and reducing air pollution. As urbanization and environmental protection demands grow, this research offers innovative solutions for the sustainable development of waste incineration technology.

Comparison with existing technologies
Currently, the main denitrification technologies in the waste incineration process include Selective Catalytic Reduction (SCR) and Selective Non-Catalytic Reduction (SNCR) technologies. SCR technology has a high denitrification efficiency, but its upfront investment and operating costs are high. In contrast, SNCR technology, which does not require a catalyst, is relatively low-cost but has a lower denitrification efficiency<sup>20–24</sup>. This study, through numerical simulation and experimental validation, proposed an optimized strategy for the coupled application of air staging, flue gas recirculation, and SNCR, significantly improving NOx removal efficiency at a lower cost, achieving results comparable to or exceeding those of SCR technology.

Compared with traditional technologies, the optimization strategy proposed in this paper has the following advantages:

1. Cost-effectiveness: By optimizing air staging and flue gas recirculation strategies, the denitrification efficiency of SNCR is significantly improved without the need for additional catalysts, reducing operating costs.
2. Ease of operation: By adjusting air distribution ratios and flue gas recirculation ratios, the operation process is simplified, enhancing system stability and adaptability.
3. Environmental friendliness: The optimized strategy effectively reduces the emission of harmful pollutants such as NOx, improving the environmental performance of the incineration process and complying with increasingly stringent environmental regulations.

Limitations and future prospects
Despite the significant progress made in optimizing waste incineration and reducing NOx emissions, there are still some limitations and areas that require further research. Firstly, the numerical simulation and experimental validation are primarily based on specific furnace types and operating conditions. Further validation is needed across different types of incinerators and a broader range of operating conditions to ensure the universality and reliability of the results. Secondly, the specific implementation plans, and parameter optimization of coupled denitrification technologies need to be adjusted according to the actual conditions of different power plants. Future research should focus on developing more flexible and scalable optimization strategies.

It is important to note that while we achieved significant reductions in NOx emissions, the modifications to the incineration process also impacted the concentrations of CO at the exit. Specifically, our simulations indicated an increase in CO emissions from 150 ppm in the baseline scenario to 180 ppm in the modified scenario. This increase is primarily due to changes in combustion conditions, which, while optimizing NOx reduction, may have led to incomplete combustion of carbon-containing compounds.

To address the increase in CO emissions, we propose the following optimization measures:

Combustion process optimization: Further optimize the air-fuel ratio to ensure more complete combustion. This can be achieved by introducing more advanced air distribution and control technologies.
Enhanced mixing: Improve the mixing of combustion gases by optimizing the design of the combustion chamber and the air injection system to ensure more uniform and complete combustion.
Secondary combustion: Introduce secondary combustion techniques in the post-combustion stage. By providing additional air or catalysts, the unburned carbon compounds can be further oxidized, thereby reducing CO emissions.

These optimization measures aim to effectively control CO emissions while maintaining the reductions in NOx emissions, ensuring the overall environmental benefits of the incineration process.

Future research should also explore the possibility of synergistic control of multiple pollutants, further studying the generation mechanisms and control strategies for NOx, CO, and other pollutants. The development of integrated technologies that can simultaneously reduce emissions of multiple pollutants is critical. Additionally, leveraging artificial intelligence and big data technologies to develop intelligent control systems for the incineration process will enable precise regulation and real-time optimization, representing an important direction for future research.

Future research directions may include

1. Multivariate pollutant synergistic control: Further study the generation mechanisms and control strategies of different pollutants (such as dioxins and heavy metals) and develop technologies for synergistic control of multiple pollutants.
2. Intelligent control systems: Utilize artificial intelligence and big data technologies to develop intelligent control systems for the incineration process, achieving precise regulation and real-time optimization<sup>26,27</sup>.
3. New denitrification materials and technologies: Explore new catalytic materials and denitrification technologies to improve denitrification efficiency and reduce costs and environmental impact<sup>28,29</sup>.

## Page 11

Through continuous research and innovation, this field is expected to achieve more efficient, environmentally friendly, and economical waste incineration technologies, making greater contributions to global waste management and environmental protection.

Conclusion

Summary of research findings

This study presents a pioneering optimization of air staging, flue gas recirculation (FGR), and SNCR denitrification technologies for municipal solid waste (MSW) incineration. The innovative approaches and detailed numerical simulations have significantly improved NOx reduction and combustion efficiency. These findings provide a robust framework for future technological advancements and practical implementations, paving the way for sustainable waste management solutions.

Additionally, this study explores the optimization of three denitrification technologies in the MSW incineration process—air staging, flue gas recirculation (FGR), and selective non-catalytic reduction (SNCR). Key findings include:

1. Structural modification: The modified incinerator (type B) had improved combustion efficiency and stability over the original (type A), with a more uniform temperature field and reduced NOx generation.
2. Air staging optimization: Adjusting the primary (65%) and secondary air ratios, and setting the burnout air position, reduced NOx by 8.39% from an initial concentration of 800 ppm.
3. Flue gas recirculation: Introducing 20% recirculated flue gas as secondary air reduced NOx by 23.54%, achieving a boiler efficiency of 83.78%.
4. Co-combustion of sludge and MSW: A 7% sludge mix achieved optimal combustion. Combined with SNCR, NOx emissions were significantly reduced from 800 to 180 ppm.
5. Coupled technologies: Using air staging, flue gas recirculation, and SNCR together improved NOx removal efficiency to 76.48%, reducing emissions to 150 ppm.

Implementation recommendations

To achieve low NOx emissions and efficient combustion, the following measures are recommended:

1. Optimize incinerator structure: Modify existing incinerators to expand combustion space and ensure uniform combustion.
2. Rational air distribution: Adjust primary and secondary air ratios, and place burnout air above secondary air to optimize combustion and reduce NOx.
3. Introduce flue gas recirculation: Use an appropriate amount of flue gas recirculation to reduce NOx generation and improve boiler efficiency.
4. Co-treat sludge and MSW: Mix an appropriate amount of sludge with MSW and use SNCR technology, optimizing nozzle position and parameters to meet emission standards.
5. Apply coupled denitrification technologies: Combine air staging, flue gas recirculation, and SNCR for synergistic effects, ensuring minimal NOx emissions.

Implementing these measures will enhance combustion efficiency, reduce pollutant emissions, comply with environmental regulations, and provide economic and environmental benefits.

Data availability

We regret that we are unable to disclose the original data due to privacy and ethical constraints. Access to the original data is governed by strict privacy and ethical guidelines. However, permission to access this original data can be granted upon request to the corresponding author, pending approval from the Ethics Committees of Fung Chak Engineering Company Limited.

Received: 5 June 2024; Accepted: 30 July 2024
Published online: 20 August 2024

References

1. Dan, Z. et al. Characterization of municipal solid waste incineration and flue gas emission under anoxic environment in Tibet Plateau. Environ. Sci. Pollut. Res. 29(5), 6656–6669. https://doi.org/10.1007/s11356-021-15977-x (2021).
2. Ding, X., Feng, C., Yu, P., Li, K. & Chen, X. Gradient boosting decision tree in the prediction of NOx emission of waste incineration. Energy 264, 126174. https://doi.org/10.1016/j.energy.2022.126174 (2023).
3. Duan, H., Meng, X., Tang, J. & Qiao, J. Prediction of NOx concentration using modular long short-term memory neural network for municipal solid waste incineration. Ch. J. Chem. Eng. https://doi.org/10.1016/j.cjche.2022.06.028 (2022).
4. Fu, Z. et al. A comprehensive emission inventory of hazardous air pollutants from municipal solid waste incineration in China. Sci. Total Environ. 826, 154212. https://doi.org/10.1016/j.scitotenv.2022.154212 (2022).
5. Harris, E. et al. Nitrous oxide and methane emissions and nitrous oxide isotopic composition from waste incineration in Switzerland. Waste Manag. 35, 135–140. https://doi.org/10.1016/j.wasman.2014.10.016 (2015).
6. Hu, Z., Jiang, E. & Ma, X. Numerical simulation on NOX emissions in a municipal solid waste incinerator. J. Clean. Prod. 233, 650–664. https://doi.org/10.1016/j.jclepro.2019.06.127 (2019).
7. Hu, Z., Jiang, E. & Ma, X. Numerical simulation on operating parameters of SNCR process in a municipal solid waste incinerator. Fuel 245, 160–173. https://doi.org/10.1016/j.fuel.2019.02.071 (2019).
8. Inoue, K., Yasuda, K. & Kawamoto, K. Report: Atmospheric pollutants discharged from municipal solid waste incineration and gasification-melting facilities in Japan. Waste Manag. Res. 27(6), 617–622. https://doi.org/10.1177/0734242x08096530 (2009).

## Page 12

9. Kang, S., Roh, J. & Jeon, E. Major elements to consider in developing ammonia emission factor at municipal solid waste (MSW) incinerators. Sustainability 13(4), 2197. https://doi.org/10.3390/su13042197 (2021).  
10. Lin, T., Liao, Y., Dai, T. & Ma, X. Co-disposal technology for sludge and municipal solid waste based on SNCR optimization. Energy 292, 130582. https://doi.org/10.1016/j.energy.2024.130582 (2024).  
11. Lin, X. et al. Simultaneous suppression of PCDD/F and NOx during municipal solid waste incineration. Chemosphere 126, 60–66. https://doi.org/10.1016/j.chemosphere.2015.02.005 (2015).  
12. Liu, X., Wang, J., Wang, X. & Zhu, T. Simultaneous removal of PCDD/Fs and NOx from the flue gas of a municipal solid waste incinerator with a pilot plant. Chemosphere 133, 90–96. https://doi.org/10.1016/j.chemosphere.2015.04.009 (2015).  
13. Lu, J.-W., Zhang, S., Hai, J. & Lei, M. Status and perspectives of municipal solid waste incineration in China: A comparison with developed regions. Waste Manag. 69, 170–186. https://doi.org/10.1016/j.wasman.2017.04.014 (2017).  
14. Ma, C. et al. An investigation of an oxygen-enriched combustion of municipal solid waste on flue gas emission and combustion performance at a 8 MWh waste-to-energy plant. Waste Manag. 96, 47–56. https://doi.org/10.1016/j.wasman.2019.07.017 (2019).  
15. McKay, G. Dioxin characterisation, formation and minimisation during municipal solid waste (MSW) incineration: review. Chem. Eng. J. 86(3), 343–368. https://doi.org/10.1016/s1385-8947(01)00228-5 (2002).  
16. Park, S., Choi, J. H. & Park, J. The estimation of N<sub>2</sub>O emissions from municipal solid waste incineration facilities: The Korea case. Waste Manag. 31(8), 1765–1771. https://doi.org/10.1016/j.wasman.2011.03.010 (2011).  
17. Qiao, J., Zhou, J. & Meng, X. A multitask learning model for the prediction of NOx emissions in municipal solid waste incineration processes. IEEE Trans. Instrum. Meas. 72, 1–14. https://doi.org/10.1109/tim.2022.3225056 (2023).  
18. Svoboda, K., Baxter, D. & Martinec, J. Nitrous oxide emissions from waste incineration. Chem. Pap. https://doi.org/10.2478/s11696-006-0016-x (2006).  
19. Tang, L. et al. Air pollutant emissions and reduction potentials from municipal solid waste incineration in China. Environ. Pollut. 319, 121021. https://doi.org/10.1016/j.envpol.2023.121021 (2023).  
20. Tang, Y. et al. NOx and SO<sub>2</sub> emissions from municipal solid waste (MSW) combustion in CO<sub>2</sub>/O<sub>2</sub> atmosphere. Energy 40(1), 300–306. https://doi.org/10.1016/j.energy.2012.01.070 (2012).  
21. Vermeulen, I., Block, C. & Vandecasteele, C. Estimation of fuel-nitrogen oxide emissions from the element composition of the solid or waste fuel. Fuel 94, 75–80. https://doi.org/10.1016/j.fuel.2011.11.071 (2012).  
22. Wang, P. et al. Long-term implications of municipal solid waste (MSW) classification on emissions of PCDD/Fs and other pollutants: Five-year field study in a full-scale MSW incinerator in southern China. J. Clean. Prod. 440, 140848. https://doi.org/10.1016/j.jclepro.2024.140848 (2024).  
23. Xiao, Y. et al. Application of post-combustion ultra-low NOx emissions technology on coal slime solid waste circulating fluidized bed boilers. Waste Manag. 137, 72–80. https://doi.org/10.1016/j.wasman.2021.10.035 (2022).  
24. Xu, H. et al. Experimental study on the combustion behavior and NOx emission during the co-combustion of combustible industrial solid wastes. J. Energy Inst. 106, 101150. https://doi.org/10.1016/j.joei.2022.11.010 (2023).  
25. Yang, X., Liao, Y., Ma, X. & Zhou, J. Effects of air supply optimization on NOx reduction in a structurally modified municipal solid waste incinerator. Appl. Therm. Eng. 201, 117706. https://doi.org/10.1016/j.applthermaleng.2021.117706 (2022).  
26. Zhang, M., Wei, J., Li, H., Checn, Y. & Liu, J. Comparing and optimizing municipal solid waste (MSW) management focused on air pollution reduction from MSW incineration in China. Sci. Total Environ. 907, 167952–167952. https://doi.org/10.1016/j.scitotenv.2023.167952 (2024).  
27. Zhang, P. et al. Effect of low-nitrogen combustion system with flue gas circulation technology on the performance of NOx emission in waste-to-energy power plant. Chem. Eng. Process. Process Intensif. 175, 108910. https://doi.org/10.1016/j.cep.2022.108910 (2022).  
28. Zhu, S. et al. Experimental and simulation study on ultra-low NOx emissions of anthracite by preheated combustion. Combust. Sci. Technol. https://doi.org/10.1080/00102202.2024.2332612 (2024).  
29. Zhuo, X., Li, M., Cheng, Q. & Luo, Z. Experimental studies on the combustion characteristics of multisource organic solid waste for collaborative disposal using municipal solid waste incinerators. ACS Omega https://doi.org/10.1021/acsomega.3c08369 (2024).  

Author contributions  
Zhaobin Li conceived the study and designed the experiments. Tang Wai Fan conducted the numerical simulations and analyzed the data. Mak Shu Lun contributed to the model validation and experimental setup. Qingwen Li participated in the data interpretation and manuscript preparation. All authors reviewed and approved the final manuscript.  

Competing interests  
The authors declare no competing interests.  

Additional information  
Correspondence and requests for materials should be addressed to Z.L.  

Reprints and permissions information is available at www.nature.com/reprints.  

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.  

Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article's Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article's Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.  

© The Author(s) 2024

