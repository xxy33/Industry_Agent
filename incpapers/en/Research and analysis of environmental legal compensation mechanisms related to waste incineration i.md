## Page 1

Research and analysis of environmental legal compensation mechanisms related to waste incineration in the context of "double carbon"Yuanfei Gao<sup>1\*</sup> and Ruosu Gao<sup>2</sup>  

Yuanfei Gao 2011010017@xufe.edu.cn  

SPECIALTY SECTION This article was submitted to Environmental Informatics and Remote Sensing, a section of the journal Frontiers in Ecology and Evolution  

RECEIVED 27 June 2022 ACCEPTED 17 August 2022 PUBLISHED 06 September 2022  

CITATION Gao Y and Gao R (2022) Research and analysis of environmental legal compensation mechanisms related to waste incineration in the context of "double carbon". Front. Ecol. Evol. 10:979482. doi: 10.3389/fevo.2022.979482  

COPYRIGHT © 2022 Gao and Gao. This is an open-access article distributed under the terms of the Creative Commons Attribution License (CC BY). The use, distribution or reproduction in other forums is permitted, provided the original author(s) and the copyright owner(s) are credited and that the original publication in this journal is cited, in accordance with accepted academic practice. No use, distribution or reproduction is permitted which does not comply with these terms.  

In the context of "double carbon," waste disposal has become a critical issue so far, and how to deal with it is the key to ensuring compliance with the double carbon target, the most practical treatment is still incineration, and how to establish the site selection and legal compensation mechanism is crucial. This paper establishes an environmental dynamic monitoring system for waste incineration power plants based on the Gaussian model and successfully solves the health risk of surrounding residents. Regarding the economic compensation issues, we first applied the AHP to analyze the pollutants comprehensively, constructed the judgment matrix, and conducted a consistency test, determined the weight of each index, and integrated various emissions into one pollutant, which is convenient for the concentration of pollutants. Then, by taking into account the effects of wind direction, rainfall, topography, and other factors on the diffusion of pollutants, we calculated the pollutants around the waste incineration power plant site based on the "elevated continuous point source" diffusion model. To obtain the concentration distribution, monitoring points were set up at representative locations, and the environmental monitoring system of the waste incineration power plant was established. Finally, Matlab software was used to draw the contour map of pollutant concentration, and the concentration level of pollutants was divided according to waste incineration. Given the income of the power plant, the economic level of the surrounding residents, the amount of compensation from the local government, and the pollution level, economic compensation plans for the surrounding residents were developed. Through analyzing the proposed compensation scheme, it can be known that the compensation scheme can satisfy the surrounding residents. The highlights of this paper can be described as follows: First, the analytic hierarchy process is used to comprehensively consider the pollutants,

## Page 2

simplifying the establishment process of the model. Second, the pollutant concentration is graded, and the concentration equivalent map is drawn to make the monitoring point layout more representative. The economic compensation plan is more reasonable and more convincing to the public.

KEYWORDS

environmental monitoring, compensation scheme, analytic hierarchy process, elevated continuous point source diffusion model, carbon neutrality, double carbon

Introduction

On September 22, 2020, President Xi Jinping announced at the 75th General Assembly General Debate that China will increase its national contribution, adopt more robust policies and measures, and strive to peak its carbon dioxide (CO₂) emissions by 2030 to achieve carbon neutrality by 2060. Carbon neutrality is a comprehensive goal that involves all sectors of the national economy and the whole process of social reproduction. Strong measures are needed to achieve peak and carbon neutrality, including source reduction, energy substitution, energy saving and efficiency improvement, recycling, process transformation, carbon capture and utilization, and other means. Achieving carbon peaking and carbon neutrality is a dynamic process that involves all aspects of society, including the transformation of energy technologies and production methods, the transformation of economic development methods, and the transformation of lifestyles. Compared with traditional sanitary landfills, waste incineration reduces the amount of CH₄ and CO₂ generated during landfill degradation, while incineration serves as an alternative to fossil fuels through resource utilization. In a region where incineration replaces landfills, it can be said that domestic waste disposal has achieved carbon peaking (Dongyue and Guangwei, 2021; Yanqing et al., 2021; Liu et al., 2022; Naqvi et al., 2022).

The “garbage siege” is a global problem, particularly prominent in today’s China. In 2012, the national municipal solid waste transportation volume reached 171 million tons, an increase of 13 million tons over 2010. The data shows that more than two-thirds of the cities in the country are facing the problem of a “garbage siege,” and the landfill has accumulated a total of 750,000 mu of land. Therefore, waste incineration has gradually become one of China’s primary means of garbage disposal. Municipal wastes are sorted and treated, the recyclable and harmful garbage is removed, and the remaining garbage is incinerated in an incinerator, which can avoid encroachment on a large amount of land and generate electricity and obtain a considerable economy via waste incineration. Benefit, However, due to various reasons such as poor government supervision and short-sighted investors, the waste incineration power plants built in various places have experienced increasing environmental pollution problems over the past few years, which significantly inhibits the promotion of waste incineration technology in China. The location selection of new waste incineration plants in the city has been increasingly difficult due to opposition from residents (Fan, 2018; Pu and Li, 2018; Wang, 2018; Yang et al., 2018; Yu et al., 2018).

The risk of environmental pollution caused by waste incineration plants is directly related to the scale of construction investment and the intensity of operational supervision. Due to the lack of scale effect, pollution control will also affect small-scale waste incineration plants, resulting in severe pollutant discharges, difficulty meeting new national emission standards, and a more significant environmental hazard. With the increase in urbanization level, land resources are becoming increasingly tense, and residents’ living standards are gradually increasing, and their environmental awareness is becoming stronger. Many public waste incineration projects have been publicly investigated during the EIA phase. The location selection of incineration plants is also becoming more and more difficult. Some of the completed waste incineration plants have sufficient environmental protection distance before the urban area planning. However, as the surrounding residents and factories are gradually approaching the waste incineration plant, some of the built incineration plants exert a particular impact on the surrounding environment. Residents around the incineration plants are accumulating and expressing their dissatisfaction. This phenomenon has seriously damaged the image of the waste incineration industry and even concealed its environmental benefits of waste reduction and resource utilization. Therefore, the location selection of existing urban waste treatment facilities is becoming more and more difficult. Currently, major cities in China are now tempted to replace small-scale incinerators with new large incinerators. However, large incineration plants have problems such as the high cost of garbage transportation and road construction. Therefore, studying the scale of construction of large incineration plants in different cities is worthwhile. In the operation supervision of waste incineration plants, measurement and monitoring are mainly carried out in waste incineration plants, and there is a lack of peripheral dynamic monitoring from the perspective of the surrounding environment. Therefore, forming an effective

## Page 3

TABLE 1 Daily rainfall (unit: mm) in Baoan district (G3531) from 2011-04 to 2012-03.

| Year day | 11.4 | 11.5 | 11.6 | 11.7 | 11.8 | 11.9 | 11.1 | 11.11 | 11.12 | 12.1 | 12.2 | 12.3 |
|----------|------|------|------|------|------|------|------|-------|-------|------|------|------|
| 1        | 0    | 0    | 0    | 0.3  | 0    | 0.6  | 5.7  | 0     | 0     | 0     | 0     | 0     |
| 2        | 0    | 0    | 0    | 0    | 0    | 28.3 | 1.5  | 0     | 0     | 0     | 0     | 0     |
| 3        | 0    | 30.3 | 0    | 0    | 0    | 9.5  | 0.9  | 0     | 0     | 0     | 0.2   | 0     |
| 4        | 0    | 7.7  | 0    | 0    | 0    | 1    | 0.3  | 0.5   | 0     | 0     | 0     | 0     |
| 5        | 0    | 0.6  | 0    | 0    | 0    | 1.8  | 0    | 0     | 0     | 2.9   | 0     | 0     |

TABLE 2 EXCEL processing data results.

Wind direction frequency at the site of incineration plant

| Wind direction season | N | NE | e | SE | S | SW | W | NW |
|-----------------------|----|----|----|----|----|----|----|----|
| Spring                | 0.08 | 0.05 | 0.00 | 0.04 | 0.08 | 0.26 | 0.36 | 0.14 |
| Summer               | 0.17 | 0.22 | 0.11 | 0.10 | 0.05 | 0.06 | 0.15 | 0.14 |
| Autumn               | 0.01 | 0.00 | 0.01 | 0.02 | 0.03 | 0.65 | 0.24 | 0.02 |
| Winter               | 0.00 | 0.00 | 0.00 | 0.00 | 0.17 | 0.59 | 0.21 | 0.03 |
| The annual average    | 0.07 | 0.07 | 0.03 | 0.04 | 0.08 | 0.38 | 0.24 | 0.08 |

The average wind speed of each wind direction at the site of the incineration plant (unit:m/s)

| Spring | 1.08 | 1.5 | 0 | 2.07 | 3.05 | 2.41 | 3.05 | 2.29 |
| Summer | 2.36 | 1.92 | 1.62 | 1.52 | 1.6  | 2.32 | 2.28 | 3.18 |
| Autumn | 0    | 0    | 0.4 | 1.35 | 1.9  | 2.78 | 3.26 | 1.1  |
| Winter | 0    | 0    | 0  | 0    | 3.94 | 3.42 | 3.79 | 2.85 |
| The annual average | 2 | 1.85 | 1.51 | 1.61 | 3.13 | 2.03 | 3.01 | 2.64 |

The data given is not the year-round wind direction data, and some of the data is missing, resulting in slight error in wind speed statistics.

FIGURE 1
The dominant wind direction frequency map at the site of the waste incineration plant.

FIGURE 2
Contour map.

environmental monitoring system for all waste incineration plants is difficult (Cao and Zhang, 2017; Chen, 2017; Song and Gao, 2017; Wei, 2017; Wei and Wen, 2018; Zhang et al., 2021).

Environmental compensation is an essential manifestation of social equity. The location of urban waste treatment facilities in the provision of garbage disposal services for the entire city will inevitably impact the local environmental quality. The essence of this problem is the damaged areas in the urban development process, while other areas transport the garbage out of the local area and protect it. At the same time, the land is used for economic development to obtain income, and its essence is that the beneficiary is in the process of urban development. The environmental compensation mechanism can improve social equity to a certain extent, not only

## Page 4

to compensate for the psychological damage caused by the construction of sanitation facilities in the local area but also to compensate the residents for their reduction in economic income due to the use of land for sanitation facilities. Generally, the degree of opposition to the construction of sanitation facilities will naturally also decrease, so it is essential to establish an environmental compensation mechanism (Han, 2017; Li et al., 2017; Lu, 2017; Ma and Tsai, 2017; Qian et al., 2017; Zhao and Ren, 2017; Zhao et al., 2017; Ma et al., 2018).

Analysis of issues

Shenzhen plans to build a medium-sized waste incineration plant with a planned waste disposal capacity of 1,950 tons per day (including three incinerators capable of handling 650 tons of waste per day, with a smoke outlet height of 80 m, operating 24 h a day). To meet the need to build a dynamic monitoring system for the environment and make reasonable economic compensation for the surrounding residents based on potential pollution risks, relevant departments hope to comprehensively consider various factors that cause environmental pollution as well as hazards to the surrounding waste incineration plants (for example, incinerators). With consideration of the discharge amount of pollutants, the distance from the residential zone to the waste incineration plant, the wind direction, the weather conditions such as rainfall, the topography and the occlusion of the building, etc., a feasible dynamic monitoring and evaluation method is established based on scientific quantitative analysis to investigate the environmental impacts of waste incineration plants. A reasonable economic compensation plan is developed for potential environmental risks.

It is assumed that the emission of incinerators meets the national new pollutant discharge standards, and an environmental indicator monitoring method is designed according to the surrounding environment of the waste incineration plant to realize the reasonable emission of flue gas from the waste incineration plant. Based on the actual monitoring results of the designed environmental

TABLE 3 Judgment matrix scale.

| Serial number | Importance level | Cij assignment |
|---------------|-----------------|-----------------|
| 1             | i, j two elements are equally important | 1 |
| 2             | i element ratio j element is slightly important | 3 |
| 3             | i element ratio j element is obviously important | 5 |
| 4             | i element ratio j element is strongly important | 7 |
| 5             | i element ratio j element is extremely important | 9 |
| 6             | i element ratio j element is slightly less important | 1/3 |
| 7             | i element ratio j element is obviously not important | 1/5 |
| 8             | i element ratio j element is strongly unimportant | 1/7 |
| 9             | i element ratio j element is extremely unimportant | 1/9 |

TABLE 4 Judgment matrix of emissions versus emissions.

| B1 | C1 | C2 | C3 | C4 | C5 | C6 |
|----|----|----|----|----|----|----|
| C1 | 1  | 1/3| 1/5| 1/9| 9  | 7  |
| C2 | 3  | 1  | 1/3| 1/7| 9  | 7  |
| C3 | 5  | 3  | 1  | 1/5| 9  | 7  |
| C4 | 9  | 7  | 5  | 1  | 9  | 7  |
| C5 | 1/9| 1/9| 1/9| 1/9| 1  | 1/3|
| C6 | 1/7| 1/7| 1/7| 1/7| 3  | 1  |

## Page 5

Table 5 Judgment matrix of emissions to human hazards.

| B2 | C1 | C2 | C3 | C4 | C5 | C6 |
|----|----|----|----|----|----|----|
| C1 | 1  | 3  | 1/3 | 3  | 5  | 5  |
| C2 | 1/3 | 1  | 1/3 | 1  | 3  | 3  |
| C3 | 3  | 3  | 1  | 5  | 7  | 7  |
| C4 | 1/3 | 1  | 1/5 | 1  | 3  | 3  |
| C5 | 1/5 | 1/3 | 1/7 | 1/3 | 1  | 1  |
| C6 | 1/3 | 1/3 | 1/7 | 1/3 | 1  | 1  |

Table 6 Indicators of maximum eigenvalue and deviation consistency.

| B1 | B2 |
|----|----|
| λ   | 7.1256 | 6.1598 |
| CI  | 0.02093 | 0.03196 |

dynamic monitoring system, a rational risk-bearing economic compensation scheme for surrounding residents' is designed.

In the question, the emission of the incinerator is assumed to meet the national new pollutant discharge standards. Under this premise, it is necessary to comprehensively consider factors such as pollutant discharge amount, the distance from the residential area to the waste incineration plant, the wind direction, the rainfall, the topography, and the occlusion of the building. A feasible environmental monitoring system is established to determine the degree of building occlusion on the air's concentration and spread of pollutants. An economic compensation plan is developed for the surrounding affected residents. First, each influencing factor should be analyzed according to the data given.

Since the environmental indicators are detected as atmospheric pollutants, and there are many kinds of incinerator emissions, this paper intends to integrate multiple pollutants into one kind of emission to facilitate the calculation of emission concentration and the establishment of the evaluation system. Then, comprehensively considering the above factors, the model is built according to the site selection of waste incineration power, and the distribution of pollutant concentration around the waste incineration power plant is obtained. Monitoring points are set up at representative locations, and waste incineration power generation is under monitoring is realized. An economic compensation plan is developed for the surrounding residents by grading the pollutant diffusion concentration. Finally, the environmental monitoring system is evaluated in terms of its effectiveness, pertinence, and accuracy.

Model assumptions and symbolic descriptions

Model assumptions

(1) Hypothesis 1: According to the hypothesis SPD, the average wind speed in 10 min is the average wind speed per day and is the average wind speed at the exhaust port;

(2) Hypothesis 2: According to the topography and geomorphology around the site, the atmospheric stability is assumed to be Clevel;

(3) Hypothesis 3: Assume that the contaminant concentration is y, z, and the direction distribution is a normal distribution;

(4) Hypothesis 4: It is assumed that the contaminants are conserved during the diffusion process.

Model preparation

Before solving the problem, we first searched the website of the Shenzhen Meteorological Bureau. We obtained the wind direction and rainfall data at the waste incineration power plant site from 2011 to 2012. Then, EXCEL software was used to process the data. Finally, Google Earth software was applied to obtain information on topography, settlements, and buildings within a range of 1,000 m around the location of the waste incineration power plant.

Meteorological data of Shenzhen City in 2011–2012

In addition to the data on wind speed and wind direction shown in Annex 4, we also searched from the website of the Shenzhen Meteorological Bureau and found the average annual rainfall from 2011 to 2012. Some data are shown in Table 1.

Table 7 Average random consistency indicator of the judgment matrix.

| Order | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|------|----|----|----|----|----|----|----|----|----|----|
| RI   | 0.00 | 0.00 | 0.58 | 0.90 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 |

## Page 6

Data after EXCEL processing

The annual wind speed was statistically compiled by EXCEL, and the wind direction frequency and average anemometer of each season and year were obtained. The detailed results are shown in Table 2.

Dominant wind direction frequency map at the site of waste incineration plant

Using Google Earth software, the topographic map around the site of the waste incineration power plant was obtained. Then by integrating the annual average wind frequency rose diagram (Figure 1) into the topographic map, the dominant wind direction frequency map at the site of the waste incineration plant was obtained (see Figure 1).

Contour map around the site of the waste incineration plant

Using the Orvieto interactive map software, a contour map (see Figure 2) within a range of 1,000 m around the waste incineration power plant was drawn. The lower purple area in the figure refers to the mountain area, and the upper black area refers to the residential area.

Model establishment and solution

To solve the problem, a feasible dynamic monitoring and evaluation method was constructed to investigate the environmental impact of waste incineration plants, and a reasonable economic compensation plan was developed to offset potential environmental risks. According to the data in the question, many kinds of incinerator emissions exist. In order to facilitate the calculation of emission concentration, first, AHP is used to determine the weights of pollutants. Then the total emissions are converted into a “comprehensive” emission. Second, the atmospheric pollutant diffusion model is reused to determine the distribution of pollutant ground concentration. Since the waste incineration plant is located in the low hilly coastal area, the back mountain bay is distanced from the pollution source center, with terrain height lower than the height of the smoke outlet so that the surrounding terrain can be regarded as a simple terrain. The long-term atmospheric pollution model of the elevated continuous point source is used to make the contour map of the equal concentration, and the location of the maximum concentration drop is calculated. Considering the monitoring point layout scheme and the monitoring period, the dynamic monitoring system is constructed around the waste incineration power plant. Then actual and modeled data are combined into the environmental dynamic monitoring system. Finally, the pollution level is divided based on the pollutant concentration, the compensation area is divided based on the pollution level, and the economic compensation for the surrounding residents is determined based on the pollution concentration level and the number of contaminated days.

Determine the comprehensive concentration of pollutants in the exhaust vent

(1) Construction of emission assessment system for waste incineration power plants

According to the country's new pollutant discharge standards, there are six main types of pollutants: particulate matter, mercury, and lead. Meanwhile, considering the pollutant emissions and harm to the human body, a pollutant index evaluation system is established, as shown in Figure 3.

(2) Use AHP to determine the weight of each indicator
(1) Structure level analysis chart

Regarding the concentration index of the exhaust outlet, the analytic model is divided into three layers. The target layer is to determine the pollutant concentration, the criterion layer is to determine the pollutant discharge index, and the plan layer is to determine the pollutant type. The specific structure of the evaluation index system is shown in Figure 3.

(2) Construction of judgment matrix and consistency check

The relative importance of each factor in the criterion and indicator layers is given by consulting the data, and the judgment matrix is constructed. The two factors in the criterion layer can be regarded as equally crucial concerning the target layer. The relative importance of the two indicators in the

TABLE 8 CR analogy value.

| CR | B2 | B3 |
|----|----|----|
| CR | 0.02577 |

TABLE 9 Hierarchical single sorting and total sorting weights.

| Guidelines index | B1 | B2 | Total sortW |
|-------------------|----|----|--------------|
| C1               | 0.5 | 0.5 |              |
| C2               | 0.0872 | 0.2465 | 0.16685      |
| C3               | 0.1302 | 0.1174 | 0.1238       |
| C4               | 0.2156 | 0.4382 | 0.3269       |
| C5               | 0.5166 | 0.1080 | 0.3123       |
| C6               | 0.0189 | 0.0450 | 0.03195      |
| C6               | 0.0314 | 0.0450 | 0.0382       |

## Page 7

TABLE 10 Average wind speed of each wind direction throughout the year.

| Direction | N | NE | e | SE | S | SW | W | NW |
|-----------|----|----|----|----|----|----|----|----|
| \(u_x\) (m/s) | 2 | 1.85 | 1.51 | 1.61 | 3.13 | 2.03 | 3.01 | 2.64 |

criterion layer is 1–9 scaled (see Table 3), with appropriate scale values being introduced, as shown in Tables 4, 5.

Note: \(C_{ij} = \{2, 4, 6, 8, \frac{1}{2}, \frac{1}{4}, \frac{1}{6}, \frac{1}{8}\}\) indicates that the importance level is between \(C_{ij} = \{1, 3, 5, 7, 9, \frac{1}{3}, \frac{1}{5}, \frac{1}{7}, \frac{1}{9}\}\). These numbers are based on the intuition and judgment of people conducting qualitative analysis.

In the above process, a judgment matrix is established, which makes the judgment thinking mathematical, simplifies the problem analysis, and quantifies the pollutant index evaluation process. In addition, this decision-making method also helps to maintain consistency in judgment.

In the analytic hierarchy process, the negative mean of the remaining eigenvalues other than the largest eigenvalue of the judgment matrix is introduced, which is used as an indicator to measure the deviation of the judgment matrix.

\[
CI = \frac{\lambda_{\text{max}} - n}{n - 1}
\]

(1)

The larger the value of CI is, the greater the degree to which the judgment matrix deviates from complete consistency; The smaller the value of CI is (closer to 0), the better the consistency of the judgment matrix is.

The judgment matrix of Tables 5, 6 is calculated by MATLAB software, and the maximum eigenvalue of the judgment matrix and the deviation consistency index are obtained. The results are shown in Table 6.

It is agreed that for different levels of judgment matrices, the consistency error is different and the requirements for the value of CI are also different. To measure whether the judgment matrices of different orders have satisfactory consistency, it is necessary to use the average random consistency index of the judgment matrix. For the judgment matrix of 1–9 order, the values of RI are listed in Table 7.

When the order of matrix is 1 or 2, the judgment matrix always has complete consistency; when the order of matrix is greater than 2, the random consistency ratio CR is calculated:

\[
CR = \frac{CI}{RI}
\]

(2)

When \(CR < 0.1\), the judgment matrix is considered to have satisfactory consistency, otherwise the judgment matrix needs to be adjusted. According to the results in Table 7, take \(RI = 1.24\), the random consistency ratio of the two matrices in Tables 5, 6 can be obtained, as shown in Table 8.

Obviously, \(CR(B_1) < 0.1\), \(CR(B_2) < 0.1\), so both matrices have satisfactory consistency.

(3) Determine the weight of each indicator

The hierarchical single sorting problem can be converted to be the maximum eigenvalue and eigenvector problem of the computational judgment matrix. By normalizing the eigenvectors, the hierarchical ranking result can be obtained:

\[
w_1 = \begin{bmatrix}
0.0872 \\
0.1302 \\
0.2156 \\
0.5166 \\
0.0189 \\
0.0314
\end{bmatrix}, \quad w_2 = \begin{bmatrix}
0.2465 \\
0.1174 \\
0.4382 \\
0.1080 \\
0.0450 \\
0.0450
\end{bmatrix}
\]

The sorting method and result of the hierarchical order are shown in Table 9. The index level and the criterion layer are, respectively, multiplied by the following formula to obtain the total hierarchical ordering \(W\):

\[
w_i = \sum_{j=1}^{2} B_j C_{ij} \quad (i = 1, 2, 3, 4, 5, 6)
\]

(3)

3) Determine the comprehensive concentration of pollutants in the exhaust vent

By summation of the weights obtained above and the emission concentration of each pollutant \(C_F\), the "comprehensive" concentration of the overall pollutant discharge \(C_Z\) can be obtained, as shown in formula (4):

\[
C_Z = \sum_{i=1}^{6} W_i C_F (i = 1, 2, 3, 4, 5, 6)
\]

(4)

By substituting the data given in the question into (4), the \(C_Z\) is calculated to be \(113.795395 \, \text{mg/m}^3\).

**Establishment of pollutant diffusion model**

Since the site of waste incineration plant has a simple terrain, the influence of surrounding hills on the spread of atmospheric

## Page 8

contour map in N direction.

contour map in NE direction.

pollutants can be ignored. An elevated continuous point source diffusion model is adopted, with the projection point of the exhaust outlet on the ground as the coordinate origin, and the height is z. The flue gas diffuses downward in the wind direction after leaving the exhaust vent, and the ground concentration of the pollutant satisfies the diffusion formula of Gaussian mode:

## Page 9

z = 0, the concentration of pollutants at any point on the ground can be expressed as the ground concentration model of the elevated continuous point source:

\[
C(x, y, 0, H_e) = \frac{Q}{\pi u_x \sigma_y \sigma_z} \cdot \exp\left(-\frac{y^2}{2\sigma_y^2} - \frac{H_e^2}{2\sigma_z^2}\right) \tag{6}
\]

The maximum landing concentration occurs in the direction of the wind from the origin of the chimney, and then \( y = 0 \), and the ground concentration on the axis is:

\[
C(x, 0, 0, H_e) = \frac{Q}{\pi u_x \sigma_y \sigma_z} \cdot \exp\left(-\frac{H_e^2}{2\sigma_z^2}\right) \tag{7}
\]

\[
By\sigma_y^2 = 2E_{t,y}t = \frac{2E_{t,y}x}{u_x}, \sigma_z^2 = 2E_{t,y}t = \frac{2E_{t,z}x}{u_x}
\]

and (3) are available:

\[
C(x, 0, 0, H_e) = \frac{Q}{2\pi x \sqrt{E_{t,y}E_{t,z}}} \cdot \exp\left(-\frac{u_x H_e^2}{4E_{t,z}x}\right) \tag{8}
\]

Deriving x,

\[
\frac{dc}{dx} = \frac{Q}{2\pi x^2 \sqrt{E_{t,y}E_{t,z}}} \cdot \exp\left(-\frac{u_x H_e^2}{4E_{t,z}x}\right) + \frac{Q}{2\pi x^2 \sqrt{E_{t,y}E_{t,z}}} \cdot \exp\left(-\frac{u_x H_e^2}{4E_{t,z}x}\right) \tag{9}
\]

FIGURE 6
Flow chart for developing an economic compensation plan.

FIGURE 7
Location of monitoring point.

## Page 10

Let \(\frac{dc}{dx} = 0\), the distance at which the maximum landing concentration occurs is obtained:

\[
x_m = \frac{u_x H_c^2}{4E_{t,z}} = \frac{xH_c^2}{2\sigma_z^2} \tag{10}
\]

The maximum landing concentration is:

\[
C_m = C(x_m, 0, 0, H_c) = \frac{2Q\sqrt{E_{t,z}}}{\pi e u_x H_c^2\sqrt{E_{t,y}}} = \frac{2Q\sigma_z}{\pi e u_x H_c^2\sigma_y} \tag{11}
\]

For Equation (10), when \(x = x_m\), there are:

\[
\sigma_z |_{x=x_m} = \frac{H_c}{\sqrt{2}} \tag{12}
\]

Due to \(\sigma_z = (\frac{H_c}{2\xi}\sigma_z = \frac{H_c}{2x_m})1/2 \times 1/2\) and the diffusion of pollutants in the lateral direction is similar to the diffusion in the vertical direction, so \(\sigma_y\) with \(\sigma_z\) can be written as x. Function, i.e.:

\[
\sigma_y = \gamma_1 x^{\alpha_1} \tag{13}
\]

\[
\sigma_z = \gamma_2 x^{\alpha_2} \tag{14}
\]

Where \(\sigma_y, \sigma_z\) represent the diffusion coefficient; \(\gamma_1\) and \(\alpha_1\) represent the horizontally regression coefficient and regression index of the diffusion (y); \(\gamma_2\) and \(\alpha_2\) represent vertically regression coefficient and regression index of the diffusion parameter of the direction; \(\gamma_1, \alpha_1, \gamma_2, \alpha_2\) can be obtained by looking up the table according to different levels of atmospheric stability.

If substituting Equations (13) and (14) into Equation (7), we get:

\[
C(x, 0, 0, H_c) = \frac{Q}{\pi u_x\sigma_y\sigma_z} \cdot \exp(-\frac{H_c^2}{2\sigma_z^2}) = \frac{Q}{\pi u_x\gamma_1\gamma_2x^{\alpha_1+\alpha_2}} \cdot \exp(-\frac{H_c^2}{2\gamma_2^2x^{\alpha_2}}) \tag{15}
\]

Pair (15) to x find the partial guide, it can be found the model that can accurately calculate the maximum landing concentration of the elevated continuous point source:

\[
C_m(x_m) = C(x_m, 0, 0, H_c) = \frac{2Q}{\pi e u_x H_c^2 P_1} \tag{16}
\]

Where \(P_1 = \frac{2\gamma_1\gamma_2^{-\alpha_1/\alpha_2}}{(1+\frac{\alpha_1}{\alpha_2})^{\frac{1}{2}(1+\frac{\alpha_1}{\alpha_2})}H_c^{(1-\frac{\alpha_1}{\alpha_2})}e^{\frac{1}{2}(1-\frac{\alpha_1}{\alpha_2})}}\)

The distance at which the maximum landing concentration occurs is:

\[
x_m = (\frac{H_c}{\gamma_2})^{1/\alpha_2}(1+\frac{\alpha_1}{\alpha_2})^{-(1/2\alpha_2)} \tag{17}
\]

Table 10 shows the average wind speed of each wind direction throughout the year \(u_x\).

Pollutant emission Equals to the smoke outlet concentration \(C_\infty\) the product of the daily smoke flow, the daily handling flow rate of waste incineration plant can be given according to the item given in Annex 2. The daily processing capacity of the incineration plant is calculated on a proportional basis:

\[
Q = \frac{113.795395 \times (832.05 \times \frac{650}{350} \times 10000)}{24 \times 60 \times 60} = 20352 m^3/s
\]

The effective height of the elevated point source is the sum of the chimney height and the smoke lift height. Since the diameter of the exhaust port is not given in the question, the smoke lift height cannot be accurately calculated. Moreover, as the chimney itself has a high height, the smoke life height can be ignored;

Then \(H_e = H = 80 m\)

For the distance from the waste incineration plant along the wind direction, the value range is \(10 \sim 5000 m\);

For the distance from the waste incineration plant along the vertical wind direction, the range is \(-500 \sim 500 m\);

The model is solved by MATLAB software, and the distance between the maximum landing concentration and the maximum concentration in each direction is solved. The solution results are shown in Table 11. The concentration contour map of the direction N and NE, is shown in Figures 4, 5:

In Table 11, it can be seen from the established model (17) that the maximum concentration occurrence distance is the effective emission height \(H_e\), and the regression coefficient of the diffusion parameter is only related to the regression index, so the maximum concentration in each direction is 928.4540.

It can be seen from the calculation results that the maximum drop distance is independent of the wind speed of 928 m. At the point where the concentration determined by the model is the short-term average concentration, it is necessary to understand the long-term law of the change of pollutants with time and space from the perspective of long-term environmental monitoring. Due to the unique climate at the site, sudden heavy rain often occurs. Every time rainwater pollutants fall to the ground with rainwater, the pollution and concentration distribution caused by it are equal. Therefore, the influence of acid deposition is consistent with the impact level of air pollution. Moreover, due to the rain, the concentration of pollutants in the air is almost zero, and the short-term concentration is calculated again so that the model can achieve our goal.

In order to obtain a feasible dynamic monitoring and evaluation method for the environmental impacts of waste incineration plants, the elevated continuous point source diffusion model is adopted to discuss the problem of pollutant diffusion and its impact on surrounding residents to construct

## Page 11

TABLE 12 Division of compensation regions in the N direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 590                         | 1,700                             | 480                             |
|                             | 2,760                             | 430                             |

TABLE 13 Compensation area division in the NE direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 570                         | 1,810                             | 470                             |
|                             | 2,900                             | 420                             |

TABLE 14 Division of compensation area in E direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 530                         | 2,100                             | 450                             |
|                             | 3,280                             | 410                             |

TABLE 15 Compensation area division in the SE direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 540                         | 2,010                             | 450                             |
|                             | 3,150                             | 410                             |

TABLE 16 Division of compensation regions in the S direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 928                         | 928                             | 540                             |
|                             | 2,050                             | 460                             |

TABLE 17 Compensation area division in the SW direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | The inside diameter of            | The inside diameter of      |
| 590                         | 1,680                             | 480                             |
|                             | 2,730                             | 430                             |

a monitoring system and develop an economic compensation plan for surrounding residents. The specific process of developing an economic compensation plan is shown in Figure 6.

(1) Layout of monitoring points

According to the maximum concentration drop location, the maximum concentration position in eight directions is obtained to be 928 m. Monitoring points are placed to achieve the best monitoring results. It can be obtained from the wind frequency map that the dominant wind direction (southwesterly

## Page 12

TABLE 18 Compensation area division in the W direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | Outer diameter                  | The inside diameter          | Outer diameter          |
| 800                         | 1,080                            | 530                           | 2,110                       |
|                             |                                 | 460                           | 3,020                       |

TABLE 19 Compensation area division in the NW direction.

| First level compensation area | Second level compensation area | Third level compensation area |
|-----------------------------|---------------------------------|-----------------------------|
| The inside diameter of      | Outer diameter                  | The inside diameter          | Outer diameter          |
| 690                         | 1,310                            | 510                           | 2,300                       |
|                             |                                 | 450                           | 3,270                       |

FIGURE 8

Area division map.

wind) is significant throughout the year. Therefore, it is encrypted in the downwind direction and comprehensively considers the topographical factors, so that each monitoring point coincides with the monitoring environment air sensitive area, and is installed at the foothills and the top of the mountain. The essence of environmental monitoring is to study the impact of pollutants on people, the height of the sampling point should be set at the ground $1.5 \sim 2.0m$. The monitoring point should be updated every hour, or at 2:00, 5:00, 8:00, 11:00, 14:00, 17:00, 20:00, 23:00. The location of the monitoring point is shown in Figure 7.

(2) Division of compensation area

According to the theoretical data, the maximum concentration values in all wind directions are not equal. Due to the ambiguity and uncertainty of wind speed and wind direction, the minimum floor concentration value of

## Page 13

0.1046 in eight directions is used as the lower limit of the concentration for the first level compensation area. As the concentration difference is increasingly less significant, 0.0523 is taken as the lower limit of the concentration of the second level compensation region. Finally by looking up the data, the concentration value of 0.025 is used as the lower limit of the concentration of the third level compensation area. MATLAB is applied to solve the range in the eight wind directions, as shown in the following table (Tables 12-19).

In the tables above, the distances of the three concentration levels are marked out. If there is no data, the distance is out of range. Using the distance points of the eight wind directions, the compensation level curve is fitted, and the residents near the garbage incineration plant are considered to be subjected to other pollution. Therefore, the first level of compensation is also applied to the residents within the range of 1,000 m, thereby realizing the division of the economic compensation area.

The area division map is shown in Figure 8.

The economic compensation plan for the surrounding residents is approved by the local government (street or community). The compensation target is, in principle, the original resident who was not registered in the previous year as the standard.

(1) Compensation method: According to the level of local economic development, the minimum wage standard, and the relevant provisions of the state, the amount of compensation per person is determined.

During the operation period of the sanitation facilities, the income from the operating unit (mainly the garbage disposal fee) or the government's finances shall be paid to the affected communities in the local area. At the same time, the community shall decide the distribution method of compensation under the supervision of the relevant department. The amount of compensation per person can be adjusted according to price changes.

Set up medical insurance compensation to protect the health of the surrounding residents.

Under the supplementation by some indirect compensation schemes, material benefits are brought to the surrounding people, such as waste treatment by-product feedback (including ash, scrap iron, electricity, steam, heat); public facilities sharing; contracting projects, procurement, employment priority; partial tax relief; compensation for falling operating income and other indirect compensation methods.

The annual satisfaction survey and market analysis change the compensation plan dynamically and promptly.

(2) Compensation standard: According to different economic compensation areas, different economic compensation weights are set up, and the degree of pollution is proportional to the amount of compensation. The garbage incineration plant targets the minimum compensation fund and the highest satisfaction of residents. 10% of the annual profit of the incineration plant plus government financial subsidies are pooled as the total funds for economic compensation. For the residents of different regions, the compensation plan is formulated according to the local development situation, and the total compensation amount for each level of compensation area is 5:3:2.

Conclusion

By taking a medium-sized waste incineration plant in Shenzhen as an example, in this paper, mathematical models are constructed to improve the integrity and scientificity of the environmental compensation mechanism and solve the economic compensation problem for the surrounding residents. Through analysis, it can be seen that the proposed compensation scheme can satisfy the requirements of the surrounding residents.

Data availability statement

The original contributions presented in this study are included in the article/Supplementary material, further inquiries can be directed to the corresponding author.

Author contributions

YG and RG were responsible for designing the framework of the entire manuscript from topic selection to solution to experimental verification.

Conflict of interest

The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

The reviewer JH declared a shared affiliation with one of the authors, RG to the handling editor at the time of review.

Publisher's note

All claims expressed in this article are solely those of the authors and do not necessarily represent those of their affiliated organizations, or those of the publisher, the editors and the reviewers. Any product that may be evaluated in this article, or claim that may be made by its manufacturer, is not guaranteed or endorsed by the publisher.

## Page 14

ReferencesCao, L., and Zhang, R. (2017). Study on Site Selection, Operation and Optimization of Urban Domestic Waste Landfill Taking Maichang Waste Treatment Center in Nanchang as an Example. Sci. Technol Plaza 11, 172-176.Chen, Y. Y. (2017). Discussion on the impact of water conservancy project construction on ecological environment. South China. Agriculture 11:111.Dongyue, G., and Guangwei, L. (2021). Opportunities and risks faced by waste incineration power generation enterprises under the background of "dual-carbon". Energy Energy Conserv. 10:2.Fan, H. B. (2018). Site Selection of Waste Incineration Project: Difficulties, Causes and Solution Also on Substantial Public Participation. J. Anqing Norm. Univ. 37, 68-72.Han, J. F. (2017). Research on the legal issues of the construction of environmental administrative compensation system in China. Chongqing: Southwest University of Political Science and Law.Li, Q., Ma, H. M., Chen, Y. J., and Bi, Z. J. (2017). Research on Site Selection Optimization of Domestic Waste Transfer Stations in Villages and Towns. Environ. Sanit. Eng. 25, 66-69.Liu, C., Zheng, S., Gao, H., Yuan, X., Zhang, Z., Xie, J., et al. (2022). The race to zero emissions: Can renewable energy be the path to carbon neutrality? J. Environ. Manag. 308:114648. doi: 10.1016/j.jenvman.2022.114648Lu, K. (2017). Research on site selection of waste treatment industrial park based on AHP-GIS model. Chongqing: Chongqing University.Ma, H., and Tsai, S. B. (2017). Design of Research on Performance of a New Iridium Coordination Compound for the Detection of \(\text{Hg}2+\) Int. J. Environ. Res. Public Health 14:1232. doi: 10.3390/ijerph14101232Ma, H., Zhang, X., Ju, F., and Tsai, S. B. (2018). A Study on Curing Kinetics of Nano-Phase Modified Epoxy Resin. Sci. Rep. 8:3045.Naqvi, B., Rizvi, S. K. A., Hasnaoui, A., and Shao, X. (2022). Going beyond sustainability: The diversification benefits of green energy financial products. Energy Econ. 111:106111.Pu, L. X., and Li, L. (2018). Demonstration of Site Selection for Waste Incineration Power Plant Taking a Domestic Waste Incineration Power Plant in Kunming as an Example. Build. Mater. Dev. Orient. 16, 104-106.Qian, K., Huang, Z. Q., and Liu, X. F. (2017). Environmental compensation mechanism of adjacent avoidance facilities based on evolutionary game perspective. Syst. Eng. 35, 88-94.Song, Y. Y., and Gao, H. Z. (2017). Research on Site Selection Method of Landfill Sites. Shanghai Environ. Sci. 36, 225-230.Wang, J. (2018). Research on the verification mechanism of environmental compensation standard for domestic garbage disposal environmental park. Environ. Sanit. Eng. 26, 84-86.Wei, X. (2017). A look at the optimization of site selection for municipal solid waste incineration power plants. Low Carbon World 23, 116-117.Wei, Y. W., and Wen, W. (2018). On the construction of ecological environment compensation mechanism under the principle of investment and income reciprocity. Contemp. Econ. 02, 52-53.Yang, X. F., He, X. Z., and Jin, J. D. (2018). Behavioral Logic, Multiple Dilemmas and Governance Strategies of Adjacency Avoidance Analysis of Location Scenario Based on Waste Incineration Planning. J. Party Sch. Hangzhou Municipal Committee 02, 48-54.Yanqing, Q. C., Zhonglong, C., and Qiang, Y. (2021). The application of intelligent technology in the process of urban solid waste collection, transportation and disposal. 2021.Yu, Y. L., Chen, H. B., Wang, J. S., Miao, Y., Liu, C., Zhu, B., et al. (2018). Research on Location Decision of Central Collecting Station for Domestic Waste Pneumatic Conveying System. Environ. Sustain. Dev. 43, 149-152.Zhang, Y., Ma, H., and Zhao, S. (2021). Assessment of hydropower sustainability: Review and modeling. J. Clean. Prod. 321:128898. doi: 10.1016/j.jclepro.2021.128898Zhao, L., and Ren, H. (2017). Study on the Construction of Mine Ecological Environment Compensation Mechanism in Shanxi Province. Environ. Sci. Manag. 42, 158-161.Zhao, L., Ren, H., and Zhang, T. D. (2017). Establishing mine ecological compensation mechanism based on resource tax. Econ. Environ. Prot. 09, 52-57.

