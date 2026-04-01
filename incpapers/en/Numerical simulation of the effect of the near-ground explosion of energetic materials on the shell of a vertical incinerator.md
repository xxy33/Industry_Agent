## Page 1

Journal of Physics: Conference Series

PAPER • OPEN ACCESS

Numerical simulation of the effect of the near-ground explosion of energetic materials on the shell of a vertical incinerator

To cite this article: G R Jin et al 2023 J. Phys.: Conf. Ser. 2478 072018

View the article online for updates and enhancements.

You may also like

- Design of a Thermally Resistant and Safe Door for a Medical Waste Pyrolysis Incinerator in a Green Environment Aam Amaningsih Jumhur, Sirojuddin, Yermia Bima Garendi et al.

- Design of upi incinerator heat-electricity conversion system by applying classic rankine cycle Muhammad Maris Al Gifari, Sriyono and Apri Wiyono

- Value of the Ash Opacity on the Performance of Incinerator as a Result of System Variations F I Muhammad, D I Gita, D Pertiwi et al.

This content was downloaded from IP address 166.111.42.149 on 07/12/2024 at 09:35

## Page 2

Numerical simulation of the effect of the near-ground explosion of energetic materials on the shell of a vertical incinerator

G R Jin<sup>1,2</sup>, M R Wang<sup>1,2</sup>, L Chen<sup>1,2</sup>, J W Zhang<sup>1,2</sup>, W D He<sup>1,2</sup> and X Liao<sup>1,2</sup>

<sup>1</sup> School of Chemistry and Chemical Engineering, Nanjing University of Science and Technology, Nanjing, 210094, China
<sup>2</sup> Key Laboratory of Special Energy Materials (Nanjing University of Science and Technology), Ministry of Education, Nanjing 210094, China

E-mail:hewedong@njust.edu.cn

Abstract. In order to study the effect of the near-ground explosion of energetic materials (EMs) on the shell of a vertical incinerator, the effect of different explosion heights of EMs of 90 g TNT on the incinerator shell with different exhaust gas outlet diameters was numerically simulated in three dimensions using AUTODYN software. The simulation results showed that the maximum von Mises equivalent stress (mis. stress) of the shell occurred at the upper edge of the incinerator exhaust gas outlet. Furthermore, the maximum mis. stress of the shell increased with the decrease of the height from the TNT explosion center to the bottom of the shell and the increase of the exhaust gas outlet diameter of the incinerator. Importantly, the existence of the incinerator exhaust gas outlet and the constraint of the shell increased the critical height with the near-ground explosion effect compared to that of the unconstrained open environment (157 mm). The exhaust gas outlet diameter of the incinerator increased from 80 mm to 160 mm, and the critical height with near-ground explosion effect increased from 180 mm to 250 mm. In the design and application of vertical incinerators, the effect range of near-ground explosion can be reduced by reducing the diameter of the shell exhaust gas outlet and filling the bottom surface with a certain height of shock wave attenuation material.

1. Introduction
Energetic materials (EMs) have a limited storage and service life and become waste EMs at the end of their life. Generally, thousands to tens of thousands of tons of waste EMs are accumulated each year in a large military power. Safe and clean incineration is one of the important methods for the disposal of waste EMs [1-3]. As a controlled high-temperature thermal treatment technology, safe and clean incineration can achieve the reduction, recycling (waste heat utilization), and harmlessness of the waste EMs disposal process. Many developed countries, such as the United States [4,5] and South Korea [6,7], have adopted various types of incinerators for the disposal of waste EMs. It is necessary and efficient to establish a vertical incinerator for the disposal of small quantities of waste EMs in China.

Because of the explosive property, the waste EMs may explode near the bottom surface of the incinerator shell when entering the incinerator, which belongs to the near-ground explosion. Compared to the air explosion, the near-ground explosion could produce more complex and destructive shock

## Page 3

waves due to reflections from the ground and other effects [8]. The presence of near-ground explosion significantly increases the risk of the incineration process of EMs and places higher demands on the design and application of vertical incinerators for EMs. Therefore, it is necessary to study the effect of the near-ground explosion of energetic materials on the shell of a vertical incinerator.

Currently, several scholars have conducted studies related to the near-ground explosion of EMs. Xu et al [9] conducted an experimental study of the near-ground explosion of three explosives (composition B, RDX and aluminized explosive) in an open environment. Natural soil as the ground, the free-field shockwave, ground reflection shockwave and Mach wave of the near-ground explosion of explosives are measured and captured by pressure sensors and high-speed cameras respectively. The results show that after the explosion of explosives at a certain height above the ground, the explosion shock wave propagates outward as a spherical wave and generates the reflected wave after contact with the ground. The reflected wave gradually catches up with the initial excitation wave and generates the Mach wave below the intersection of the initial excitation wave and the reflected wave. The overpressure peaks of composition B explosive in air and ground were smaller than those of RDX and aluminized explosive. Li et al [10] conducted a two-dimensional numerical simulation of the TNT near-ground explosion using AUTODYN software to reveal the distribution law of shock wave overpressure. The two-dimensional model had three boundaries for the free outflow boundary and one boundary for the rigid ground, which was used to simulate the open environment. The simulation results showed that the velocity of the reflected wave was greater than that of the incident wave because the incident wave had a greater density and higher temperature after being reflected by the ground. In addition, with the decrease of the explosion height, the intersection of the initial shockwave, reflected wave and Mach wave (Mach triple-points) was closer to the vertical projection of the explosion center. Liao et al [11] performed two-dimensional numerical simulations of near-ground explosion of explosives with different charge shapes based on AUTODYN software. The two-dimensional model was the same as above and was also used to simulate the open environment. The simulation results demonstrated that the spherical charge and the cylindrical charge with the length-diameter ratio of 1 had the maximum height of Mach triple-points. The larger the length-diameter ratio of cylindrical charge, the smaller the height of Mach triple-points. The above studies were carried out in an open environment, and there has been no research on the near-ground explosion with shell constraints.

Previously, we performed a three-dimensional numerical simulation of the stress response of a vertical incinerator with an exhaust gas outlet under explosion load by AUTODYN software. The simulation results indicated that the exhaust gas outlet disrupted the continuity of the shell, and stress concentration occurred near the outlet, with the maximum mis. stress occurring at the upper edge of the outlet. As the diameter of the exhaust gas outlet increased, the center of the exhaust gas outlet was closer to the top cover of the shell, and the TNT explosion was closer to the exhaust gas outlet, the stress concentration on the upper edge of the outlet became more serious [12]. However, the effect of TNT near-ground explosion on incinerator shells with different exhaust gas outlet diameters was not considered in this study.

Therefore, the near-ground explosion of EMs with shell constraint was studied in this paper. A three-dimensional numerical simulation of the explosion of TNT (typical EMs) at different heights from the bottom surface in a vertical incinerator with an exhaust gas outlet was performed using AUTODYN software. The effects of TNT explode at different heights on the internal pressure of the shell, the maximum stress of the shell bottom and the maximum stress of the shell with different exhaust gas outlet diameter was studied, which provides a theoretical basis for the design and application of vertical incinerator with EMs.

## Page 4

2. Numerical simulation

2.1. Vertical incinerator shell parameters

The vertical incinerator shell for numerical simulation in this paper is shown in figure 1. The main area of the shell has an internal diameter of 700 mm, with chamfers on the bottom and sides. The inner diameter of the shell is reduced upward, which can play the role of exhaust gas diversion. The upper inner diameter of the shell is 380 mm, and the upper cover is ellipsoidal. The wall thickness of the shell is 42 mm, and the bottom is thickened to 80 mm. In figure 1, a is the feeding mechanism, which can ensure that the waste EMs are in the center axis of the shell after feeding.

![Figure 1. Schematic diagram of vertical incinerator shell.](image)

The vertical incinerator shell material is 310S stainless steel. 310S stainless steel (0Cr25Ni20) is one of the materials commonly used for pressure vessels and contains a high percentage of chromium and nickel, which possesses excellent creep strength, tensile strength, oxidation resistance, corrosion resistance, high-temperature resistance, and the ability to operate continuously at high temperatures. The specific performance parameters are shown in table 1.

| Density (g cm⁻³) | Elasticity modulus (GPa) | Poisson's ratio | Shear modulus (GPa) | Bulk modulus (GPa) | Yield stress (MPa) | Tensile strength (MPa) |
|------------------|--------------------------|------------------|---------------------|---------------------|---------------------|---------------------|
| 7.89             | 193                      | 0.29             | 77                  | 154                 | ≥205                 | ≥515                 |

In the event of an accidental explosion of EMs in the incinerator, the dynamic response of the incinerator shell under the action of explosion load shall be strictly guaranteed in the elastic stage. In other words, the maximum equivalent stress of the incinerator shell should be less than its yield strength (205 MPa), so that the incinerator can meet the requirements of the anti-explosion performance. The previous study [12] showed that this vertical incinerator shell can withstand an explosive load of 90 g TNT equivalent (air explosion) several times, and the same explosive load of 90 g TNT equivalent is taken for the study in this paper.

2.2. Numerical simulation parameters

AUTODYN software was used to conduct the three-dimensional numerical simulation to simulate the effect of the explosion at different heights from the bottom of the vertical incinerator with different exhaust gas outlet diameters. This software is mainly employed for solving highly nonlinear dynamics problems with solids, fluids, gases, and their interactions. The process of the system action can be simulated and observed based on the joint solution of the mass, momentum, and energy conservation equations of the system as well as the instanton and state equations of the material [13,14].

## Page 5

Considering the symmetry of the vertical incinerator shell, the 1/2 model as shown in figure 2 was adopted for simulation to improve the computational efficiency. The shell model was meshed using ICEM-CFD (The Integrated Computer Engineering and Manufacturing Code for Computational Fluid Dynamics) software for hexahedral mesh as shown in figure 2.

Figure 2. 1/2 model of vertical incinerator shell with hexahedral mesh.

In the simulation process of AUTODYN software, the incinerator shell adopted the Lagrange solver, and the air domain and explosive adopted the Euler solver. The interaction between Lagrange and Euler solver was fully coupled.

In terms of the material model, the JWL state equation was used for TNT explosives and the ideal gas state equation was used for air. The JWL state equation is commonly used to describe the pressure of the explosion products of explosives with the following equation.

\[
P = A \left( 1 - \frac{\omega}{R_1 V} \right) e^{-R_1 V} + B \left( 1 - \frac{\omega}{R_2 V} \right) e^{-R_2 V} + \frac{\omega E_0}{V}
\]  

(1)

Where, \(P\) is the pressure of the detonation product, \(\text{GPa}\); \(E_0\) is the initial specific internal energy, \(\text{GPa}\); \(V\) is the relative volume; \(A, B, R_1, R_2\) and \(\omega\) are constants, and their values are usually determined by explosive cylinder experiment. Among them, the first, second and third terms at the right end of the equation play a major role in the high-pressure, medium-pressure and low-pressure sections, in that order.

In the Lagrange solver, for isotropic materials, the element deformation can be divided into two independent parts: volume change and shape change. The volume change is caused by the spherical stress tensor, which is solved by the equation of state, and the shape change is caused by the deviatoric stress tensor, which is solved by the constitutive relation (strength model). The dynamic response of multiple-use explosive vessels must be strictly limited to the elastic phase. In the elastic phase, there is no need to consider the strain rate effect of the structural dynamic response. Therefore, for the 310S stainless steel shell, the Linear equation and the von Mises model [15,16] were used for the state equation and the strength model respectively.

2.3. Numerical simulation solutions

It is considered to be near-ground explosion when the scaled distance is less than 0.35 [17,18]. The empirical formula is as follows, which is obtained in an unconstrained open environment.

\[
Z = \frac{H}{\sqrt[3]{w}} < 0.35
\]  

(2)

## Page 6

Where, \( Z \) is the scaled distance; \( H \) is the height from the explosive explosion center to the ground, \( m \); and \( w \) is TNT equivalent, \( kg \).

In this paper, three-dimensional numerical simulations of the effect of the explosion height of EMs on the shell of a vertical incinerator were performed to determine the applicability of the above empirical formula to the near-ground explosions with shell constraints. For the vertical incinerator, three cases with the same circular location of the exhaust gas outlet and different diameters (80 mm, 120 mm, 160 mm) were selected for simulation. The explosive load was 90 g TNT equivalent, using the center point explosion, located on the center axis of the incinerator. Since the TNT mass was determined by the volume during the simulation, the axial length of TNT along the shell was 40 mm. When the explosive center of TNT was 20 mm away from the bottom of the shell, the lower edge of TNT contacted the bottom of the shell. The height of the TNT explosion center from the bottom of the shell increased from 20 mm to 300 mm, and there were a total of 30 simulation solutions, as shown in table 2. The center of the TNT explosion at a height of 300 mm from the bottom surface belongs to the air explosion, as a control group. From Equation 2, it can be seen that 157 mm is the critical height of 90 g TNT equivalent explosion load belonging to the near-ground explosion, and the result can provide a reference for the setting of the numerical simulation. Figure 3 showed the schematic diagram of the simulation solutions 1#-6# and figure 4 showed the position of 1-26 gauge points on the incinerator shell in the AUTODYN software.

| Height from TNT explosion center to shell bottom \( H \) (mm) | Incinerator exhaust gas outlet diameter (mm) |
|----------------------------------------------------------|-------------------------------------------------|
| 20                                                   | 80                                                   | 120                                                   | 160                                                   |
| 50                                                   | 4#                                                   | 5#                                                   | 6#                                                   |
| 100                                                  | 7#                                                   | 8#                                                   | 9#                                                   |
| 150                                                  | 10#                                                  | 11#                                                  | 12#                                                  |
| 160                                                  | 13#                                                  | 14#                                                  | 15#                                                  |
| 170                                                  | 16#                                                  | 17#                                                  | 18#                                                  |
| 180                                                  | 19#                                                  | 20#                                                  | 21#                                                  |
| 200                                                  | -                                                    | 22#                                                  | 23#                                                  |
| 220                                                  | -                                                    | -                                                    | 24#                                                  |
| 230                                                  | -                                                    | -                                                    | 25#                                                  |
| 240                                                  | -                                                    | -                                                    | 26#                                                  |
| 250                                                  | -                                                    | -                                                    | 27#                                                  |
| 300                                                  | 28#                                                  | 29#                                                  | 30#                                                  |

**Figure 3.** Schematic diagram of the numerical simulation solutions for 1#-6#.

## Page 7

3. Results and discussion

3.1. The effect of explosion height on the internal pressure of the shell

When the exhaust gas outlet diameter of the vertical incinerator was constant (120 mm), the effect of different heights from the TNT explosion center to the bottom surface of the shell on the internal pressure of the shell was studied. Figure 5 displayed the internal pressure at different moments for the incinerator exhaust gas outlet diameter of 120 mm with the TNT explosion center height from the bottom surface of 20 mm (2#), 50 mm (5#), and 150 mm (11#), respectively.

The pressure contours at different moments (10.06 µs, 20.10 µs, 30.12 µs and 40.03 µs) when the TNT explosion center was 20 mm (2#) from the bottom of the shell were shown in figure 5a. As can be seen from the figure, the maximum pressure appeared near the bottom surface of the shell at 10.06 µs. With the increase of time from 10.06 µs to 40.03 µs, the pressure gradually decreased and radiated outward.

Figure 5b illustrated the pressure contours at different moments (10.06 µs, 20.10 µs, 30.12 µs and 40.03 µs) when the TNT explosion center was 50 mm (2#) from the bottom of the shell. It can be seen from the figure that the pressure generated by the explosion reached the bottom at 10.06 µs and was reflected after the pressure contacted the bottom at 20.10 µs. The pressure near the bottom surface at 20.10 µs was greater than that at 10.06 µs, indicating that the pressure near the bottom surface was enhanced after reflection. As the time increased from 20.10 µs to 40.03 µs, the enhanced pressure after reflection gradually decreased and spread radially in all directions.

The pressure contours at different moments (10.06 µs, 40.03 µs, 70.14 µs and 80.03 µs) when the TNT explosion center was 150 mm (2#) from the bottom of the shell were given in figure 5c. The figure showed that the propagation of the pressure before 40.03 µs was the same as the free state of the air explosion. At 40.03 µs, the pressure contacted the bottom surface and reflected. Due to reflection and other effects, shockwaves affected each other and no longer behave like air explosions. As the time increased from 40.03 µs to 70.14 µs, the pressure was reflected by the bottom surface and the peak pressure near the bottom surface increased. After 70.14 µs, the enhanced pressure after reflection gradually decreased and spreads radially around.

In summary, after the shockwave reached the bottom surface of the incinerator shell, the enhancement effect of the pressure peak appeared near the bottom surface. With the increase of TNT explosion center height from the bottom (20 mm, 50 mm, 150 mm), the time for the shock wave to

## Page 8

reach the bottom increased, and the enhancement effect of the pressure peak decreased gradually. This indicates that the closer the explosion center is to the bottom surface, the greater the impact of the near-ground explosion, and vice versa.

Figure 5. Internal pressure contours at different times for the incinerator exhaust gas outlet diameter of 120 mm. (a), (b), (c) the TNT explosion center height from the bottom surface of 20 mm (2#), 50 mm (5#), and 150 mm (11#), respectively.

In the later stage of the explosion, when the exhaust gas outlet diameter of the vertical incinerator was constant (120 mm), the effect of different near-ground explosive heights of TNT on internal pressure was shown in figure 6. Figure 6 presented the internal pressure contours for the height of the TNT explosion center from the bottom surface at 0.8 ms for 20 mm (2#), 50 mm (5#), and 100 mm (8#), respectively. As can be seen from the figure, at the same moment, with the increase in the height of the explosion center from the bottom surface, the peak pressure enhanced by the bottom reflection gradually decreased from 4.097 MPa to 1.532 MPa. This further illustrated that the closer the explosion center of the EMs to the bottom surface of the incinerator shell during the explosion, the more significant the effect of the near-ground explosion.

## Page 9

3.2. The effect of explosion height on the maximum stress on the bottom surface of the shell

When the exhaust gas outlet diameter of the vertical incinerator was constant (120 mm), the effect of different explosion heights from the TNT explosion center to the bottom surface of the shell on the maximum stress on the bottom surface of the shell was studied. Gauge 1 is located at the center of the bottom surface of the incinerator shell (figure 4). Figure 7 displayed the von Mises equivalent stress (mis. stress) at gauge 1 for different heights (20 mm, 50 mm, 100 mm, 150 mm, 200 mm, 300 mm) of the TNT explosion center from the bottom surface. As the maximum mis. stress at gauge 1 appeared before 4 ms, the first 4 ms were displayed for the convenience of analysis and comparison.

As shown in Figure 7a-7d, when the height between the TNT explosion center and bottom increased from 20 mm to 300 mm, the maximum mis. stress at gauge 1 decreased from 205 MPa to 38.205 MPa. This indicated that when the height of the TNT explosion center from the bottom increased, the maximum mis. stress of the shell bottom decreased gradually. This was consistent with the law shown in internal pressure contours of different explosion heights in the previous section. This demonstrated that with the increase of the height from the TNT explosion center to the bottom, the pressure peak after the bottom reflection gradually decreased, resulting in a gradual decrease in the maximum mis. stress on the bottom of the shell and the influence of the near-ground explosion. As can be seen from figure 7a, when the TNT explosion center was 20 mm away from the bottom surface (TNT contacted the bottom surface), the bottom surface of the shell reached its yield strength (205 MPa) at the beginning of the explosion, which was no longer considered in the analysis of maximum mis. stress below.

Figure 7d-7f showed that the maximum mis. stress at gauge 1 was basically unchanged when the height between the TNT explosion center and bottom surface increased from 150 mm to 300 mm. This meant that when the height of the TNT explosion center from the bottom was greater than a certain degree, the enhancement effect of the pressure peak after the bottom reflection tended to be stable.

## Page 10

3.3. The effect of explosion height on the maximum stress of the shell

When the exhaust gas outlet diameter of the vertical incinerator was constant (120 mm), the effect of different heights from the TNT explosion center to the bottom surface of the shell on the maximum stress of the shell was studied. The simulation results showed that the maximum mis. stress of the shell was presented in gauge 23 when TNT exploded at different heights. Gauge 23 is located at the upper edge of the incinerator shell exhaust gas outlet (figure 4). This revealed that the stress concentration occurred at the outlet of the vertical incinerator (explosion containment vessel). Usually, pressure vessels with openings will have large stress concentrations at the edges of the openings. On the one hand, the wall strength is weakened due to the reduction of wall material, which reduces the bearing area. On the other hand, the continuity of the structure is destroyed. Figure 8 displayed the mis. stresses at gauge 23 for different heights (20 mm, 50 mm, 100 mm, 150 mm, 200 mm, 300 mm) of the TNT explosion center from the bottom surface. As the maximum mis. stress at gauge 23 appeared before 4 ms, the first 4 ms were displayed for the convenience of analysis and comparison.

From figure 8a-8e, it can be seen that the maximum mis. stress at gauge 23 decreased from 194.52 MPa to 101.26 MPa as the height of the TNT explosion center from the bottom surface increased from 20 mm to 200 mm. This indicated that as the height of the TNT explosion center from the bottom surface increased, the maximum mis. stress of the shell gradually decreased, and the near-ground explosion has less and less effect on the incinerator shell with an exhaust gas outlet. From figure 8e and figure 8f, it can be seen that the maximum mis. stress at gauge 23 was 101.26 MPa and 101.58 MPa for the height of the TNT explosion center from the bottom surface of 200 mm and 300 mm, respectively, the former being smaller than the latter. This suggested that when the height of the TNT explosion center from the bottom surface was greater than 200 mm, the maximum mis. stress of the shell gradually increased as the height of the TNT explosion center from the bottom surface increased. This is the opposite of the near-ground explosion phenomenon, the same as the air explosion phenomenon. In the air explosion, the closer the explosion location is to the exhaust gas outlet, the more serious the stress concentration on the upper edge of the outlet [12]. This implied that for the incinerator with an exhaust gas outlet diameter of 120 mm, the effect of the near-ground explosion on

## Page 11

the maximum mis. stress of the shell has disappeared when the TNT explosion center is 200 mm high from the bottom surface.

3.4. The effect of exhaust gas outlet diameter on the maximum mis. stress

The effects of different explosion heights of TNT on the maximum mis. stress of the shell were studied when the exhaust gas outlet diameter of the vertical incinerator was different (80 mm, 120 mm, 160 mm). The simulation results showed that for the above three incinerators with different outlet diameters, the maximum mis. stress of the shell occurred at gauge 23 when TNT explosion center at different heights. Gauge 23 is located at the upper edge of the incinerator shell exhaust gas outlet (figure 4). This indicates that the stress concentration phenomenon occurred at the exhaust gas outlet of three vertical incinerators with different outlet diameters.

The maximum mis. stress at gauge 23 for different heights (20 mm to 300 mm) of the TNT explosion center from the bottom surface in three different outlet diameters (80 mm, 120 mm, 160 mm) of the vertical incinerator was shown in figure 9. The center of the TNT explosion at a height of 300 mm from the bottom surface belongs to the airborne explosion, as a control group. For incinerators with the same exhaust gas outlet diameter, when the maximum equivalent stress of shell at a certain explosion height is less than an airborne explosion, it indicates that there is no near-ground explosion effect at this explosion height, and it is no longer the near-ground explosion.

As can be seen from figure 9, the maximum mis. stress of the shell gradually decreased as the height of the TNT explosion center from the bottom surface increased from 20 mm to 180 mm for the incinerator exhaust gas outlet diameter of 80 mm. In addition, the maximum mis. stress when the height of the TNT explosion center from the bottom surface was 180 mm was less than the maximum mis. stress of TNT explosion in the air under this diameter of the outlet. This indicated that for the incinerator with an exhaust gas outlet diameter of 80 mm, when the height of the TNT explosion center from the bottom surface was 180 mm, there was no longer a near-ground explosion effect, and it was no longer the near-ground explosion.

Figure 9 showed that for an incinerator with an exhaust gas outlet diameter of 120 mm, the maximum mis. stress of the shell decreased gradually with the increase of the height of the TNT

## Page 12

explosion center from the bottom surface. When the height of the TNT explosion center from the bottom surface was 200 mm, the maximum mis. stress has been less than the maximum mis. stress of TNT explosion in the air under this diameter of the outlet. This demonstrated that for the exhaust gas outlet diameter of 120 mm incinerator, the TNT explosion center from the bottom of the height of 200 mm was no longer the near-ground explosion.

When the exhaust gas outlet diameter of the shell was 160 mm and the height of the TNT explosion center from the bottom surface was less than 100 mm, the maximum mis. stress of the shell reached 205 MPa. This reflected that the maximum mis. stress of the shell has exceeded the yield strength of the shell, and plastic deformation would occur at the upper edge of the outlet. Then, the maximum mis. stress of the shell decreased gradually with the increase of the height of the TNT explosion center from the bottom surface. When the height of the TNT explosion center from the bottom surface reached 250 mm, the maximum mis. stress of the shell was less than the maximum mis. stress of the TNT explosion in the air under this outlet diameter. This revealed that for an incinerator with an exhaust gas outlet diameter of 160 mm, the height of the TNT explosion center from the bottom surface was 250 mm, which did not belong to the near-ground explosion. In addition, the maximum mis. stress decreased more slowly with the increase of TNT explosion center height from the bottom surface in the range of 150–250 mm. This suggested that the effects of near-ground explosions were more severe for incinerators with larger exhaust gas outlet diameters.

In summary, when the TNT explosion center was at the same height from the bottom surface, the maximum mis. stress of the shell increased with the increase of the vertical incinerator outlet diameter. In addition, the maximum mis. stress of vertical incinerator shells with three different outlet diameters gradually decreased with the increase of TNT explosion center height from the bottom surface. When the exhaust gas outlet diameters of incinerators were 80 mm, 120 mm and 160 mm respectively, the critical heights for the near-ground explosion were 180 mm, 200 mm and 250 mm respectively. The critical heights of near-ground explosion in incinerators with three different exhaust gas outlet diameters were all larger than the critical heights (157 mm) in the unconstrained open environment. This meant that the existence of the incinerator shell and its exhaust gas outlet both expanded the effect range of the near-ground explosion. Moreover, with the increase in exhaust gas outlet diameter of the incinerator, the effect range of near-surface explosion increased. Therefore, in the design and application of vertical incinerators, on the one hand, the exhaust gas outlet diameter can be reduced to reduce the effect of the near-ground explosion range. On the other hand, the bottom surface of incinerators can be filled with a certain height of shockwave attenuation material (generally loose and porous material) to mitigate the impact of the explosion on the ground to weaken the effect of the near-ground explosion.

![Figure 9. Effect of TNT explosion height on the maximum mis. stress of shell with different exhaust gas outlet diameters.](image-url)

## Page 13

4. Conclusion

In this paper, the near-ground explosion of EMs with shell constraint was studied. A three-dimensional numerical simulation was performed using AUTODYN software for the explosion of 90 g TNT-equivalent at different heights from the bottom surface in a vertical incinerator with three different exhaust gas outlet diameters (80 mm, 120 mm, 160 mm). The following points may be concluded from the study conducted in this paper.

(1) When the exhaust gas outlet diameter of the vertical incinerator was constant, the enhancement effect of the pressure peak appeared near the bottom surface after the explosion shockwave reached the bottom surface of the shell. As the height of the TNT explosion center from the bottom increased, the time for the shockwave to reach the bottom increased, and the enhanced pressure peak after reflection from the bottom gradually decreased, resulting in a gradual decrease in the maximum mis. stress on the bottom of the shell and the effect of the near-ground explosion.

(2) In all simulations, the maximum mis. stress of the shell appeared at the upper edge of the exhaust gas outlet, indicating that stress concentration occurred at the exhaust gas outlet of the incinerator. Furthermore, the maximum mis. stress of the shell increased with the decrease of the height from the TNT explosion center to the bottom of the shell and the increase of the exhaust gas outlet diameter of the incinerator.

(3) The existence of the incinerator exhaust gas outlet and the constraint of the shell increased the critical height of the near-ground explosion compared to that of the unconstrained open environment (157 mm). The exhaust gas outlet diameter of the incinerator increased from 80 mm to 160 mm, and the critical height of near-surface explosion increased from 180 mm to 250 mm. This meant that the existence of the incinerator shell and its exhaust gas outlet both expanded the effect range of the near-ground explosion. Moreover, with the increase in exhaust gas outlet diameter of the incinerator, the effect range of near-surface explosion increased.

(4) In the design and application of vertical incinerators, on the one hand, the exhaust gas outlet diameter can be reduced to decrease the effect of the near-ground explosion range. On the other hand, the bottom surface of incinerators can be filled with a certain height of shockwave attenuation material (generally loose and porous material) to mitigate the impact of the explosion on the ground to weaken the effect of the near-ground explosion.

References

[1] Duijm N J and Markert F 2002 J. Hazard. Mater. 90 137-53
[2] Duijm N J 2002 J. Hazard. Mater. 90 123-35
[3] Wilkinson J, Watt D 2005 Munitions Safety Information Analysis Centre, NATO Headquarters, Brussels, Belgium
[4] Hart J R 2001 Chemosphere 42 559-69
[5] Cropek D M, Kemme P A, Day J M and Cochran J 2002 Environ. Sci. Technol. 36 4346-51
[6] Cho S, Park C, Lee J, Lyu B and Moon I 2020 Comput. Chem. Eng. 142 107054
[7] Cho S, Kim M, Lyu B and Moon I 2020 Chem. Eng. J. 407 126659
[8] Jinwon S, Andrew S W, Amjad J A and David C 2017 J. Struct. Eng. 143 1-14
[9] Xu W, Wang C, Yuan J, Goh W, et al 2020 Def. Technol. 16 290-8
[10] Li X L, Wang X, Lu Z H, Li M, et al 2022 Energ. Mater. Front. (in press)
[11] Liao Z, Tang D G, Li Z Z, Shao L Z 2020 J. Vib. Shock 39 164-9
[12] Jin G R, Liu J, Zhang C, Wang M R, et al 2022 Chin. J. Energ. Mater. 30 34-42
[13] Nishi M, Tanaka S, Vesenjak M, Ren Z, et al 2020 Int. J. Impact. Eng. 136 103409
[14] Truong A T, Do V T, Pham T D and Dinh D N 2019 Mech. Adv. Mater. Struc. 26 661-70
[15] Ji D, Hu X, Zhao Z, Jia X, et al 2022 Metals 12 68
[16] Wang H, Liu J, Wen G and Xie Y M 2020 Finite Elem. Anal. Des. 171 103376
[17] Ren P F, Wang X H, Zhang J C, Du J L 2017 Sci. Technol. Eng. 17 30-36.
[18] Wu S, Zhao J H, Zhang D F, Wang J 2020 Eng. Blast. 26 1-8

