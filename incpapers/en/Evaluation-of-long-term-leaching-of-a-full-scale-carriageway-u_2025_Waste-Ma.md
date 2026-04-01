## Page 1

Evaluation of long-term leaching of a full-scale carriageway using treated incineration bottom ash as subbase material

Wei Wei<sup>a,b</sup>, Qian Liu<sup>b</sup>, Zhibo Zhang<sup>a</sup>, Grzegorz Lisak<sup>a,b</sup>, Ke Yin<sup>c</sup>, Xunchang Fei<sup>a,b</sup>

<sup>a</sup> School of Civil and Environmental Engineering, Nanyang Technological University, 50 Nanyang Avenue, Singapore 639798 Singapore  
<sup>b</sup> Residues and Resource Reclamation Centre, Nanyang Environment and Water Research Institute, 1 Cleantech Loop, Singapore 637141 Singapore  
<sup>c</sup> School of Biology and the Environment, Nanjing Forestry University, 159 Longpan Road, Nanjing 210037, China

A R T I C L E I N F O

Keywords:
Incineration bottom ashes  
Leaching  
Metals  
Transport model  
Advection–dispersion equation

A B S T R A C T

Leaching of hazardous substances, particularly heavy metals, from incineration bottom ash (IBA) presents a significant challenge for its utilization in construction. Laboratory leaching tests are commonly used to assess the environmental compliance of IBA; however, they are conducted under controlled conditions that do not directly simulate real field situations, which lead to discrepancies between laboratory results and field monitoring due to the lack of robust linking with material- and site-specific parameters. This can lead to misjudgment of risks or unnecessary precautions. This study evaluates the long-term leaching behavior of a full-scale carriageway using IBA as a subbase material through a release model based on laboratory leaching tests. Column leaching and compacted granular leaching tests were conducted to simulate percolation- and diffusion-controlled scenarios. Additionally, the interaction between the underlying reclaimed sand (hereafter referred to as “engineered soil”) and IBA leachate was studied, considering the buffering capacity of the vadose zone to prevent the transport of elements to groundwater. A one-dimensional advection–dispersion transport model, incorporating site-specific parameters, was applied to assess the potential threat to groundwater over time. The release and transport models were combined to reflect progressive changes in source terms and arrival at the groundwater table. Various geochemical and hydrogeological parameters were determined through laboratory testing, field monitoring, and data collection to strengthen the model. The simulation spans from 100 to over 10,000 years, depending on soil retardation, and fully covers the typical lifespan of a road. Results indicated that metal elements may be influenced by different leaching scenarios, suggesting that appropriate measures can reduce leaching potential. Additionally, enhancing soil attenuation is crucial in slowing the transport of elements to groundwater.

1. Introduction

Incineration bottom ash (IBA) is the residue from municipal solid waste (MSW) incineration and is gaining attention for its potential utilization in the construction sector. The main application of IBA is fill material for road bases, embankments and concrete ingredients (Aberg et al., 2006; Clavier et al., 2019; del Valle-Zermeno et al., 2014; Forteza et al., 2004; Hjelmar et al., 2007; Izquierdo et al., 2008; Onori et al., 2011; Schafer et al., 2019; Sorlini et al., 2017). One major concern of reusing IBA in construction is the leaching of potentially hazardous substances, such as heavy metals, which impose contamination to the groundwater and soil. Efforts have been made to mitigate the impact of IBA leaching, for example, most IBA is treated to achieve better engineering properties and reduce the leachable fractions before being utilized, with mechanical approaches such as crushing, sieving, segregation, and magnetic separation, and chemical methods such as carbonation, solidification and stabilization, and thermal treatment (Dou et al., 2017b). The laboratory leaching test is a useful and practical tool to assess the leaching performance of IBA. Various types of leaching tests have been proposed and practiced over the past few decades, depending on the intended purposes. Batch tests are commonly used for compliance testing and waste categorization, while column percolation and tank diffusion tests are more representative of field conditions (Kalbe et al., 2008). Among these, the batch leaching test is conducted with the loose granular materials with the leaching liquid at a desired liquid-to-solid ratio. The mixture undergoes agitation for a designated

* Corresponding author at: School of Civil and Environmental Engineering, Nanyang Technological University, 50 Nanyang Avenue, Singapore 639798, Singapore.  
E-mail address: xcfei@ntu.edu.sg (X. Fei).

https://doi.org/10.1016/j.wasman.2025.02.031  
Received 27 July 2024; Received in revised form 2 February 2025; Accepted 13 February 2025  
Available online 20 February 2025  
0956-053X/© 2025 Elsevier Ltd. All rights are reserved, including those for text and data mining, AI training, and similar technologies.

## Page 2

duration (usually 24 to 48 h) to reach the equilibrium state in which the substances are fractionally distributed in liquid and solid phases, theoretically without further changing with time (Luo et al., 2019; Pecorini et al., 2017; Yin et al., 2018a). It is the most widely used approach for waste categorization and leaching performance analysis because of its rapidness, easiness, and reproducibility (Kosson et al., 2014; Lopez Meza et al., 2008; van der Sloot et al., 1994). The column leaching test is another prevalent method that provides an approximation to the field dynamic leaching under controlled conditions (Enell et al., 2004; Krüger et al., 2012). In a column experiment, the leachant percolates through a column filled with the material under investigation, and leachate fractions are collected based on the accumulated L/S ratios. Besides the standardized manner, factors such as the compaction of waste material, infiltration rate, and flow mode are often intentionally adjusted to replicate field scenarios (Butera et al., 2015; Lin et al., 2020; Wang et al., 2016). Yet, the column leaching test has limitations in capturing complex field conditions, such as unsaturated preferential flow, redox conditions, and variations in environmental pH. Therefore, it may need to be complemented by other tests, such as a pH-dependent experiment. The diffusion test, also referred to as the tank test, or semi-dynamic leaching test is designed for monolithic materials such as concrete and cement-stabilized wastes, where the permeability is comparatively low, and leaching is primarily controlled by the diffusion that occurs on the surfaces of materials (Roessler et al., 2015; Xue et al., 2017).

Kosson et al. (1994) were the first to explicitly describe that leaching from IBA field-scale applications is governed by either percolation-controlled or diffusion-controlled conditions. The former describes the scenario where the material is in granular form and the leaching is driven by water infiltration such as rainfall, which can be mirrored by the laboratory column leaching test. The latter is observed from the monolithic or compacted granular materials with low permeabilities and is typically mimicked with diffusion tests artificially in the laboratory. In the IBA road application, numerous studies have applied the column leaching test to predict or verify the field leaching conditions (Aberg et al., 2006; Bin-Shafique et al., 2006; Di Gianfilippo et al., 2018; Hjelmar et al., 2007; Schreurs et al., 2000). Comparatively, fewer studies applied diffusion theories in granular IBA as road base materials. This could be due to: (i) the column method is adopted by more countries and regions as part of waste utilization regulations (Blasenbauer et al., 2020), thus making it a more prevalent approach. (ii) many IBA application cases are unbound, without considering the impermeable cover which prevents direct infiltration by rainfall. Meanwhile, unbound materials are less likely to be viewed as monolithic compared to bound materials such as cement-amended IBA. (iii) diffusion test takes a longer experimental period (∼ two months) and requires more available data for calculating the diffusivities. Some studies have pointed out that in the case of the presence of asphalt covers, leaching from IBA as a road base could be predominated by diffusion, as the down-flow rainfall-induced infiltration becomes rather negligible (Flyhammar and Bendz, 2006). On the other hand, the significant compaction during road construction greatly reduces the permeability of the material, rendering the monolithic feature where the leaching is primarily prompted by the pore water and occurs at the material surfaces.

Followed by the leaching from the source term, the further transport in the soil and groundwater system is usually understood by the simulation and modeling. Contaminant transport and transformation modeling has been widely used to study MSW in landfills and incineration residues in disposal cells or engineered utilization facilities. This includes not only contaminant transport within the internal structure of the wastes but also to the surrounding matrices, such as the underlying soil. Some classic models include advection–dispersion equation (ADE), mobile and immobile model (MIM), convective lognormal transfer function model (CLT), continuous time random walk (CTRW), etc. (Gao et al., 2009; Schumer et al., 2009). These models are employed in the contaminant migration from the waste leachates in the soil. Islam and Singhal (2002) applied a one-dimensional ADE to study the elements released from the multi-component landfill transport in the soil underneath, with consideration of biogeochemical processes. Xie et al. (2016) and Zhan et al. (2014) used two-dimensional chemical transport to study the sodium and chloride transport in the sub-surface soil underneath the MSW landfill with no contaminant barriers. Yin et al. (2018) analyzed the transport of Cr, Cu, Hg, and Ni released from IBA in both sand and excavated materials with the diffusion and advection transport models. The leaching and transport models for predicting the field conditions can be rather sophisticated considering multiple field hydrogeological conditions, as well as the intricate leaching and geochemical properties of the wastes. In such cases, both laboratory and field investigations should be performed. In a wastes-soil-groundwater system, most studies have described that the substances initially leach from the wastes, subsequently migrating vertically through the vadose zone by the infiltration, and ultimately entering the saturated zone, where they are carried along by groundwater flow (Grathwohl and van der Sloot, 2007; Hjelmar, 2002; Prakash, 2000). During the process of migration, waste leachate and soil interactions are vital for ascertaining the modeling and are usually reflected by the partition coefficient \(K_d\). Due to the adsorption of some of the concerned substances onto the soil, the vadose zone can be considered as a buffering zone to attenuate such substances from entering the groundwater in a short time. Hence, waste disposal and waste reuse applications are often chosen to be built above the clayey soil which may have relatively larger adsorption capability to the concerned substances. As legislation is usually set up to regulate groundwater quality, the groundwater table can be regarded as the point of compliance (POC) (Susset and Grathwohl, 2011).

Enlightened by this, we investigated a road construction project in Singapore that utilizes two types of commercially treated IBA (denoted as IBA 1 and IBA 2) as the road base material covered by a 0.2 m thick asphalt layer. We performed laboratory testing and established modeling for the leaching from the IBA subbase and the consequent transport in the vadose zone, by recognizing the interface of the vadose zone and groundwater table as the POC (i.e. POC = 0 m below groundwater surface). The integrated model consists of the leaching and transport models. For the leaching model, we adopted and compared two scenarios, percolation-controlled and diffusion-controlled scenarios that possibly facilitate field-scale leaching (Garrabrants et al., 2021; Kosson et al., 1996; Lynn et al., 2018; Schreurs et al., 2000; Tosti et al., 2018). These two leaching schemes were experimentally studied by the column leaching test and the compacted granular leaching test in this study. The laboratory leaching results were then linked to the field by site-specific parameters such as the local rainfall intensity, infiltration, and geometry of the studied road sections.

Regarding the transport model, we consider the transport in the vadose zone under a one-dimensional vertical flow to be driven by gravity, without considering the lateral advection or dispersion. We employed the one-dimensional ADE model for simplicity and practicality to describe the case with multiple field-scale hydrogeological and laboratory-scale geochemical properties factored in. We obtained the parameters by laboratory testing, on-site measurements, and from well-accepted literature. The material- and site-specific partition coefficient \(K_d\) was measured in the laboratory in this study, as we noticed that it varies significantly in the literature depending on the aqueous and soil types, as summarized by Allison and Allison (2005).

To the best of our knowledge, the integration of the leaching and transport model, using a time step that captures the progressive release from the IBA and the simultaneous transport from the vadose zone to the groundwater, have not been adequately investigated so far. In this study, we combined an actual IBA road application with various laboratory geochemical testing, to complete an integrated framework of assessing the leaching and transport of selective elements to the POC. By comparing the element release pattern from IBA and the transport behavior in the vadose zone, we explain the extent of domination of different mechanisms that usually facilitate field-scale leaching. The findings serve as guidance for constraining the leaching and transport by

## Page 3

modifying the IBA application and field conditions, such as deploying impermeable covers or increasing the attenuation to the element by amending the subsoil.

2. Materials and methods

2.1. Site description

The studied site is a road section of a carriageway paved with IBA as a subbase located on Tanah Merah Coast Road (TMCR), the eastern side of Singapore, where it embraces an average annual rainfall of 2400 mm (Biswas et al., 2009). TMCR as part of the Changi East Reclamation Project from the early 1990s till the early 2000s is considered to possess homogeneous hydrogeological conditions (Bo et al., 2005). The pilot-scale trial road sections utilize IBA sourced from two distinct treatment plants as the subbase material are investigated in this study. The dimensions of the IBA road sections are 50 m in length, 16.1 m in width, and 0.5 m in height. The IBAs were placed as a subbase in September 2020 and promptly overlaid with the asphaltic base course. Though not directly measured in this study, Hjelmar et al. (2007) analyzed that only 3.5% of the rainfall was collected as leachate for road sections covered with newly built asphalt. To be conservative, this infiltration ratio was set to be 4% in this study. Besides, we conducted the core sampling on the road to retrieve the undisturbed road samples so that the in-situ IBA road base density was determined, which is 2200 kg/m\(^3\). In this study, the mass of the IBA calculated based on its geometry and density is 885,500 kg. The yearly rainfall contributing to leaching is represented as a “cuboid” of water directly above the road. Given that the average annual rainfall in the area is 2,400 mm and the infiltration ratio is assumed to be 4%, the yearly “as-received” rainfall contributing to leaching is calculated to be 77,280 L. Therefore, the average yearly increase of the L/S ratio is 0.0873 L/kg (detailed calculation processes can be found in Supplementary Information), and the field L/S ratio as a function of time can be written as:

\[
L/S(t_i) = 0.0873 * t_i \tag{1}
\]

where \( t_i \) is the elapsed time since IBA was paved as a road subbase (years).

2.2. IBA and the underlying engineered soil characterization

The two types of IBA in this study were collected from an intermediate collection point for residues from waste-to-energy plants in Singapore, from where the IBA samples went through commercial treatments to achieve better environmental compliance. IBA 1 underwent size separation, metal recovery, washing, stabilization using commercial chemical reagents, and natural carbonation for around three months. IBA 2 underwent similar treatment processes, including separation, metal recovery, washing, and natural carbonation, but without chemical additives for stabilization. However, the exact treatment degree and time for each process are not clearly known. The fundamental treatment processes and basic physicochemical properties of IBA 1 and IBA 2 can be also found in Wei et al. (2024) where the IBA 1 and IBA 2 are denoted as “CT-IBA 1” and “CT-IBA 2” therein. To briefly summarize here, the physicochemical characterization results of two types of IBA, such as water content (around 13.5% and 11%), specific gravity (from 2.8 to 2.9), and LOI (about 3% to 4%) can be found in Table S1. The total compositions of trace elements in two IBAs are shown in Fig. S2. In brief, to analyze the total element compositions, the IBA samples were ground using a rotor mill and sieved to retain particles smaller than 150 μm. The fine fraction was thoroughly mixed in a bottle to ensure homogeneity, and a 0.25 g subsample was taken. This subsample was then treated with 1.5 mL of hydrochloric acid, 7 mL of nitric acid, and 2.3 mL of hydrofluoric acid. Digestion was carried out at 180 °C using a laboratory microwave system. The two types of IBA have similar elemental compositions, with barium (Ba), copper (Cu), and manganese (Mn) being the most abundant, reaching levels of up to around 1000 mg/kg. Conversely, silver (Ag), selenium (Se), and mercury (Hg) are present in minor amounts, around or below 10 mg/kg.

Availability tests were conducted on the two types of IBA following the NEN 7371 (2004). First, the IBA samples were dried at 40 °C for three days, then crushed and sieved to a particle size of less than 125 μm. A 5 g portion of each sample was mixed with 250 mL of deionized water (L/S = 50) at pH 7 ± 0.5 for 3 h, with the pH adjusted using ultrapure nitric acid (HNO\(_3\), 69%, Sigma-Aldrich, Singapore). The solid phases were separated and subjected to a second-stage test under the same L/S ratio and duration but with the pH maintained at 4 ± 0.5 using HNO\(_3\). The leachates from both steps were combined to determine the extracted amounts of elements using inductively coupled plasma mass spectrometry (ICP-MS, Nexlon300D, PerkinElmer).

Before the IBAs were laid, the underlying engineered soil samples from TMCR were collected using the auger drilling technique, from −5, −6, and −7 m below the ground surface. For each road section, soil samples were collected from three locations: the left, middle, and right sides to ensure representativeness. We conducted tests of the particle size distribution (PSD) (ASTM D6913/D6913M-17, 2010), specific gravity (ASTM D854-14, 2000), estimated in-situ void ratio using an oedometer, and organic content through loss on ignition (LOI) (ASTM D2974-20e1, 2020) on the retrieved engineered soil samples. As the soil samples were disturbed during auger drilling, similar vertical stress was applied to replicate in-situ conditions for the oedometer test. Except for the test of PSD, other tests were conducted with the mix of all soil samples, as they are considered a homogeneous type of reclaimed sand. As previously mentioned, engineered soil samples were collected from three locations and three depths within each IBA road section. To ensure a representative sample, approximately 200 g of soil was taken from each of the nine collected samples (3 × 3) and thoroughly mixed to characterize the soil properties.

2.3. Site-specific partitioning test

The chemical interactions between IBAs leachates and the underlying engineered soil significantly influence the contamination transport resulting from the IBA application. These complex interactions are usually lumped by being expressed as a attenuation/retardation factor, which is directly associated with the leachate-soil partition coefficient \( K_d \). We referred to the method as stated by Blaisi et al. (2019) and ASTM 4646-16 (2016) to measure the site- and material-specific \( K_d \). Firstly, batch leaching test with L/S = 2 as per BS EN 12457-1 (2002) was performed for IBA 1 and IBA 2 to generate the representative equilibrium leachates. Afterward, following ASTM 4646-16 (2016), the mixed soil samples were mixed with the leachates produced from IBA 1 and IBA 2 batch leaching tests with an L/S ratio of 20 L/kg and agitated for 24 h. The liquid phase went through similar treating processes as described for leachate samples (filtration, dilution, and acidification) before being analyzed with an ICP-MS. The materials- and site-specific partition coefficient \( K_d \) was then calculated according to:

\[
K_d = \frac{(C_{\text{initial}} - C_{\text{final}}) \cdot (V_{\text{solution}})}{(C_{\text{final}}) \cdot (M_{\text{sol}})} \tag{2}
\]

where \( C_{\text{initial}} \) is the initial concentration of IBA leachates generated from batch leaching test (mg/L), \( C_{\text{final}} \) is the concentration of IBA leachates after mixed with the engineered soils (mg/L), \( V_{\text{solution}} \) is the volume of IBA leachate (L), and \( M_{\text{sol}} \) is the mass of the engineered soil sample (g).

2.4. IBA column leaching analysis and compacted granular leaching test

The up-flow column leaching tests were conducted on IBA 1 and IBA 2 using deionized water (DIW) as leachant according to DD CEN/TS 14405 (2017). The test was maintained at a flow rate of 12 mL/hour in

## Page 4

an up-flow manner and the eluates were collected at L/S ratios of 0.1, 0.2, 0.5, 1, 2, 5, and 10 L/kg, respectively. The sample preparation and test results were reported elsewhere (Wei et al., 2024). Prior to testing, IBA samples were dried at 40 °C for 3 days, then sieved and crushed to obtain a sample with a maximum particle size of 4 mm, as required by the standard. Experimental setups are shown in Fig. 1 (a).

The compacted granular leaching test was experimentally conducted on two IBAs per Annex A in BS EN 16637-2 (2023), which is also referred to as the “test for granular construction products with low hydraulic conductivity” (GLHC). Meanwhile, the calculation of the effective diffusion coefficient was based on a more previous but analogous standard, NEN 7347 (2006), as this calculation was omitted in BS EN 16637-2 (2023). The two types of IBA were initially screened to remove particles larger than 10 mm. The remaining material was then separated into fractions: those with a particle size less than 4 mm and those equal to or larger than 4 mm, and the latter fraction underwent crushing to reduce particle size until all particles could pass through a 4 mm screen opening. The setup for the compacted granular leaching test is a sealable outer vessel with a cylindrical inner vessel as shown in Fig. 1 (b). Prior to the test, the IBA was filled into the inner vessel layer by layer to ensure proper compaction, and each layer was saturated with DIW. This procedure was repeated until there was 2 cm left from the material surface to the top of the inner vessel, and the glass beads (diameter 5 mm) were filled into the 2 cm gap for stabilizing the underneath IBA. DIW was carefully filled into the gap between the inner and outer vessels and gradually submerged the inner vessel. According to the protocol, the water level stood at least 2 cm above the inner vessel, from which the volume of the DIW was measured to be 977 mL. Eight eluates were obtained at day 0.25, 1, 2.25, 4, 9, 16, 36, and 64. After the eluate was obtained from each sampling event, the remaining liquid in the outer vessel was drained and refreshed with the same volume of DIW. The refreshment ensures a sufficiently high concentration gradient as the driving force for the diffusion leaching.

The leachate samples were first filtered using 0.45 μm membrane syringe filters, with 10 mL of leachate passed through each filter. The leachate samples were relatively clean, showing no visible turbidity, and no clogging or increased resistance was observed during filtration. Then the leachate samples were measured for their pH and electrical conductivity (EC) values using a professional benchtop pH/EC meter (HI5521-02, Hanna). They were then diluted to the ppb level with 1.2 % (w/w) ultrapure nitric acid (Merck, Germany) and analyzed using an ICP-MS. This study focused on the analysis of the six metals: barium (Ba), cobalt (Co), copper (Cu), nickel (Ni), tin (Sn), and zinc (Zn). These metals were selected because they exhibit attenuation by the underlying engineered soil, making them suitable for demonstrating the buffering effect of the vadose zone.

2.5. Leaching model

It is stated by Kosson et al. (2002, 1996) that, the release during the utilization and disposal of wastes is facilitated by either percolation or diffusion depending on the water contact mode. In this case, we associated the laboratory leaching test results with the TMCR field-specific parameters to establish the leaching models for the two IBAs used in the field application. To determine the maximum leached amount that can be captured by the column leaching test (not the availability), unlike the conventional method which ceases at L/S = 10, we extended the column leaching test to L/S = 50 L/kg and used the resulting cumulative leached amount as the “quasi-maximum” leached amount that the column test can reach, denoted as \( M_{\text{max-column}} \) (mg/kg). The column leaching results with L/S ratio extended to 50 can be found in Fig. 1 (c). We chose to stop at L/S = 50 because, except Ba, most other elements have shown “plateaus” of cumulative amounts as a function of L/S. For percolation-controlled condition, a saturated growth model was applied to the laboratory column leaching results, as expressed in Eq. (3):

\[
M_{\text{perc}}(t_i) = M_{\text{max-column}} \times \{1 - e^{-b \times [L/S(t_i)]}\}
\]  

where \( M_{\text{perc}}(t_i) \) is the field cumulative leached amount (mg/kg) as a function of time under a percolation-controlled scenario, \( M_{\text{max-column}} \) is the cumulative leached amount (mg/kg) in the column test when L/S = 50, \( b \) is the dimensionless fitting parameter which indicates the release rate. Even though the column leaching test had been performed up to L/S = 50 to represent the quasi-maximum leached amount, we conducted data fitting with data up to L/S = 10 only to conform to the standardized test methods.

The diffusion-controlled leaching was mimicked by the compacted granular leaching test, in which the leaching is majorly induced by the pore water in the media in a field scenario. The laboratory compacted granular leaching test allows one to derive the effective diffusion coefficient \( D_{\text{EA}}^{\text{IBA}} \) (m\(^2\)/s) for the element. As stated by Kosson et al. (2002), the field-scale diffusion in a waste disposal system can be simplified to one-

## Page 5

dimensional semi-infinite media, and the analytical solution of the total leached amount as a function of time driven by the diffusion can be derived from Fick's law (Crank, 1975), with the parameters substituted by the symbols defined in this study:

\[
M_{\text{diff}}(t_i) = 2 \times \rho_{\text{IBA}} \times U_{\text{avail}} \times \left( \frac{D_{\text{BA}}^{\text{IBA}} \times t_i \times f}{ \pi } \right)^{0.5}
\]  

(4)

where \(M_{\text{diff}}(t_i)\) is the field cumulative leached amount as a function of time under a diffusion-dominated scenario \((\text{mg/m}^2)\), \(\rho_{\text{IBA}}\) is the density of the IBA subbase layer \((\text{kg/m}^3)\), \(U_{\text{avail}}\) is the availability determined by NEN 7371 (2004), \(f\) is the time conversion factor, which equals \(3.156 \times 10^{-7} \text{ s} \cdot \text{year}^{-1}\).

Note that the one-dimensional diffusion model assumes no depletion of the elements released from the source term, which is not precisely the case in an actual scenario. Instead, a three-dimensional model is more practical but also more complex. However, the one-dimensional model is still applicable as Kosson et al. (1996) identified that when the value of \(pD_e = -\log D_e^{\text{IBA}}\) reaches 12, the difference between one- and three-dimensional model becomes negligible. Moreover, the one-dimensional diffusion model simplifies the calculation and provides conservative estimates. Furthermore, Eq. (4) needs to be adjusted because it assumes the saturated conditions which is not the case in the vadose zone. Such correction considers the average yearly rainy days, \(t_{w/d}\), to illustrate the effect of wet-dry cycles. For Singapore, \(t_{w/d} = 167\) days in a year (Meteorological Service Singapore, n.d.). In this case, Eq. (4) is further adjusted to the following equation Eq. (5):

\[
M_{\text{diff}}(t_i)' = \left( \frac{365}{t_{w/d}} \right)^{-0.5} \times 2 \times \rho_{\text{IBA}} \times U_{\text{avail}} \times \left( \frac{D_{\text{BA}}^{\text{IBA}} \times t_i \times f}{ \pi } \right)^{0.5}
\]  

(5)

where \(M_{\text{diff}}(t_i)'\) is the adjusted field cumulative leached amount as a function of time under a diffusion-dominated scenario \((\text{mg/m}^2)\).

### 2.6. Release-transport model in vadose zone

Many studies consider the contaminant transport in the vadose zone to be mainly driven by vertical infiltration, while the lateral transport is negligible. As such, a one-dimensional ADE model is chosen to simulate the transport of elements leached from the IBA subbase. The original analytical solution of ADE for a semi-infinite boundary condition as described by Ogata and Banks (1961) is Eq. (6):

\[
A(x,t) = \frac{1}{2} \left\{ \text{erfc} \left[ \frac{x - \nu \times t}{2 \times \sqrt{D \times t}} \right] + \exp \left[ \frac{\nu \times x}{D} \right] \times \text{erfc} \left[ \frac{x + \nu \times t}{2 \times \sqrt{D \times t}} \right] \right\}
\]  

(6)

where \(D, x, t, \nu\) are dispersion coefficient \((\text{m}^2/\text{s})\), length \((\text{m})\), time \((\text{s})\), and velocity \((\text{m/s})\), respectively. \(A(x,t)\) is the general form of analytical solution of solute concentration. In this study, the inflow boundary of the vadose zone is the contaminant release from the IBA subbase boundary, and the input concentration converted from the contaminant release in the inflow boundary varies with time, as discussed in section 2.5. The groundwater table is regarded as the receptor point, and in reality, its contaminant received at a specific time point reflects the cumulative preceding transport results of the amount released from IBA in each time step. Out of this consideration, the principle of superposition is applied for calculation (Wexler, 1989):

\[
C = C_0 \times A(x,t) + (C_1 - C_0) \times A(x,t - t_1)
\]  

(7)

A time step \((\Delta t)\) is set for superposition calculation for each element considering its specific retardation factor \(R_0\) to get a complete time scope of the individual leaching stage. To be specific, the entire time scope of elements with a large \(R_0\) will be elapsed longer and thus \(\Delta t\) can be set larger accordingly to cater to the calculation workload. For instance, a day-by-day calculation becomes not possible for the element which requires thousands of years to reach the vadose zone. The illustration of the release-transport model is shown in Fig. 2. In this figure, \(T1\) stands for the total transport-release time of the pulse of contaminant released.

![Fig. 2. Schematic of the release transport model and the superposition process.](image)

## Page 6

from \(\Delta t\), \(T2\) stands for the transport time of the pulse of contaminant in the vadose zone. \(t_0\), \(t_1\), and \(t_n\) are the release time points in sequential order, and \(t_n - t_{n-1} = \Delta t\). By combining Eq. (6) and Eq. (7), the total release received at the interface of the vadose zone and the groundwater table in the mass format is expressed as Eq. (8), with the parameters substituted by the symbols defined in this study (descriptions and definitions of all symbols can be found in Supplementary Information: Appendix I):

\[
M(Huns, T2) = \sum_{t_{n-1}} \left( \frac{M_{t(i)}}{2 \cdot h \cdot \rho_{IBA}} \cdot \text{erfc} \left\{ \text{erfc} \left[ \frac{Huns - \frac{\text{vinf}}{R_0} t_i}{2 \cdot \sqrt{\frac{\text{Dsoil}}{R_0} t_i}} \right] \right\} + \exp \left\{ \frac{Huns \frac{\text{vinf}}{R_0}}{2 \cdot \sqrt{\frac{\text{Dsoil}}{R_0} t_i}} \right\} \cdot \text{erfc} \left[ \frac{Huns + \frac{\text{vinf}}{R_0} t_i}{2 \cdot \sqrt{\frac{\text{Dsoil}}{R_0} t_i}} \right] \right) - \text{erfc} \left\{ \frac{Huns - \frac{\text{vinf}}{R_0} t_{i-1}}{2 \cdot \sqrt{\frac{\text{Dsoil}}{R_0} t_{i-1}}} \right\} + \exp \left\{ \frac{Huns \frac{\text{vinf}}{R_0}}{2 \cdot \sqrt{\frac{\text{Dsoil}}{R_0} t_{i-1}}} \right\} \right)
\]

(8)

where \(M(Huns, T2)\) is the cumulative mass received by the vadose zone-groundwater interface (mg/kg), \(M_{t(i)}\) is the leached amounts from IBA (mg/kg), \(Huns\) is the thickness of the vadose zone (m), \(T2\) is the transport time in the vadose zone (s), \(v_{inf}\) is the vertical infiltration velocity (m/s), is the retardation factor (dimensionless), \(Dsoil\) is the hydrodynamic dispersion coefficient (m\(^2\)/s). In Eq. (8):

\[
Dsoil = D_H + Dsoil_e = \text{vinf} \cdot \alpha + Dsoil_e
\]

(9)

\[
R_\theta = 1 + \frac{K_d \cdot \rho_{soil}}{\theta}
\]

(10)

where \(Dsoil_e\) is the effective diffusion coefficient in soil (m\(^2\)/s) derived from Shackelford and Daniel (1991), \(\alpha\) is the dispersivity (m), determined according to Schulze-Makuch (2005) to be 0.022 m for this case. Multiple in-situ parameters were determined from the field core drilling, which are in-situ density of the IBA subbase layer, \(\rho_{IBA}\) (2200 kg/m\(^3\)), in-situ density of the underlying engineered soil \(\rho_{soil}\) (2100 kg/m\(^3\)), and the volumetric water content \(\theta\) (16 %). The infiltration velocity \(v_{inf}\) is calculated as per Darcy's law:

\[
v_{inf} = \frac{q}{\theta}
\]

(11)

The specific discharge \(q\) is determined by assuming 4 % of the annual rainfall infiltrates into the IBA road subbase, i.e., \(q = 3.04 \times 10^{-9}\) m/s.

3. Results and discussions

3.1. Material characterization

Table 1 shows the physiochemical properties of the engineered soil (reclaimed sand). The moisture content of the engineered soil is higher than 20 %, as the soil samples were mostly retrieved under the groundwater table. We selected several critical parameters to describe the characteristics of the particle size of engineered soil, such as \(D_{50}\) to represent the average particle size, the coefficient of uniformity (\(Cu\)), and the coefficient of curvature (\(Cc\)). Based on the values of \(Cu\) and \(Cc\), the engineered soil samples were classified as poorly graded sand (SP) according to the Unified Soil Classification System specified in ASTM D2487-17 (2018). The PSD plots of engineered soil samples can be found in Fig. S1. The LOI value of the local soil is relatively lower than the typical sandy soil which is usually around 3 % (Hoogsteen et al., 2015), but its low organic content is reasonable considering it is reclaimed sand.

3.2. Partitioning and leaching test

Table 2 shows the concentrations of elements in IBA leachates generated from the batch leaching test and their concentrations after mixing with the engineered soil samples in the partitioning test. The relatively lower pH values observed in the IBA batch leaching test reflect the impact of natural carbonation, compared to the typical pH ranges of fresh IBA (11 to 13) and aged IBA (around 9.5 to 12) as summarized by Dou et al. (2017a). Water washing as a pretreatment that dissolves quicklime and portlandite may also contribute to the lower pH values. Rather than being reduced in the liquid phase through adsorption to the soil, IBA leachates appeared to enhance the leaching of some elements from the soil matrix, including V, Cr, Mn, and As. On the other hand, this phenomenon is comprehensible as IBA leachates include substantial amounts of dissolved salts released from IBA, which increases the ionic strength in the leachates and triggers the release of leachable fractions from soil solids. Moreover, the LOI testing indicates that the soil has low organic content, and organic matter is crucial for retaining metals through the complexation process. Most of the elements that showed higher concentrations after mixing were originally present in deficient amounts in the IBA leachates, making their impacts less concerning.

Table 1

Physiochemical properties of the engineered soil.

| Physiochemical properties of the engineered soil |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |    |   

## Page 7

Elements with higher concentrations after the leachate-soil interaction resulted in negative \( K_d \) values. However, the additional leaching from the engineered soil, namely, elements with negative \( K_d \) values are not practical and will not be considered in this conceptual site model. \( K_d \) values for the six selected elements are shown in Table 3. Sb displayed a constant concentration in the liquid phase, indicating the apparent equilibrium between the liquid and solid phases remained undisturbed. Given that the pH of the liquid phase showed only a slight decrease (shown in Table 2) before and after the soil introduction, the stable adsorption-desorption rate at a pH range of 8 to 9 likely explains the unchanged Sb concentration (Xie et al., 2010). The difference in \( K_d \) values between IBA 1 and IBA 2 can be distinct, such as for Ni and Zn, which is likely due to variations in IBAs' physical and chemical characteristics, such as treatment degree imposed, particle size, and mineral compositions, all of which can affect their sorption capacities. Additionally, slight differences in pH between IBA 1 and IBA 2 may affect the adsorption/desorption behavior of Ni and Zn, as these elements are sensitive to pH variations.

The cumulative leached amounts for elements Ba, Co, Cu, Ni, Sb, and Zn in the column leaching test are shown in Fig. 3(a), together with the regressed saturation growth leaching model. The leaching model shows mostly satisfactory \( R^2 > 0.90 \), except that of Ni from IBA 1 with \( R^2 = 0.81 \). For the same type of element, the leaching behaviors are similar regardless of the IBA type, judging from the fitting parameters of the leaching model, which indicates the maximum leachable amount in the percolation leaching test and the leaching rate, respectively. The leaching model of Ba shows that it is still in its initial leaching stage even when \( L/S = 10 \), as Ba only reached around 20 % of the maximum leachable amount in percolation leaching (as shown in Fig. 1(c)). This suggests that the regular column leaching test may not be sufficient to predict a real scenario if the \( L/S \) ratio exceeds 10 \( L/kg \). On the other hand, Cu and Ni have seen a quick depletion by reaching the "plateau" at \( L/S = 1 \) or 2, likely due to their relatively higher solubilities compared to other elements, which exhibit a behavior like elements with high solubilities such as sodium (Na).

For the compacted granular leaching test, the variation of pH and EC during the 64-day test can be found in Fig. S3. The EC data indicates that the soluble content leached from IBA 2 is generally higher than that from IBA 1. This is further supported by the variation in pH results, meaning that the majority of the soluble contents from IBA are alkaline substances, including \( \text{Ca(OH)}_2 \), NaOH, and KOH. The cumulative leaching results from the compacted granular leaching test can be expressed in two formats, one is the measured cumulative leached amount \( e_n^s \), which is calculated from the concentration and the volume of each eluate, reflecting the real cumulative leached extent. Another is the arithmetic cumulative leached amount \( e_n \), of which each eluate is free from the deviation from the previous eluate and is usually used for the determination of the diffusion mechanism. \( n \) (\( n = 1, 2, 25, \ldots 64 \)) represents each sampling time. The calculations for \( e_n^s \) and \( e_n \) followed NEN 7347 (2006) and the details can be found in Supplementary Information. The results of \( e_n^s \) and \( e_n \) are shown in Fig. 3(b). Here, any values below the limit of detection (LOD) were replaced by LOD for data interpretation. Part of Co and Ni data were under LOD during the compacted granular test both for two types of IBA, resulting in lower \( e_n \) values and overlapping results due to both being replaced with the LOD.

The determination of the diffusion-controlled subsections is according to the methods described in NEN 7347 (2006) and the process can be found in Supplementary Information. In short, to establish diffusion leaching, the slope of the arithmetic cumulative leached amount \( e_n \) as a function of time in log-log scale has to be within 0.35 to 0.65. After which, the effective diffusion coefficient in the IBA matrix \( D_{ba}^{IBA} \) can be calculated using the following equation, and the results are shown in Table 3:

\[
D_{ba}^{IBA} = \left( \frac{e_{64}}{2653 \cdot \rho_{test} \cdot U_{avail}} \right)^2 \times f
\]

where \( e_{64} \) is the arithmetic cumulative leached amount after 64 days (mg/m\(^2\)), \( \rho_{test} \) is the density of the IBA test piece in the compacted granular leaching test (kg/m\(^3\)), which is measured to be 1146 kg/m\(^3\), and \( f \) is a factor equal to 1 s\(^{-1}\).

3.3. Release-transport model

It is vital to determine the parameters related to field hydrogeological and element-specific properties as input of the model. For field-specific parameters, most of them are determined by either on-site measurements or references from well-accepted literature. Table 3 shows the element-specific parameters that reflect the interactive properties of the element with respect to the engineered soil in this study.

Results of Ba from two types of IBA simulated by the release-transport model are shown in Fig. 4(a). The dashed line represents the cumulative leached amount (mg/kg) from the IBA subbase over time, while the solid line indicates the amount reaching the interface of the vadose zone and groundwater, namely the amount entering the groundwater system. The blue color represents leaching under percolation conditions, and the pink color indicates leaching under diffusion conditions. In the percolation-controlled scenario, the release curve from the IBA subbase (blue dashed line) reaches a plateau after approximately 2500 and 1500 years for IBA 1 and IBA 2, respectively. This is based on the column leaching test results and annual increases in the site \( L/S \) ratio. Ba from IBA 2, which has a higher \( K_d \) than IBA 1, breaks through to the vadose zone later. The cumulative received

### Table 3
Results of the parameters as input of the release-transport model.

| Source | Laboratory testing | Adopted from Shackelford and Daniel (1991) | \( K_d(L/kg) \) | \( R_\theta \) | \( U_{avail}(mg/kg) \) |
|--------|-------------------|--------------------------------------|-----------------|--------------|-----------------------|
| IBA 1 |                   |                                      |                 |              |                       |
| Ba     | 7.82 × 10\(^{-14}\) | 2.37 × 10\(^{-10}\)                | 52.48          | 689.82       | 6.93                 |
| Co     | 1.70 × 10\(^{-19}\) | 3.04 × 10\(^{-10}\)                | 0.00           | 1.00         | 5.87                 |
| Cu     | 2.50 × 10\(^{-16}\) | 2.00 × 10\(^{-10}\)                | 14.16          | 186.80       | 140.74                |
| Ni     | 5.24 × 10\(^{-15}\) | 1.90 × 10\(^{-10}\)                | 20.00          | 263.50       | 0.83                 |
| Sb     | 2.30 × 10\(^{-13}\) | 2.01 × 10\(^{-10}\)                | 0.00           | 1.00         | 6.50                 |
| Zn     | 1.10 × 10\(^{-15}\) | 1.97 × 10\(^{-10}\)                | 29.19          | 384.16       | 241.55                |

| IBA 2 |                   |                                      |                 |              |                       |
| Ba     | 1.57 × 10\(^{-13}\) | 2.37 × 10\(^{-10}\)                | 69.83          | 917.47       | 9.74                 |
| Co     | 8.36 × 10\(^{-20}\) | 3.04 × 10\(^{-10}\)                | 1.43           | 19.75        | 5.89                 |
| Cu     | 2.94 × 10\(^{-16}\) | 2.00 × 10\(^{-10}\)                | 20.16          | 265.60       | 443.31                |
| Ni     | 2.20 × 10\(^{-12}\) | 1.90 × 10\(^{-10}\)                | 2.95           | 39.68        | 0.83                 |
| Sb     | 1.98 × 10\(^{-14}\) | 2.01 × 10\(^{-10}\)                | 0.00           | 1.00         | 4.70                 |
| Zn     | 1.62 × 10\(^{-14

## Page 8

amount at the vadose-groundwater interface (blue solid line) reaches its maximum around year 8,500 for IBA 1 and year 11,000 for IBA 2, after which all leachable Ba has entered the saturated zone. For diffusion-controlled leaching (pink dashed line), the release is modeled using the one-dimensional diffusion model (Eq. (5)). While some studies suggest that diffusion-controlled leaching can reach the element's total availability, we found that this is only possible for highly soluble species and is rarely the case for most metals, including Ba. Diffusion does not typically reach such extreme leaching levels. In our model, diffusion-controlled leaching is stopped when the total leached amount is similar to that under percolation. The higher \( D_{e}^{IBA} \) value in IBA 2 leads to faster depletion of Ba, with maximum leaching reached by year 16,000. In contrast, Ba from IBA 1 has only reached half its maximum by this moment, indicating a slower, more gradual release. Overall, the percolation-controlled scenario results in a more rapid and aggressive flux of Ba compared to diffusion-controlled leaching.

Fig. 4(b) shows the release-transport model under these two leaching scenarios for Co from two types of IBA. Co from IBA 1 is identified to

## Page 9

have no adsorption to the engineered soil from the partitioning test, with \( K_d = 0 \) and \( R_d = 1 \). In the long-term time scale, the release of Co from IBA and vadose zone curves seem to be overlapping due to the lack of interactions between Co and the engineered soil. The zoomed plot of leaching over 0 to 60 years reveals a lagged effect due to the transport in the vadose zone, with an approximate 7-year delay. This delay occurs because the solute is transported by the slow vertical movement of pore water within the vadose zone. For IBA 2, due to the affinity of the Co to the soil, there is a delay of around 200 years between release from the IBA layer and reception by the groundwater table. We notice that, unlike Ba, in the diffusion-controlled scenario, leaching models show that Co from both IBAs takes a fairly long time to reach its maximum leachable amount, which is theoretically longer than a few million years and thus, not realistic for modeling as the lifespan for most of the road infrastructures is usually around 100 years (Sanchez et al., 2002). As mentioned, the slow release under diffusion in modeling is mainly due to the low value of \( D_{BA}^{IBA} \). For Co, though we could not simulate the whole process, the leaching and transport levels resulting from diffusion-controlled conditions are several orders of magnitude lower compared to the percolation-controlled scenario in a foreseeable time scale. From the perspective of contamination prevention, diffusion is more desirable for elements like Co.

Sb as shown in Fig. 4(c) serves as a representative example of elements in both two types of IBA that do not react with the reclaimed sand.

## Page 10

in this study. Elements with \(K_d = 0\) are expected to be detected in the groundwater system in the near decades, as the time of breakthrough to the interface of the vadose zone and groundwater system was calculated to be around 7 years only. Interestingly, unlike many elements that leach more intensively and quickly by percolation, Sb is expected to have similar release levels from IBA under the percolation and diffusion conditions over the next 100 years, with earlier breakthroughs to the interface (pink dashed lines) in diffusion compared to percolation. The relatively larger value of \(D_e^{IBA}\) reveals that Sb in the two types of IBA exhibits a moderately high mobility in diffusion. On the other hand, the saturation growth leaching model (Fig. 2) shows Sb has a comparatively slow release rate under the percolation scenario, with the coefficient \(b = 0.02\) only, suggesting that Sb may leach out more rapidly under a diffusion with the current field parameters and model settings with a yearly L/S increment of 0.0873 L/kg. This finding is consistent with the conclusion reported by Yin et al. (2020) who found Sb belongs to the diffusion-controlled type. However, if the rainfall infiltration gets larger due to the cracks in the asphalt pavement, the resultant faster increase in L/S may lead to domination by percolation to Sb. In the context of this study, Sb can act as an indicator for determining the controlling type of the field-scale leaching. Specifically, future monitoring work could be carried out to assess whether Sb becomes detectable after approximately 7–8 years, indicating a diffusion-controlled process, or after 12–13 years, suggesting a percolation-controlled mechanism following IBA.

Fig. 5. Release-transport model for (a) Cu, (b) Ni, and (c) Zn under percolation- and diffusion-controlled conditions.

## Page 11

application.  

Though the concentration of calcium is not measured in this work, other studies have suggested that Sb (V) leaching concentration is highly influenced by calcium antimonates and exhibits an inverse relationship with the aqueous Ca concentration (Kalbe and Simon, 2020), as it follows the equilibrium Eq. (13):  

\[K_{sp} = [Ca^{2 + }]^{m}[Sb(OH)_{6}]^{2}\]  

\(K_{sp}\) is the equilibrium constant for the dissolution of a sparingly soluble species, and \(m\) is the Ca/Sb ratio. Meanwhile, the pH value is known to play an important role in controlling the mineral phases of release. Cornelis et al (2012) found that, when pH increases from around 6 to 10, Sb concentrations in IBA release are more leaning to equilibrium with calcium antimonates with higher Ca occupancies, and results in a lower Sb(V) solubility. In the compacted granular leaching tests, pH values varied between 6.4 and 7.3 for IBA 1, and 6.5 to 7.6 for IBA 2. However, in the column tests, the range of pH values was considerably higher, ranging from 8 to 10 for both types of IBA (Wei et al., 2024). pH values were lower in a compacted granular test than those in a column test because, under the stagnant condition, pH attenuation in an IBA compact may differ from outer measurements, while column leaching drives further metal loss via advective flow (Yin et al., 2020). The lower pH range and underestimated Ca concentration in the compacted granular leaching test may result in an overestimation of Sb release compared to the column leaching test with higher pH values, resulting in a bias toward concluding that Sb release is more pronounced in diffusion-controlled scenarios. Thus, in a real field case, the determination of Sb release requires closer attention, particularly considering the natural carbonation caused by atmospheric \(\mathrm{CO_2}\) and the varying calcium concentrations.  

Results for the release-transport model for Cu, Ni, and Zn are shown in Fig. 5. In the percolation scenario, these three metals are found to have fast depletions from the IBA road base but slow transport in the soil (with high \(R_{\theta}\) values). With such features, for a long period of time, they might be found to be exhausted of their leachable fractions in the IBA subbase while still no detectable fractions in the groundwater, as most of them have been retained in the vadose zone, and this process may take more than a thousand years theoretically. When it comes to diffusion-controlled scenarios, it is noticed that Cu and Zn witness a quite rapid rate of leaching from the IBA subbase, especially for Zn from IBA 2, which reached the maximum leached amount within 30 years. This is mainly due to the relatively high availability and \(D_{e}^{IBA}\) calculated from the compacted granular leaching test, indicating the high mobilities of these elements in the diffusion-controlled leaching. As described earlier, the leaching of such elements from IBA may be overestimated by a one-dimensional diffusion model. However, considering the slow transport of Cu and Zn with large values of \(R_{\theta}\) which takes more than 1000 to 2000 years for them to reach the groundwater table, it is reasonable to assume a higher release from the IBA source to support conservative predictions. For these three elements, the transport curves for percolation and diffusion nearly overlap, suggesting that different types of leaching conditions have no significance for this kind of element in terms of posing threats to groundwater.  

Overall, the estimates of the six representative elements in this study yield similar transport time scales as some other studies with comparable site parameters. For example, Tomasko (1992) studied the contaminant transport in the vadose zone leached from a disposal cell using one-dimensional ADE and found that elements with retardation coefficients of 5 and 100 takes more than 400 and 8000 years to reach the groundwater table, respectively. Carpenter et al (2007) studied the bottom ash as roadway material and found that chromium (with \(K_{d}\) of 20 L/kg) and selenium (with \(K_{d}\) of 6.3 L/kg) would not be transported through the 5 m vadose zone and reach the groundwater table even after 200 years, which the conclusions are quite comparable to this study.  

### 4. Engineering Implications and Limitations  

Several examples comparing the percolation- and diffusion- controlled scenarios reveal that usually, percolation induces more rapid release from the contaminant source. This is primarily due to that most metal elements have relatively low effective diffusivities in the IBA matrix, with most of \(pD_{e} \geq 12\). On the other hand, the simulation for percolation-controlled conditions in this study is rather conservative, assuming the infiltration to the IBA road base only takes up around 4% of the precipitation. For other engineering facilities that are not covered by an impermeable top layer, the vertical flow in the vadose zone will be greatly enhanced, increasing both the percolation-induced leaching rate and the following transport velocity in the vadose zone. From the perspective of the contaminant source control, to reduce the release from the IBA, an impermeable cover is desirable as it prevents the rapid increase of site L/S with time. Furthermore, compaction to the IBA particles reduces permeability within the granulated matrix, causing leaching to become more dominated by diffusion through pore water in the adjacent vadose zone. As a result, the extent of leaching is significantly lower for most elements.  

From the angle of transport in the vadose zone, the modeling results reveal that for the same type of element, the material- and site- specific \(K_{d}\) is the most major factor affecting transport. High values of \(K_{d}\) show an obvious attenuation effect on the element by the underlying engineered soil, resulting in late breakthroughs at the interface of the vadose zone and the groundwater table. Therefore, the engineered soil could be amended by increasing its adsorption to the concerned elements. Such studies have been abundant over the decades, including the use of binders like cement, lime, kaolin, and chemicals such as iron oxides. However, for some newer techniques, feasibility and economic considerations make implementation in real cases challenging. Additionally, certain soil remediation methods may still be restricted by the local regulations and legislation due to their potential environmental impact.  

We recognize that the methods discussed in this study provide only a simplified estimate of the vadose zone's attenuation effect. There are limitations, particularly for elements that are additionally released from the soil, which means that the IBA materials and the underlying vadose zone together act as a contamination source, resulting in the one-dimensional ADE unsuitable in its current form. Future work should expand on the current models by incorporating more advanced adsorption- desorption models to improve the reliability of \(K_{d}\) and by including additional tests, such as pH- dependent studies. Meanwhile, seawater intrusion into the reclaimed site may have contributed to the additional leaching of IBA. As previous studies on IBA in Singapore have suggested (Wei et al., 2024; Yin et al., 2018b), seawater increases the release of the elements in this study by approximately 2-7 times. Therefore, the impact of seawater the subsequent validation of the model should also be considered in the future work.  

## 5. Conclusions  

This study utilizes various laboratory leaching test results, combining the site- and material- specific parameters to build an integrated release- transport model of IBA used as road subbase materials. Several important conclusions can be summarized:  

1. The partitioning test between the IBA leachates and the reclaimed sand in this study showed that the reclaimed sand does not show clear evidence of retaining elements such as As, Cr, Mn, Sb, and V. Instead, it contributes to the release of these elements.  
2. The majority of metals are more prone to leach under percolation-controlled conditions due to rainfall infiltration, while leaching induced by diffusion can be rather limited, especially for elements with low mobilities. However, when the water infiltration is low, elements such as Sb could leach more rapidly by diffusion.

## Page 12

3. The partition coefficient plays the most important role in the transport in the vadose zone. In engineering applications, enhancing the attenuation between soil and elements can retain the element in the vadose zone for thousands of years theoretically.4. The superposition of one-dimensional ADE transport curves, based on the release from IBA at each time step, illustrates the progressive change in leached amounts over a large time scale. This demonstrates that elements with affinities to the engineered soil ( \(K_d > 0\) ) are unlikely to threaten groundwater below 5 m in this century. Due to the buffering effect of the 5-meter vadose zone, most metals will be prevented from entering the groundwater for at least 7 years after the IBA is paved.  

sub_title[[62, 239, 235, 252]]
## Data availability statement  

text[[61, 265, 483, 291]]
All the data needed to evaluate the conclusions in the paper are present in the paper and Supplementary Information.  

sub_title[[62, 307, 333, 320]]
## CRediT authorship contribution statement  

text[[61, 333, 483, 424]]
Wei Wei: Writing - original draft, Investigation, Data curation, Conceptualization. Qian Liu: Writing - review & editing, Validation. Zhibo Zhang: Resources, Investigation. Grzegorz Lisak: Supervision, Project administration, Conceptualization. Ke Yin: Writing - review & editing, Validation, Methodology. Xunchang Fei: Writing - review & editing, Supervision, Project administration, Methodology, Funding acquisition, Conceptualization.  

sub_title[[62, 444, 277, 457]]
## Declaration of competing interest  

text[[61, 470, 483, 509]]
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.  

sub_title[[62, 525, 180, 537]]
## Acknowledgement  

text[[61, 551, 483, 644]]
This research is supported by the National Research Foundation, Singapore, and Environment Agency, United Kingdom under its Closing the Waste Loop Funding Initiative (Award No. CTWL- 2019- 3D- 01). Any opinions, findings and conclusions or recommendations expressed in this material are those of the author(s) and do not reflect the views of National Research Foundation, Singapore, and the National Environment Agency, Singapore.  

Supplementary materials  

text[[61, 657, 483, 682]]
Supplementary materials are associated with this article can be found in the online version.  

sub_title[[62, 699, 277, 712]]
## Appendix A. Supplementary data  

text[[61, 724, 483, 750]]
Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2025.02.031.  

sub_title[[61, 765, 168, 777]]
## Data availability  

text[[85, 790, 316, 802]]
Data will be made available on request.  

sub_title[[61, 818, 131, 830]]
## References  

text[[61, 843, 483, 934]]
ReferencesAberg, A., Kumpiene, J., Ecke, H., 2006. Evaluation and prediction of emissions from a road built with bottom ash from municipal solid waste incineration (MSWI). Sci. Total Environ. 355, 1- 12. https://doi.org/10.1016/j.scitotenv.2005.03.007. Allison, J.D., Allison, T.L., 2005. Partition Coefficients for metals in surface water, soil, and waste. Washington, DC. ASTM 4646- 16, 2016. ASTM International - ASTM D4646- 16 Standard Test Method for 24- h Batch- Type Measurement of Contaminant Sorption by Soils and Sediments. ASTM D2487- 17, 2018. Standard Practice for Classification of Soils for Engineering Purposes (Unified Soil Classification System). West Conshohocken.  

text[[504, 66, 936, 930]]
ASTM D2974- 20e1, 2020. Determining the Water (Moisture) Content, Ash Content, and Organic Material of Peat and Other Organic Soils 1. Annu. B. ASTM Stand. 1- 5. 10.1520/D2974- 20E01.2. Astm d6913, d6913m- 17, 2010. Standard Test Methods for Particle- Size Distribution (Gradation) of Soils Using Sieve. Annu. b. ASTM Stand. 04. https://doi.org/10.1520/D6913. Astm d854- 14, 2000. D854 - Standard Test Methods for Specific Gravity of Soil Solids by Water Pycnometer. Annu. b. ASTM Stand. 2458000, 1- 7. https://doi.org/10.1520/D0854- 14. Bin- Shafique, S., Benson, C.H., Edil, T.B., Hwang, K., 2006. Leachate Concentrations from Water Leach and Column Leach Tests on Fly Ash- Stabilized Soils. Environ. Eng. Sci. 23, 53- 67. https://doi.org/10.1089/ees.2006.23.53. Biswas, A.K., Tortajada, C., Izquierdo, R., 2009. Water Management in 2020 and Beyond, Water Resources Development and Management. Springer Berlin Heidelberg, Berlin, Heidelberg. 10.1007/978- 3- 540- 89346- 2. Blaisi, N.I., Clavier, K.A., Roessler, J.G., Chung, J., Townsend, T.G., Al- Abed, S.R., Bonzongo, J.- C.- J., 2019. Material- and Site- Specific Partition Coefficients for Beneficial Use Assessments. Environ. Sci. Technol. 53, 9626- 9635. https://doi.org/10.1021/acs.est.9b01756. Blasenbauer, D., Huber, F., Lederer, J., Quina, M.J., Blanc- Biscarat, D., Bogush, A., Bontempi, E., Blondeau, J., Chimenos, J.M., Dahlbo, H., Fagerqvist, J., Giro- Paloma, J., Hjelmar, O., Hyks, J., Keaney, J., Lupsea- Toader, M., O'Caollai, C.J., Orupold, K., Pajak, T., Simon, F.- G., Svecova, L., Syc, M., Ulvang, R., Vajjasaari, K., Van Cangehm, J., van Zomeren, A., Vasarevicius, S., Wegner, K., Fellner, J., 2020. Legal situation and current practice of waste incineration bottom ash utilisation in Europe. Waste Manag. 102, 868- 883. https://doi.org/10.1016/j.wasman.2019.11.031. Bo, M.W., Chu, J., Choa, V., 2005. Chapter 9 The Changi East Reclamation Project in Singapore. pp. 247- 276. 10.1016/S1571- 9960(05)80012- 6. BS EN 12457- 1, 2002. EN 12457- 1, Characterisation of Waste. Leaching. Compliance Test for Leaching of Granular Waste Materials and Sludges — Part 1: One stage batch test at a liquid to solid ratio of 2 l/kg for materials with high solid content and with particle size below 4. BS EN 16637- 2, 2023. Construction products: Assessment of release of dangerous substances - Part 2: Horizontal dynamic surface leaching test. Brussels. Butera, S., Hyks, J., Christensen, T.H., Astrup, T.F., 2015. Construction and demolition waste: Comparison of standard up- flow column and down- flow lysimeter leaching tests. Waste Manag. 43, 386- 397. https://doi.org/10.1016/j.wasman.2015.04.032. Carpenter, A.C., Gardner, K.H., Fopiano, J., Benson, C.H., Edil, T.B., 2007. Life cycle based risk assessment of recycled materials in roadway construction. Waste Manag. 27, 1458- 1464. https://doi.org/10.1016/j.wasman.2007.03.007. Clavier, K.A., Watts, B., Liu, Y., Ferraro, C.C., Townsend, T.G., 2019. Risk and performance assessment of cement made using municipal solid waste incinerator bottom ash as a cement kiln feed. Resour. Conserv. Recycl. 146, 270- 279. https://doi.org/10

## Page 13

1st International Workshop on Groundwater Risk Assessment at Contaminated Sites (GRACOS). p. 11.  
Hjelmar, O., Holm, J., Crillesen, K., 2007. Utilisation of MSWI bottom ash as sub-base in road construction: First results from a large-scale test site. J. Hazard. Mater. 139, 471–480. https://doi.org/10.1016/j.jhazmat.2006.02.059.  
Hoogsteen, M.J.J., Lantinga, E.A., Bakker, E.J., Groot, J.C.J., Tittonell, P.A., 2015. Estimating soil organic carbon through loss on ignition: effects of ignition conditions and structural water loss. Eur. J. Soil Sci. 66, 320–328. https://doi.org/10.1111/ejss.12224.  
Islam, J., Singhal, N., 2002. A one-dimensional reactive multi-component landfill leachate transport model. Environ. Model. Softw. 17, 531–543. https://doi.org/10.1016/S1364-8152(02)00009-9.  
Izquierdo, M., Querol, X., Josa, A., Vazquez, E., López-Soler, A., 2008. Comparison between laboratory and field leachability of MSWI bottom ash as a road material. Sci. Total Environ. 389, 10–19. https://doi.org/10.1016/j.scitotenv.2007.08.020.  
Kalbe, U., Berger, W., Eckardt, J., Simon, F.-G., 2008. Evaluation of leaching and extraction procedures for soil and waste. Waste Manag. 28, 1027–1038. https://doi.org/10.1016/j.wasman.2007.03.008.  
Kalbe, U., Simon, F.-G., 2020. Potential Use of Incineration Bottom Ash in Construction: Evaluation of the Environmental Impact. Waste and Biomass Valorization 11, 7055–7065. https://doi.org/10.1007/s12649-020-01086-2.  
Kosson, D.S., Clay, B.A., van der Sloot, H.A., Kosson, T.T., 1994. Utilization Status. Issues and Criteria Development for Municipal Waste Combustor Residues in the United States. 293–303. https://doi.org/10.1016/S0166-1116(08)71466-3.  
Kosson, D.S., van der Sloot, H.A., Eighmy, T.T., 1996. An approach for estimation of contaminant release during utilization and disposal of municipal waste combustion residues. J. Hazard. Mater. 47, 43–75. https://doi.org/10.1016/0304-3894(95)00109-3.  
Kosson, D.S., van der Sloot, H.A., Garrabants, A.C., Seignette, P., 2014. Leaching Test Relationships, Laboratory-to-Field Comparisons and Recommendations for Leaching Evaluation using the Leaching Environmental Assessment Framework (LEAF). US Environmental Protection Agency, Cincinnati, OH.  
Kosson, D.S., van der Sloot, H.A., Sanchez, F., Garrabants, A.C., 2002. An Integrated Framework for Evaluating Leaching in Waste Management and Utilization of Secondary Materials. Environ. Eng. Sci. 19, 159–204. https://doi.org/10.1089/109287502760079188.  
Krüger, O., Kalbe, U., Berger, W., Nordhauβ, K., Christoph, G., Walzel, H.-P., 2012. Comparison of Batch and Column Tests for the Elution of Artificial Turf System Components. Environ. Sci. Technol. 46, 13085–13092. https://doi.org/10.1021/es301227y.  
Lin, X., Vollpracht, A., Markus, P., Linnemann, V., 2020. Optimization of a German short term percolation test to determine the leaching of granular materials. Waste Manag. 105, 433–444. https://doi.org/10.1016/j.wasman.2020.02.039.  
Lopez Meza, S., Garrabants, A.C., van der Sloot, H., Kosson, D.S., 2008. Comparison of the release of constituents from granular materials under batch and column testing. Waste Manag. 28, 1853–1867. https://doi.org/10.1016/j.wasman.2007.11.009.  
Luo, H., Cheng, Y., He, D., Yang, E.H., 2019. Review of leaching behavior of municipal solid waste incineration (MSWI) ash. Sci. Total Environ. 668, 90–103. https://doi.org/10.1016/j.scitotenv.2019.03.004.  
Lynn, C.J., Ghataora, G.S., Dhir, R.K., 2018. Environmental impacts of MIBA in geotechnics and road applications. Environ. Geotech. 5, 31–55. https://doi.org/10.1680/jenge.15.00029.  
Meteorological Service Singapore, n.d. Climate of Singapore [WWW Document]. URL http://www.weather.gov.sg/climate-climate-of-singapore/ (accessed 8.23.23).  
NEN 7347, 2006. Leaching characteristics of solids earthy and stony building and waste materials - Leaching tests - Determination of the leaching of inorganic components from compacted granular materials. Delft.  
NEN 7371, 2004. Leaching characteristics - Determination of the availability of inorganic components for leaching - Solid earthy and stony materials.  
Oezta, A., Banks, R.B., 1961. A solution of the differential equation of longitudinal dispersion in porous media. Professional Paper. https://doi.org/10.3133/pp411A.  
Onori, R., Polettini, A., Pomi, R., 2011. Mechanical properties and leaching modeling of activated incinerator bottom ash in Portland cement blends. Waste Manag. 31, 298–310. https://doi.org/10.1016/j.wasman.2010.05.021.  
Pecorini, I., Baldi, F., Bacchi, D., Carnevale, E.A., Corti, A., 2017. Leaching behaviour of hazardous waste under the impact of different ambient conditions. Waste Manag. 63, 96–106. https://doi.org/10.1016/j.wasman.2016.10.037.  
Prakash, A., 2000. Analytical Modeling of Contaminant Transport through Vadose and Saturated Soil Zones. J. Hydraul. Eng. 126, 773–777. https://doi.org/10.1061/(ASCE)0733-9429(2000)126:10(773).  
Roessler, J.G., Townsend, T.G., Ferraro, C.C., 2015. Use of leaching tests to quantify trace element release from waste to energy bottom ash amended pavements. J. Hazard. Mater. 300, 830–837. https://doi.org/10.1016/j.jhazmat.2015.08.028.  
Sanchez, F., Mattus, C.H., Morris, M.I., Kosson, D.S., 2002. Use of a New Leaching Test Framework for Evaluating Alternative Treatment Processes for Mercury-Contaminated Soils. Environ. Eng. Sci. 19, 251–269. https://doi.org/10.1089/109287502760271562.  
Schafer, M.L., Clavier, K.A., Townsend, T.G., Kari, R., Worobel, R.F., 2019. Assessment of the total content and leaching behavior of blends of incinerator bottom ash and natural aggregates in view of their utilization as road base construction material. Waste Manag. 98, 92–101. https://doi.org/10.1016/j.wasman.2019.08.012.  
Schreurs, J.P.G.M., van der Sloot, H.A., Hendriks, C., 2000. Verification of laboratory-field leaching behavior of coal fly ash and MSWI bottom ash as a road base material. Waste Manag. 20, 193–201. https://doi.org/10.1016/S0956-053X(99)00322-0.  
Schulze-Makuch, D., 2005. Longitudinal dispersivity data and implications for scaling behavior. Ground Water 43, 443–456. https://doi.org/10.1111/j.1745-6584.2005.0051.x.  
Schumer, R., Meerschaert, M.M., Baeumer, B., 2009. Fractional advection-dispersion equations for modeling transport at the Earth surface. J. Geophys. Res. Earth Surf. 114. https://doi.org/10.1029/2008JF001246.  
Shackelford, C.D., Daniel, D.E., 1991. Diffusion in Saturated Soil. I

