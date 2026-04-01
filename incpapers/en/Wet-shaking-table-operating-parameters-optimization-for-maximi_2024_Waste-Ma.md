## Page 1

Wet shaking table operating parameters optimization for maximizing metal recovery from incineration bottom ash fine fraction

Héctor Muñiz Sierra\*, Michal Sýc, Ekaterina Korotenko

Research Group of Waste Management and Sustainable Technologies, Institute of Chemical Process Fundamentals of the Czech Academy of Sciences, Rozvojová 135, 165 00 Prague, The Czech Republic

ABSTRACT

Municipal solid waste incineration bottom ash has emerged as a secondary source of valuable metals, including aluminum and copper. Specifically, the fine fraction, with a particle size less than two millimeters, exhibits average grades of 2.5 g/kg for copper and 10.0 g/kg for elemental aluminum. Gravimetric concentration equipment, such as wet shaking tables, is widely used in the mining and recycling industries to concentrate materials based on density. However, the optimization of these devices typically relies on a trial-and-error approach. This paper presents a statistical model that optimizes the crucial working parameters of the wet shaking table for recovering elemental aluminum in a light product mineral matrix and copper in a high-density product. The statistical analysis highlights that upper values of shaking amplitude are beneficial for both the recovery and grade of copper and aluminum in the obtained products. Conversely, variations in other parameters, such as wash water or desk tilt, yield contrasting effects on grade and recovery. By precisely adjusting the working parameters of the device, the analyses demonstrate that copper enrichment of up to 45 times can be achieved in the product smaller than 500 μm and up to 15 times in the 500–2000 μm product, resulting in the recovery of approximately 65 % of the total copper.

1. Introduction

In 2016, the global production of municipal solid waste (MSW) was approximately 2.01 billion tonnes, and it is projected to increase to 3.40 billion tonnes by 2050 due to population growth and increased consumption (Kaza et al., 2018). In the European Union (EU-27), MSW production exceeded 225 million tonnes in 2020, with a slight increase of 2.5 % since 2000 (eurostat, 2023). Effective management of MSW presents a significant challenge for the waste sector.

In the EU-27, recycling accounted for 49 wt% of the total MSW generated in 2020, followed by incineration and landfilling, which accounted for 27 % and 24 %, respectively (eurostat, 2023). Municipal Solid Waste Incineration (MSWI) has proven to be a suitable technology for managing MSW. In 2020, over 61 million tonnes of MSW were incinerated in the EU-27. MSWI offers benefits such as a significant reduction in waste mass (by 70 %) and volume (by 90 %), as well as hygienization (Silva et al., 2017). The MSWI technology generates two main solid by-products, namely bottom ash and air pollution control residues. Air pollution control residues (APCr) consist of fine particles entrained from the combustion chamber and captured by air pollution control devices, while incineration bottom ash (IBA) consists of large, heavy particles and/or thermally stable components that remain in the combustion chamber. IBA production, as a function of MSW composition, combustion technology, and APCr, results in a 4:1 mass reduction with respect to the initial MSW (Brunner and Rechberger, 2015).

The composition of IBA is highly heterogeneous and depends on the type and composition of the incinerated waste, incineration technology, type of quenching, etc. (Aubert et al., 2006; Blasenbauer et al., 2023; del Valle-Zermeno et al., 2017; Inkaew et al., 2016; Pérez-Martínez et al., 2019; Sabbas et al., 2003). The main components of IBA include ashes, glass, ceramics, and metal scrap (Aubert et al., 2006). Studies conducted in the Czech Republic by Sýc et al. in 2018 revealed the average dry matter composition values for IBA, including 9.2–22.7 % glass, 1.8–5.1 % ceramic and porcelain, 0.2–1.0 % unburned organic matter, and

Abbreviations: MSW, Municipal Solid Waste; EU-27, European Union; MSWI, Municipal Solid Waste Incineration; IBA, Incineration Bottom Ash; IFA, Incineration Fly Ash; APCr, Air Pollution Control residue; DMS, Dense Medium Separator; WST, Wet Shaking Table; SF, Shaking Frequency; SA, Strokes Amplitude; WW, Washing Water; HT, Horizontal Tilt; ICP-OES, Inductively Coupled Plasma, Optical Emission Spectroscopy; OLS, Ordinary Least Squares.

* Corresponding author.
E-mail address: muniz@icpf.cas.cz (H. Muñiz Sierra).

https://doi.org/10.1016/j.wasman.2023.12.030
Received 14 July 2023; Received in revised form 7 December 2023; Accepted 13 December 2023
Available online 21 December 2023
0956-053X/© 2023 Elsevier Ltd. All rights reserved.

## Page 2

17.6–30.1 % scrap metal, which also includes a significant magnetic fraction of ferrous and non-ferrous metals (Syc et al., 2018). It can be inferred that the composition of IBA is related to particle size, with ferrous scrap predominantly found in the coarser fraction, while elements such as copper, zinc, or titanium are more abundant in the finer fractions (Loginova et al., 2019; Syc et al., 2018; Vateva and Laner, 2020). Additionally, Back et al. determined that approximately 70 % of the non-ferrous metals in the fine fraction between 0.5 and 2.0 mm are in the high-density fraction (Back et al., 2020).

Given the high production of IBA and the presence of valuable metals such as aluminum, copper, and zinc, proper management of IBA is crucial. Typically, proper management involves the pre-treatment of IBA for stabilization, reduction of heavy metals leachability, and humidity reduction. Ageing is the most common and cost-effective pre-treatment method for IBA, as it helps in stabilizing the material, reducing the leachability of heavy metals, and lowering its moisture content (Chimenos et al., 2000, 2003). Additionally, Loginova et al. demonstrated that the leaching of metals such as copper, zinc, or antimony is higher in the finer fractions (Loginova et al., 2019).

Metal recovery from IBA is a common practice in many European countries and has been extensively studied by several researchers, including Syc et al. in 2018, Loginova et al. in 2019, Muchova et al. in 2009, Morf et al. in 2013 and Vateva and Laner in 2020 (Loginova et al., 2019; Morf et al., 2013; Muchova et al., 2009; Syc et al., 2018; Vateva and Laner, 2020). The efficiency of metal recovery is closely related to the particle size of the IBA. Recovery from coarse fractions (>3 mm) primarily relies on the use of magnetic separators for iron scrap, Eddy current separators for non-ferrous metals and stainless steel, and sensor-based separators for other specific compounds. However, recovery from fine fractions (<3 mm) is relatively rare, despite the fact that the fine fraction accounts for 30–40 % of overall IBA production and contains a significant amount of non-ferrous metals (Blasenbauer et al., 2023; Huber, 2020; Muchova, 2010; Syc et al., 2020; Vateva and Laner, 2020). According to Xia et al., 20–40 % by weight of total aluminum and 45–80 % by weight of total copper are distributed in the fine fraction up to 3 mm (Xia et al., 2017). Muñiz Sierra et al. reported elemental aluminum and copper values in the fine fraction up to 2 mm of 1.5 and 0.6 g/kg, respectively (Muñiz Sierra et al., 2019). Hence, the substantial mass flow of the fine fraction containing valuable metals necessitates the development of suitable methods for their recovery.

The selection of physical concentration equipment for material recovery depends largely on the particle size to be treated. Established and effective concentration equipment such as Dense Medium Cyclones (DMS) or Eddy current separators is suitable for particle sizes larger than several millimeters, while multi-gravimetric separators, Knelson concentrators, or froth flotation equipment are applicable for particles below one millimeter (Ruan et al., 2014; Spooren et al., 2020).

Gravimetric concentrators and density separators are well-known and highly effective, even for the finer fractions, and are widely used in the mining and recycling industries. Wet jigging can be employed for coarse IBA, while centrifugal separators, air tables, and wet shaking tables (WST) can be applied for finer fraction (Back et al., 2020; Back and Sakanakura, 2022; Holm et al., 2017; Hu et al., 2009; Pienkoß et al., 2022; Syc et al., 2020), and are commonly used for metal recovery from automobile shredder residues, waste electrical and electronic equipment, and plastics in electronic devices (Gent et al., 2015; Maisel et al., 2020). The wide industrial applicability of WST is based on its ability to produce high-quality concentrate products, its workability, and its low maintenance and operating costs. While some general guidelines have been provided by various researchers, the optimization of WST operating parameters is often carried out through trial and error (Gupta and Yan, 2016).

In recent years, various researchers have optimized different physical concentration devices and employed different statistical methods to improve the recovery of different materials. For example, the working parameters of jigging concentrators for coal recovery were optimized (Kumar and Venugopal, 2017; Panda et al., 2012; Tripathy et al., 2016). The operation of the WST for various applications was optimized (Carvalho et al., 2006; Jordão et al., 2016), similarly the working parameters of multi-gravity separators were optimized (Aslan, 2007). Moreover, artificial intelligence tools were used for the optimization of physical concentration equipment based on medium density (Álvarez et al., 2017; Panda and Tripathy, 2014). In all cases it was found that optimizing the operation parameters of the equipment improved performance.

The aim of the present study was to assess the feasibility of using a WST for recovering copper from the fine fraction of IBA. The study also aimed to optimize the process and identify the key working parameters of the WST to effectively concentrate elemental aluminum in the light product and copper in the dense product. This involved investigating the influence of various working parameters, such as shaking frequency (SF), stroke amplitude (SA), wash water flow rate (WW), and desk horizontal tilt (HT), on the concentration of aluminum and copper in the respective products.

The ultimate goal was to establish the best combination of working parameters that would maximize the recovery of copper while concentrating elemental aluminum in the desired product fraction. This optimization process would provide valuable insights for improving the efficiency of the WST and enhancing the overall recovery process for both metals.

2. Material and methods

2.1. The IBA fine fraction

Approximately 8.5 tonnes of the IBA generated in the waste-to-energy plant in Prague were collected during a 7-day sampling campaign conducted between February and May 2021 to guarantee the representativeness of the sample. The sample was homogenized, with 1 tonne of this sample subsequently being collected. The sub-sample was air-dried for 2 weeks using an inclined mono-desk vibrating industrial screener with a 2 mm mesh, resulting in a fine fraction of approximately 300 kg (see Fig. 1). This fine fraction had a homogeneous particle size distribution with a D50 parameter (diameter value of an ideal particle at 50 % wt. in the cumulative distribution) of 795 μm. For use in the experiments, the sample was further subdivided by an inclined mono-desk vibrating industrial screener into two sub-fractions: below 500 μm, and 500–2000 μm.

The fraction below 500 μm was approximately 30 % wt. and had a D50 value of 330 μm, while the fraction 500–2000 μm had a D50 value of 1010 μm. Two representative samples of about 80/90 kg of both sub-samples were then subdivided using a riffle sampler splitter into twenty fractions with an approximate weight of 4 kg per sample. Sixteen fractions were treated by the WST; one was used for analyses, and three were stored.

2.2. The wet shaking table

The WST device consists of a soft tilting, rectangular, smooth surface, hereafter referred to as the desk. The design and configuration of the desk are tailored to the size of the particles being treated. Longitudinal riffles are present across the surface to enhance the separation process. The desk undergoes a continuous shaking motion, with the reverse motion being faster, parallel to the riffles. Additionally, a continuous stream of water, referred to as washing water, is introduced from the top of the table to facilitate the separation.

The classification of the material on the WST occurs based on the density and size of the particles. Denser and finer particles move towards the opposite side of the feed zone and are collected as the dense product. Lighter particles, on the other hand, accumulate on the parallel side and are collected as the light product. An intermediate density product, known as the mixed product, is collected in the area between the dense

## Page 3

and light products (Fig. 2). The physical process that generates the separation in the WST joint with an extended definition of the device is explained in previous publications (Abols and Grady, 2008; Falconer, 2003). To ensure the proper functioning of the device, various working parameters, including the SA, SF, WW, HT, etc., must be set according to the specific characteristics of the material being separated and the desired outcomes. The experimental setup and procedure for conducting WST tests on the two sub-samples of IBA are described as follows.

2.2.1. Equipment

The experiments utilized a Holman Willey wet shaking table (model 800). This model is well-suited for handling small samples (over one kilogram, depending on the density of the raw material) while ensuring high-quality separations. It offers the flexibility of adjusting different working parameters such as the vertical and horizontal tilt of the desk, the amplitude and frequency of the shakes, the volume of water in the feed tank zone, and the volume of the washing water. The ability to adjust the working parameters ensures accurate separations when working with small samples. It is equipped with two desks, specifically designed for treating different particle sizes: the slime desk for fine materials up to 0.5 mm and the sand desk for coarse materials up to 2.5 mm.

2.2.2. Working parameters

To optimize the separation process, the influence of several working parameters was analyzed. These parameters include SA, SF, WW, and HT. The selection of values for each parameter involved a trial-and-error process, with upper and lower values chosen to achieve successful separations. Other relevant parameters, such as vertical tilt and feed rate, were kept constant throughout the tests. Selected values for the working parameters are detailed in Table 1.

2.3. Experimental procedure

Each test started with the appropriate desk installation for the

## Page 4

Table 1

|        | <500 μm Low value | High value | 500-2000 μm Low value | High value |
|--------|------------------|------------|----------------------|------------|
| Shakes Amplitude [mm] (SA) | 7 | 13 | 7 | 13 |
| Shakes Frequency [shakes/min] (SF) | 260 | 300 | 260 | 300 |
| Horizontal Tilt [°] (HT) | 2 | 6 | 2 | 8 |
| Washing Water [l/min] (WW) | 10 | 18 | 8.5 | 14.5 |
| Vertical tilt (°) | 0 | 0 | 0 | 0 |
| Feed ratio (kg/min) | 0.8 | 0.8 | 0.8 | 0.8 |

particle size to be treated and the setting up the WST according to the parameters set for the test. The equipment was then operated without material for approximately 5 min to check the stability of the equipment and ensure that the operating parameters remained constant. Subsequently, the sample was introduced at a constant feed rate of 0.8 kg/min. Collection of samples began once a stable separation process was attained, characterized by an even distribution of the material on the separation surface over time, and ended before the sample was fully depleted. Through this procedure, the results obtained simulate the conditions of a stable and continuous process over time.

Three products were collected for each test: a light product, a mixed product and a dense product. To ensure a complete sample collection, a 50-liter water barrel was used for each product. After collection, the samples were filtered through a 63-μm sieve and subsequently dried at 105 °C before storage.

The light products were analyzed to determine the elemental aluminum content according to the method described in Chapter 2.3.2. For the dense products, an overall chemical elemental composition analysis was performed following the specific procedure described in Chapter 2.3.1. The overall scheme of the collection campaign, sampling preparation, and experimental procedure is shown in Fig. 1.

By conducting these tests and analyzing the collected samples, the objective was to optimize the separation process on the WST and assess the elemental composition of the resulting products for further evaluation.

2.4. Sample analysis

2.4.1. Elemental composition determination

The elemental composition analysis of solid samples was performed through acid digestion using a HCl/HNO₃/HF (ratio 6:2:1) mixture in an Anton Paar Multiwave 3000 microwave (closed vessel system). Liquid digestates were analyzed by inductively coupled plasma optical emission spectroscopy (ICP-OES) (Perkin Elmer Avio 500).

2.4.2. Elemental aluminum determination

To determine the elemental aluminum content in the solid samples, an indirect determination based on the reaction between the elemental aluminum and a solution of sodium hydroxide (NaOH) was performed. The reaction generates hydrogen gas, with the amount of elemental aluminum being determined by measuring the volume of hydrogen produced (Equation (1)).

\[
2Al + 2NaOH + 6H_2O \rightarrow 2Na[Al(OH)_4] + 3H_2
\]

In each test, 100 g of the solid sample was mixed with 500 ml of a 0.5 M NaOH solution in a closed reactor. The output of the reactor was connected to a volumetric flow meter, which measured the volume of generated hydrogen at standard pressure and under controlled temperature conditions.

To ensure a complete reaction and the accuracy of the determination, each test was conducted for 8 h, allowing sufficient time for the reaction to be completed. Furthermore, triplicate tests were performed for each sample, providing reliable data for analysis and reducing the experimental error.

2.5. Performed tests

The study utilized a full 2'4 factorial matrix, resulting in 16 tests for both sub-fractions. The tests covered a range of performance parameters, as shown in Table 1. The focus was on two key concentration parameters: grade valuable yield (Rc) and grade. Both concentration parameters are calculated using Equations (2) and (3) respectively.

\[
grade(g/kg) = \frac{Met_p}{mass_p}
\]

\[
Rc(\%) = \frac{Met_p}{Met_r} \cdot 100
\]

Additionally, two concentration parameters are described: enrichment, and mass yield. Both concentration parameters are calculated using Equations (4) and (5) respectively.

\[
enrichment(ad) = \frac{grade_p}{grade_r}
\]

\[
massyield(\%) = \frac{mass_p}{mass_r} \cdot 100
\]

where: Metₚ (g) is the metal quantity in the product; massₚ (kg) is the total quantity of the product; Metₜ (g) is the metal quantity in the raw sample; gradeₚ (g/kg) is the grade of the product; gradeₜ (g/kg) is the grade of the raw sample; massₜ (kg) is quantity of the raw sample.

## Page 5

2.6. Statistical analysis

The statistical analysis proposed for this model was performed by the regression function of the Microsoft Excel data analysis tool. This model generates a multiple regression equation (Equation (6) to predict the dependent variable (Y) based on the independent variables (X1 to Xn). The equation includes the regression coefficients (b₀ to bₙ), where b₀ represents the value of Y when all independent variables are zero.

\[
\hat{Y} = b_0 + b_1X_1 + b_2X_2 + \cdots + b_nX_n \tag{6}
\]

The regression coefficients were obtained using the Ordinary Least Squares (OLS) method, which minimizes the sum of squared differences between the observed and predicted values.

In addition to the regression equation, the Excel data analysis tool provides an ANOVA statistical analysis for each analyzed factor. This analysis evaluates the statistical significance of the overall model and of each individual coefficient. It determines whether the variations in these coefficients have a significant impact on the model's outcome. In this statistical model, a 90% confidence interval has been established, and an initial constant b₀ equal to 0 has been set for the regression equation.

3. Results and discussion

Table 2 presents the obtained results. As observed in the different tests conducted, small variations in the operating parameters generate significant variations in the concentration parameters. Therefore, as demonstrated by other authors the optimization of these parameters is essential to improving the collection of these valuable materials (Kumar and Venugopal, 2017; Panda et al., 2012; Tripathy et al., 2016). More specifically, Jordão et al. demonstrated the importance of variations in shaking table working parameters for concentrating copper and aluminum into a single dense concentrate product (Jordão et al., 2016).

The input IBA fraction < 500 μm had a grade of 5.3 g/kg for aluminum and 2.2 g/kg for copper. In comparison, the IBA fraction 500–2000 μm showed higher grades of 12.3 g/kg for aluminum and 2.6 g/kg for copper.

Analyzing the results for the IBA < 500 μm in Table 2, the best grade for aluminum was 6.97 g/kg (test No. 15), while the highest Rc of 98.7% was obtained in test number 8. For copper in the dense product, the highest grade of 99.9 g/kg, i.e., 45 times higher grade than in the input fraction, was obtained in test number 12. The highest Rc was 81.4% in test 15, although the grade was only 19.7 g/kg.

In the case of IBA fraction 500–2000 μm, as shown in Table 2, the highest grade for aluminum (15.44 g/kg) was obtained in test number 6, while the best Rc (94.4%) was achieved in test number 8. For copper collection in the dense product, the highest grade (43.8 g/kg) was observed in test number 12, and the best Rc (74.1%) was obtained in test number 7. It is thus clear that both high Rc and high grade cannot be achieved simultaneously.

These results highlight the performance of different tests in terms of

Table 2
Results of the test performed.

| Test    | SA | SF | WW | HT | mass yield [%] | Aluminum Grade [g/kg] | Valueable yield [%] | Enrichment [ad] | Copper Grade [g/kg] | Valueable yield [%] | Enrichment [ad] |
|----------|----|----|----|----|------------------|-------------------------|-------------------------|------------------|-------------------------|-----------------|
| IBA < 500 μm raw material | -  | -  | -  | -  | 5.3              | -                      | -                      | 2.2                | -                      | -               |
| 1          | 7  | 260| 10 | 2  | 2.49            | 6.00 ± 0.11            | 95.3 ± 1.8             | 1.13                 | 2.7 ± 0.9              | 3.1 ± 0.9           |
| 2          | 7  | 260| 10 | 2  | 2.40            | 5.15 ± 0.05            | 82.7 ± 0.8             | 0.97                 | 27.6 ± 2.9             | 30.1 ± 3.2           |
| 3          | 7  | 260| 18 | 2  | 5.56            | 6.85 ± 0.23            | 93.6 ± 3.2             | 1.29                 | 1.9 ± 0.1              | 4.9 ± 0.4            |
| 4          | 7  | 260| 18 | 2  | 3.33            | 6.17 ± 0.11            | 84.5 ± 1.5             | 1.16                 | 19.0 ± 1.5             | 28.8 ± 2.3           |
| 5          | 7  | 300| 10 | 2  | 4.09            | 5.27 ± 0.13            | 74.3 ± 1.9             | 0.99                 | 10.3 ± 0.3             | 19.2 ± 0.1           |
| 6          | 7  | 300| 10 | 2  | 2.46            | 5.48 ± 0.10            | 89.2 ± 1.6             | 1.03                 | 21.9 ± 1.2             | 24.5 ± 1.3           |
| 7          | 7  | 300| 18 | 2  | 5.85            | 5.83 ± 0.14            | 81.4 ± 2.0             | 1.10                 | 11.7 ± 1.1             | 31.2 ± 2.0           |
| 8          | 7  | 300| 18 | 2  | 1.90            | 6.09 ± 0.05            | 98.7 ± 0.9             | 1.15                 | 17.1 ± 0.0             | 14.8 ± 0.1           |
| 9          | 13 | 260| 10 | 2  | 4.40            | 5.28 ± 0.05            | 76.4 ± 0.7             | 1.00                 | 14.4 ± 0.2             | 28.8 ± 0.5           |
| 10         | 13 | 260| 10 | 2  | 4.22            | 5.76 ± 0.07            | 88.8 ± 0.8             | 1.09                 | 35.1 ± 1.2             | 67.2 ± 2.3           |
| 11         | 13 | 260| 18 | 2  | 5.80            | 6.05 ± 0.10            | 90.4 ± 1.4             | 1.14                 | 12.3 ± 0.6             | 32.3 ± 1.6           |
| 12         | 13 | 260| 18 | 2  | 0.73            | 5.42 ± 0.09            | 93.7 ± 1.6             | 1.02                 | 99.9 ± 10.5            | 33.2 ± 3.5           |
| 13         | 13 | 300| 10 | 2  | 5.19            | 5.89 ± 0.14            | 79.4 ± 1.9             | 1.11                 | 17.0 ± 1.4             | 40.1 ± 4.1           |
| 14         | 13 | 300| 10 | 2  | 2.06            | 5.53 ± 0.10            | 90.7 ± 1.6             | 1.04                 | 64.8 ± 1.1             | 60.8 ± 1.1           |
| 15         | 13 | 300| 18 | 2  | 9.11            | 6.97 ± 0.16            | 88.1 ± 2.0             | 1.32                 | 19.7 ± 1.4             | 81.4 ± 1.7           |
| 16         | 13 | 300| 18 | 2  | 3.87            | 5.72 ± 0.13            | 85.3 ± 2.0             | 1.08                 | 35.4 ± 2.9             | 62.2 ± 5.1           |
| average standard deviation IBA 500–2000 μm raw material | - 

## Page 6

grade and Rc for aluminum and copper. The test numbers represent specific combinations of the studied parameters, allowing for the identification of optimal outcomes for each parameter of interest.

3.1. Statistical analysis and ANOVA model

3.1.1. Statistical model performed for the IBA fraction < 500 μm

The ANOVA analysis conducted for the collection of elemental aluminum revealed F-significance values of 7.36E-12 for grade and 2.57E-11 for Rc. According to the statistical analysis, SF is a statistically significant working parameter in both models, while WW is only significant in terms of grade. The ANOVA analysis for copper collection yielded F-significance values of 3.1E-5 for grade and 6.24E-6 for Rc. The model indicates that SA is a statistically significant working parameter for both concentration parameters, while HT is only statistically significant for Rc. However, test number 12 was excluded from the statistical analysis for copper collection due to its grade value deviating from the mean value by more than 2.5 times the standard deviation.

The regression equations for elemental aluminum collection (Equations (7) and (8) indicate that HT has a significant influence on both concentration parameters. The regression equations have R-squared values greater than 0.99. Increasing the HT value improves Al Rc while decreasing its grade. Additionally, setting the other working parameters to their upper values yields the best possible results in both concentration parameters. For copper collection, the regression equations (Equations (9) and (10) reveal that the WW working parameter has a decisive influence on the results. Increasing WW values decreases copper grade while increasing Rc. For best results, SA and HT should be set to their upper values (respectively 13 mm and 6°), while SF should be set to the lower value (260 shakes/min). The R-squared value for both regression equations is higher than 0.94.

Grade Fine Al [g/kg] = 0.021·SA + 0.016·SF + 0.094·WW - 0.065·HT (7)

Rc Fine Al [%] = 0.310·SA + 0.229·SF + 0.965·WW + 1.493·HT (8)

Grade Fine Cu [g/kg] = 2.255·SA - 0.030·SF - 0.863·WW + 4.95·HT (9)

Rc Fine Cu [%] = 5.249·SA - 0.108·SF + 0.253·WW + 2.930·HT (10)

To explain the observed trends in the regression equations, a technological justification is provided based on theories presented in manuals and specialized literature (Abols and Grady, 2008; Gupta and Yan, 2016). Table 3 displays the percentage influence of each operating parameter on the grade and Rc results obtained.

For elemental aluminum, higher values of SA, SF, and WW increase the values of both concentration parameters. SA and SF facilitate quick material dispersion over the separation table based on density, while WW forms a settling bed against the riffles and pulls particles into the collection zone. Thus, higher values of these parameters lead to the rapid isolation of aluminum in the light material collection zone and even the classification of particles containing denser aluminum grains as light material. In the case of HT, increasing its value results in higher Rc and lower grade. The higher desk tilt allows denser particles, potentially consisting of elemental aluminum grains, to be collected together with other denser grains in the lighter collection zone.

For copper, SF does not exhibit a significant influence. Similar to aluminum, a higher SA value enables rapid material dispersion based on density, while higher HT values allow the densest materials to reach the dense collection zone. Increasing WW decreases grade and increases Rc. This is likely due to dense particles, containing copper grains, sinking rapidly due to water turbulence against the riffles, while light particles pass through the riffles, ultimately leading to their sorting at the end of the desk in the dense product collection zone. This explanation is supported by the detailed description of the physical processes to which the particles are subjected in the WST provided by Gupta and Yan (Gupta and Yan, 2016).

3.1.2. Statistical model performed for the fraction 500–2000 μm

The developed ANOVA model reveals F-significance values of 1.2E-12 for grade and 9.7E-11 for Rc in the case of elemental aluminum collection in the light product. According to the model, SA and HT are statistically significant working parameters for grade, while SF, WW, and HT are statistically significant for Rc. For copper, the F-significance values are 4.42E-6 for grade and 4.95E-5 for Rc, WW and HT are statistically significant working parameters for grade, while no parameter is considered statistically significant for Rc.

The regression equations developed for aluminum (Equations (11) and (12) have R-squared values greater than 0.99. These equations highlight the importance of SF as a critical parameter in both cases. With fixed upper values for SA, WW, and HT, increasing SF improves the grade concentration parameter while decreasing the Rc value. For copper, the regression equations (Equations (13) and (14) indicate that the highest values are obtained with the upper values of SA and WW. Increasing SF decreases grade while increasing Rc. In the case of HT, the upper value increases grade and decreases Rc. The R-squared value is 0.92 for the grade regression equation and 0.87 for Rc.

Grade Gross Al [g/kg] = 0.031·SA + 0.037·SF + 0.115·WW + 0.270·HT (11)

Rc Gross Al [%] = 0.156·SA - 0.078·SF + 2.924·WW + 6.249·HT (12)

Grade Gross Cu [g/kg] = 0.321·SA - 0.065·SF + 1.163·WW + 2.760·HT (13)

Rc Gross Cu [%] = 1.572·SA + 0.034·SF + 1.089·WW - 0.367·HT (14)

The analysis of the influence of each working parameter for elemental aluminum collection from a technical perspective indicates that all working parameters should be set to their upper values, except for SF in the case of recovery. Similar to the fraction < 500 μm, higher SA values allow for quick material splitting on the desk and its classification based on density. Higher WW and HT values ensure that lighter particles leave the sorting desk quickly, leading to the collection of most light particles containing elemental aluminum in the light product zone. However, in

Table 3
Parameters of the regression equation. Statistical significance and influence of the working parameters.

| <500 μm | SA | SF | WW | HT | R-Squared value |
|----------|----|----|----|----|------------------|
|          | Coefficient | Influence | Coefficient | Influence | Coefficient | Influence | Coefficient | Influence |
| <500 μm | grade Al [g/kg] | 0.021 | 7.0 % | 0.016 | 36.4 % | 0.094 | 42.0 % | -0.065 | 14.6 % | 0.907 |
|          | Rc Al [%] | 0.310 | 7.5 % | 0.229 | 37.0 % | 0.965 | 31.3 % | 1.493 | 24.2 % | 0.905 |
|          | grade Cu [g/kg] | 2.255 | 32.6 % | -0.030 | 2.9 % | -0.863 | 16.7 % | 4.955 | 47.8 % | 0.786 |
|          | Rc Cu [%] | 5.249 | 63.5 % | -0.108 | 8.7 % | 0.253 | 4.1 % | 2.930 | 23.6 % | 0.767 |
| 500–2000 μm | grade Al [g/kg] | 0.031 | 4.7 % | 0.037 | 37.3 % | 0.115 | 17.3 % | 0.270 | 40.7 % | 0.910 |
|          | Rc Al [%] | 0.156 | 1.6 % | -0.078 | 5.3 % | 2.924 | 29.7 % | 6.249 | 63.4 % | 0.903 |
|          | grade Cu [g/kg] | 0.321 | 6.9 % | -0.065 | 9.2 % | 1.163 | 24.9 % | 2.760 | 59.0 % | 0.801 |
|          | Rc Cu [%] | 1.572 | 48.3 % | 0.034 | 7.0 % | 1.089 | 33.4 % | -0.367 | 11.3 % | 0.729 |

*Underlined are the statistically significant working parameters.

## Page 7

the case of SF, higher values increase the material dispersion, causing particles with elemental aluminum grains to be collected as mixed material. As a result, the Al Rc is reduced while the grade increases.

For copper, the upper values of SA and WW improve the results for both concentration parameters, similar to elemental aluminum. Increasing SF decreases the copper grade but increases its Rc. Similarly, higher SF values lead to the displacement of less dense particles into the dense collection zone, reducing the copper grade while increasing its Rc by collecting less dense particles that may contain small copper grains. Moreover, the upper value of HT ensures a better collection of lighter particles, allowing only the denser particles to reach the dense collection zone. Also in this case, Gupta and Yan have described these physical phenomena in depth, which explains the differences in the collection of materials founded by varying these parameters (Gupta and Yan, 2016).

3.2. Choice of WST working parameters value

3.2.1. Choice of WST working parameter values for the IBA < 500 μm

To optimize WST separation results for both elemental aluminum and copper, it is recommended to maintain SA at its maximum value while adjusting the other parameters based on the target concentration parameters and metal type. For elemental aluminum, keeping SA, SF, and WW at their upper values but decreasing HT improves Rc while, at the same time, reducing grade. For copper, set SA and HT to their upper values and SF to its lower value. Increasing WW enhances copper Rc but decreases its grade. Fig. 3 illustrates the impact of these parameters on elemental aluminum and copper.

In the case of the IBA fraction < 500 μm, the focus is on maximizing both the copper grade and its Rc due to its higher market value compared to the lightweight product intended to be used for aerated concrete production. Setting SA to its upper value has a great influence on the collection of both metals, while setting SF to its lower value highly influences the elemental aluminum grade and Rc values, while not being as relevant in the case of copper (see Table 3). Concentration parameters are then optimized by studying the influence of HT and WW variations (Fig. 4). HT should be set to its maximum value due to its significant impact on copper grade, while WW is the most influential parameter for optimization. Therefore, to maximize the copper grade, SA, SF, and HT should be set to their upper values and WW to its lower value, resulting in concentration parameter values of 41.49 g/kg and 55.91 % for copper, and 5.70 g/kg and 91.25 % for aluminum. For the Rc optimization, all parameters should be set to their maximum values, resulting in 34.58 g/kg and 57.83 % for copper, and 6.45 g/kg and 98.97 % for elemental aluminum.

By optimizing the WST for copper recovery, the elemental aluminum concentration parameters increase significantly with respect to its optimization with respect to grade. From a technological point of view, these working parameter configurations seem to be the most restrictive: upper values of SA and SF allow the rapid dispersion of the particles along the desk surface improving the concentration parameters of the elemental aluminum. However, in the case of improved copper collection parameters, research shows that an increase in SA must lead to a decrease in SF in order to maintain the same transport velocity of dense particles, which confirms the present research (Gupta and Yan, 2016). The upper values of WW enable the swift collection of light particles in the light product, increasing both concentration parameters in the case of elemental aluminum, while having a negative influence on copper grade. The upper value of HT improves the collection of copper (greatly so in terms of grade), although it has a negative effect on the elemental aluminum grade since higher tilt values may cause particles with higher densities to be collected as light product, whereas denser particles would not be affected by this factor and would be more accurately collected as dense product (see Table 3).

Therefore, the configuration of the working parameters in relation to the copper grade seems to be optimal for both target elements. The lower grade obtained in the case of copper can be alleviated by further treatments such as magnetic separators or DMS.

3.2.2. Choice of WST working parameter values for the IBA 500–2000 μm

The individual maximization of elemental aluminum collection involves varying the SF values while keeping the other working parameters fixed at their upper values. When the SF value is increased, the grade of elemental aluminum significantly increases, while Rc slightly decreases (see Table 3).

On the other hand, the optimization of copper collection is based on the variation of both SF and HT values, while keeping SA and WW fixed at their maximum values. The trends observed for each concentration parameter are depicted in Fig. 5.

Based on these factors, the optimization of working parameters focuses on achieving optimal copper concentration values. For grade optimization, SA, WW, and HT should be set at their maximum values, while SF should be set at its minimum value. This optimization, according to the equations displayed, results in concentration parameter values of 26.31 g/kg and 42.22 % for copper, and 13.86 g/kg and 74.13 % for aluminum.

For Rc optimization, the optimal parameter settings are SA, SF, and WW at their upper values, and HT at its lower value. With these settings, according to the equations displayed, the concentration values obtained

Fig. 3. a) Influence of HT in elemental aluminum grade and valuable yield in the fine fraction <500 microns; b) Influence of WW in copper grade and valuable yield in the fine fraction <500 microns.

## Page 8

are 7.16 g/kg and 45.80 % for copper, and 13.72 g/kg and 33.51 % for aluminum. This configuration achieves worse results for elemental aluminum than the previous configuration. The lower HT value drastically reduces both the grade and the Rc of elemental aluminum since this inclination would allow the light particles to have a longer residence time in the separation device, leading to particles composed of aluminum grains being collected as a mixed product.

Therefore, the first configuration would be considered optimal, and ideally, the lower Rc could be alleviated by reprocessing the obtained mixed product, which is theoretically rich in copper particles.

4. Conclusion

The current research presents the influence of the most important working parameters of the WST on the Rc of elemental aluminum and copper from the IBA fine fraction. For this study, a series of tests have been carried with two particle size granulometric products: below 500 μm and 500–2000 μm. For this research, a statistical analysis has been developed based on the study of regression equations and the ANOVA model, analyzing for each metal and each granulometric product two concentration parameters, the grade and the Rc. The most relevant conclusions of this study are described below:

The WST has been proven to be a suitable device for the recovery of valuable elements such as copper. Analyses showed copper grade increases in the dense product of up to 45 times in the fine product and more than 15 times in the coarse product. The Rc of copper in the dense product was over 70 % in some of the tests performed.

The studies carried out show that, although the WST configuration has traditionally been carried out on a trial-and-error basis, the optimal configuration drastically improves the concentration values of the products to be recovered. Although the trends of the effect of the working parameters can be generalized from this case, device optimization must be carried out according to the element to be recovered and the material particle size.

The statistical analysis performed by the ANOVA model shows statistical significance in the following working parameters:

- In the case of products below 500 μm the SF and WW for aluminum grade, SF for aluminum Rc, SA and HT for copper grade and Sa for copper Rc.
- In the case of the 500–2000 μm product, the SF, WW, and HT are statistically significant for both concentration parameters on elemental aluminum and SF and HT were significant for the copper grade parameter.

According to the obtained results, in all the cases studied, the SA operating parameter should be kept at the maximum value studied (13 mm). Although the equipment with which this study was carried out does not allow for greater amplitude of the shakes, other industrial equipment has the possibility of greater amplitude ranges. This raises the possibility that higher amplitude could improve the concentration parameters.

The working parameters of the equipment can only be set to the maximization of one of the studied concentration parameters for one of the metals. Due to the market price of each of the metals (approximately 9000 \( \frac{1}{2} \) copper and 2500 \( \frac{1}{2} \) aluminum as of January 2023), the

## Page 9

proposed maximization is mostly focused on the copper collection.

For the product below 500 μm, the best configuration is obtained with the upper values of the 4 working parameters. While in the case of SF this value is not optimal for copper, the improved concentration parameters in the case of aluminum (above 35%) mitigate the loss, which is lower than 9% in the case of copper. This configuration thus results in 34.58 g/kg and 57.83% for copper, and 6.45 g/kg and 98.97% for elemental aluminum.

In the case of the coarse product, the optimal configuration for both metals is obtained by setting the upper values of SA, WW, and HT and the lower value of SF. This configuration improves the copper grade by 59% while slightly decreasing both the copper Rc value and the aluminum grade. Achieved results are 26.31 g/kg and 42.22% for copper, and 13.86 g/kg and 74.13% for aluminum.

5. Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this work the authors used chatGpt merely to check and improve the language style of the text. After using this tool, the authors reviewed and edited the content as needed and take full responsibility for the content of the publication.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Acknowledgements

This project is co-financed from the state budget by the Technology Agency of the Czech Republic under EPSILON Programme (project TH72020002) and ERA-MIN2 co-funded by the Horizon2020 programme of the European Union.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.wasman.2023.12.030.

References

Abols, J.A., Grady, P.M., 2008. Maximizing gravity recovery through the application of multiple gravity devices.
Álvarez, M., Muñiz Sierra, H., Lasheras, F., de Cos Juez, F., 2017. A parametric model of the LARCODEMS heavy media separator by means of multivariate adaptive regression splines. Materials 10, 729. https://doi.org/10.3390/ma10070729.
Aslan, N., 2007. Modeling and optimization of Multi-Gravity Separator to produce celestite concentrate. Powder Technol. 174, 127–133. https://doi.org/10.1016/J.POWTEC.2007.01.007.
Aubert, J., Husson, B., Sarramone, N., 2006. Utilization of municipal solid waste incineration (MSWI) fly ash in blended cementPart 1: Processing and characterization of MSWI fly ash. J. Hazard. Mater. 136, 624–631. https://doi.org/10.1016/j.jhazmat.2005.12.041.

## Page 10

Back, S., Sakanakura, H., 2022. Comparison of the efficiency of metal recovery from wet-and dry-discharged municipal solid waste incineration bottom ash by air table sorting and milling. Waste Manag. 154, 113–125. https://doi.org/10.1016/J.WASMAN.2022.08.023. Back, S., Ueda, K., Sakanakura, H., 2020. Determination of metal-abundant high-density particles in municipal solid waste incineration bottom ash by a series of processes: Sieving, magnetic separation, air table sorting, and milling. Waste Manag. 112, 11–19. https://doi.org/10.1016/J.WASMAN.2020.05.002. Blasenbauer, D., Huber, F., Mühl, J., Fellner, J., Lederer, J., 2023. Comparing the quantity and quality of glass, metals, and minerals present in waste incineration bottom ashes from a fluidized bed and a grate incinerator. Waste Manag. 161, 142–155. https://doi.org/10.1016/J.WASMAN.2023.02.021. Brunner, P.H., Rechberger, H., 2015. Waste to energy – key element for sustainable waste management. Waste Manag. 37, 3–12. https://doi.org/10.1016/J.WASMAN.2014.02.003. Carvalho, T., Agante, E., Durão, F., 2006. Mathematical Modelling of Wet Shaking Table Applied to Plastics Separation. IFAC Proc. Volumes 39, 115–120. https://doi.org/10.1016/S1474-6670(17)30123-4. Chimenos, J.M., Fernández, A.I., Nadal, R., Espiell, F., 2000. Short-term natural weathering of MSWI bottom ash. J. Hazard. Mater. 79, 287–299. https://doi.org/10.1016/S0304-3894(00)00270-3. Chimenos, J.M., Fernández, A.I., Miralles, L., Segarra, M., Espiell, F., 2003. Short-term natural weathering of MSWI bottom ash as a function of particle size. Waste Manag. 23, 887–895. https://doi.org/10.1016/S0956-053X(03)00074-6. del Valle-Zermeño, R., Gómez-Manrique, J., Giro-Paloma, J., Formosa, J., Chimenos, J. M., 2017. Material characterization of the MSWI bottom ash as a function of particle size. Effects of glass recycling over time. Sci. Total Environ. 581–582, 897–905. https://doi.org/10.1016/J.SCITOTENV.2017.01.047. eurostat, 2023. Municipal waste statistics - Statistics Explained [WWW Document]. eurostat Statistics Explained. URL https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Municipal_waste_statistics (accessed 6.27.23). Falconer, A., 2003. Gravity Separation: Old Technique/New Methods. Phys. Sep. Sci. Eng. 12, 31–48. https://doi.org/10.1080/1478647031000104293. Gent, M.R., Menéndez, M., Muniz, H., Torno, S., 2015. Recycling of a fine, heavy fluff automobile shredder residue by density and differential fragmentation. Waste Manag. 43, 421–433. https://doi.org/10.1016/J.WASMAN.2015.06.010. Gupta, A., Yan, D., 2016. Mineral Processing Design and Operations: An Introduction: Second Edition, Mineral Processing Design and Operations: An Introduction. Second Edition. Elsevier Inc. Holm, O., Wollik, E., Bley, J.T., 2017. Recovery of copper from small grain size fractions of municipal solid waste incineration bottom ash by means of density separation. Int. J. Sustain. Eng. 11, 250–260. https://doi.org/10.1080/19397038.2017.1355415. Hu, B., Rem, P.C., Winckel, T.P.M. van de, 2009. Fine Heavy Non-Ferrous and Precious Metals Recovery in Bottom Ash Treatment 8. Huber, F., 2020. Modelling of material recovery from waste incineration bottom ash. Waste Manag. 105, 61–72. https://doi.org/10.1016/J.WASMAN.2020.01.034. Inkaew, K., Saffarzadeh, A., Shimaoka, T., 2016. Modeling the formation of the quench product in municipal solid waste incineration (MSWI) bottom ash. Waste Manag. 52, 159–168. https://doi.org/10.1016/J.WASMAN.2016.03.019. Jordão, H., Sousa, A.J., Carvalho, M.T., 2016. Optimization of wet shaking table process using response surface methodology applied to the separation of copper and aluminum from the fine fraction of shredder ELVs. Waste Manag. 48, 366–373. https://doi.org/10.1016/J.WASMAN.2015.10.006. Kaza, S., Yao, L.C., Bhada-Tata, P., Van Woerden, F., 2018. What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050, What a Waste 2.0: A Global Snapshot of Solid Waste Management to 2050. Washington, DC: World Bank, Washington DC. https://doi.org/10.1596/978-1-4648-1329-0. Kumar, S., Venugopal, R., 2017. Performance analysis of jig for coal cleaning using 3D response surface methodology. Int. J. Min. Sci. Technol. 27, 333–337. https://doi.org/10.1016/j.ijmst.2017.01.002. Loginova, E., Volkov, D.S., van de Wouw, P.M.F., Florea, M.V.A., Brouwers, H.J.H., 2019. Detailed characterization of particle size fractions of municipal solid waste incineration bottom ash. J. Clean. Prod. 207, 866–874. https://doi.org/10.1016/J.JCLEPRO.2018.10.022. Maisel, F., Chancerel, P., Dimitrova, G., Emmerich, J., Nissen, N.F., Schneider-Ramelow, M., 2020. Preparing WEEE plastics for recycling – How optimal particle sizes in pre-processing can improve the separation efficiency of high quality plastics.

