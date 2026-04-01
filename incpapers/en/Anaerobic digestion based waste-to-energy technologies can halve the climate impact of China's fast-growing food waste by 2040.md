## Page 1

Aerobic digestion based waste-to-energy technologies can halve the climate impact of China's fast-growing food waste by 2040

Hui Zhang \(^{a,b}\), Gang Liu \(^{c}\), Li Xue \(^{d}\), Jian Zuo \(^{e}\), Ting Chen \(^{f}\), Arun Vuppaladadiyam \(^{a}\), Huabo Duan \(^{a,*}\)

\(^{a}\) College of Civil Engineering, Shenzhen University, 518060, Shenzhen, China  
\(^{b}\) School of Chemistry and Environmental Engineering, Wuhan Institute of Technology, 430205, Wuhan, China  
\(^{c}\) SDU Life Cycle Engineering, Department of Chemical Engineering, Biotechnology, and Environmental Technology, University of Southern Denmark, 5230 Odense, Denmark  
\(^{d}\) Institute of Geographic Sciences and Natural Resources Research, Chinese Academy of Sciences, 100101, Beijing, China  
\(^{e}\) School of Architecture and Built Environment, The University of Adelaide, 5005, SA, Australia  
\(^{f}\) School of Environment Science & Engineering, Zhejiang Gongshang University, 310012, Hangzhou, China

**ARTICLE INFO**

**Article history:**
Received 3 March 2020  
Received in revised form 18 July 2020  
Accepted 28 July 2020  
Available online 31 August 2020

Handling editor: M.T. Moreira

**Keywords:**
Food waste  
Waste management  
Greenhouse emissions  
Climate change mitigation  
Anaerobic digestion

**ABSTRACT**

Food waste (FW) has become a global sustainability challenge due partly to its significant environmental impacts (e.g., greenhouse gas (GHG) emissions) from traditional treatment methodologies such as landfill and incineration. This is particularly the case for developing countries, for example over 90% of FW in China is currently blended with municipal solid waste and disposed of by landfilling and incineration. The anaerobic digestion (AD) technologies for energy recovery, however, has often been identified as an effective approach for mitigating FW treatment related GHG emissions. In order to benchmark and quantify such reduction potentials, a dynamic model has been built to characterize the generation and flow of FW and treatment associated GHG emissions in China from 2001 to 2040. Our results show that the total FW generation from household and catering sectors reached 170 ± 30 Mt in 2018 and will steadily increase to approximately 220 ± 42 Mt by 2040. Accordingly, the FW treatment related GHG emissions reached 137 ± 26 Mt CO\(_{2}\)e in 2018 and would rise to approximately 180 Mt±33 CO\(_{2}\)e by 2040 if waste management continues with the current pattern in a Business As Usual (BAU) scenario. Compared to the BAU scenario, the scenarios subject to AD technology implementation (from conservative to optimistic) could significantly reduce GHG emissions and ensure a proportional contribution of this sector to China's national emission reduction goal (55% by 2025 and 65% by 2030 compared to 2005). Specifically, a cumulative amount of approximately 1.9 Bt CO\(_{2}\)e could be mitigated between 2019 and 2040 under the optimistic scenario (with 60%, 80%, and 80%, respectively, of household food waste, catering food waste, and waste cooking oil treated by AD). These findings could not only inform evidence-based policy making to facilitate the waste-to-energy development for FW treatment in China, but also shed light on the sustainable FW management and AD technology implementation in other developing countries.

© 2020 Elsevier Ltd. All rights reserved.

**1. Introduction**

Food waste (FW) is being generated at an exponential pace. Approximately one-third of global food production, or 1.3 billion metric tons (Bt) of food produced worldwide is either lost or wasted throughout the supply chain (FAO, 2013). The global economic cost of this waste is around 740 billion USD (FAO, 2013). On top of that, such a significant amount of FW can threaten human health and the eco-environment, as well as wasting already scarce arable land (Liu, 2014; Clercq et al., 2016a; Majdinasab, 2017).

Increased attention has been paid to the quantification of FW generation based on various estimation methods. These methods could be broadly categorized as either direct measurement (e.g., weighing and survey) or indirect measurement (e.g., statistics, literature data, and modeling) (Xue et al., 2017; Wang et al., 2017). Direct measurement methods are more time-consuming and

## Page 2

expensive compared to indirect measurements, which are commonly performed at the community or city level for household food waste (HFW), catering food waste (CFW), and waste cooking oil (WCO). For example, Wang et al. (2017) investigated the amounts and patterns of CFW in four cities in China in 2015, based on a combination of questionnaire survey and direct weighing method from 3557 dining tables in 195 restaurants. The accuracy of these estimates depended largely on the size of samples and their representativeness.

As a typical indirect measurement method, modeling approach based on mathematical and/or statistical models is often used to calculate the total amount of FW and identify driving factors such as population and the waste generation rate per capita (Xue et al., 2017). These methods have been widely applied because of their low cost and high flexibility, which facilitates a quick assessment for an overall picture of FW generation for the entire country. But this often comes with a compromise of higher uncertainty in existing studies. For example, the estimated amounts of HFW in China are reported inconsistently, falling within the range of 40–90 million metric tons (Mt) per year, according to previous studies (Clercq et al., 2017; Li et al., 2019; Yang et al., 2019). In another study, the annual CFW generated in 2013 (73 Mt), calculated based on modeling methods, was much higher than that determined by a direct weighing method based on surveys (44 Mt annually) (Clercq et al., 2017; Clercq et al., 2016a; Yang et al., 2019). In addition, time-series data on FW in China are rarely available and their spatial coverage is narrow, e.g., mostly from East China (Qiu et al., 2009; Wang et al., 2013; Zhou et al., 2014). Per capita CFW was usually assumed as a constant in existing estimates and recommended by official agency (Clercq et al., 2016a; MHURD, 2012); However, such rate could vary by socio-economic and demographic factors, and time (Blanke et al., 2014; Hafner et al., 2012; MHURD, 2012). In this analysis, we aim to address these gaps and improve the estimation for FW (both HFW and CFW) generation in China.

In developing countries, FW often ends up in landfills, where it decomposes, releasing large amounts of greenhouse gases (GHGs) such as methane and carbon dioxide. The GHGs from treatment of both food loss and waste is estimated to contribute 3.3 Bt per year of CO₂ equivalent in the atmosphere globally (Paritosh et al., 2017). For FW with high moisture (80%–90%) and organic matter (about 90%) content (Wen et al., 2015; Zhang et al., 2018), proper waste management and treatment may benefit both the mitigation of GHG emissions and allow for bioenergy production. However, a majority of FW (approximately 90%) is still blended in with municipal solid waste (MSW) in China, and mainly disposed of by landfilling and incineration. Anaerobic digestion (AD) technology, instead, is often identified as a more energy and emission beneficial treatment method for FW compared to the traditional waste disposal methods (Tong et al., 2018; Moulta et al., 2018), owing to its relatively cost-effective waste-to-energy (WTE) process to simultaneously treat FW and generate renewable energy such as electricity and biodiesel (Tong et al., 2018; Xu et al., 2018; Han et al., 2019). Therefore, it is important to quantify the potentials of implementing AD technologies for FW treatment in China. Actually, China has launched FW treatment demonstration projects in 100 cities across five stages since 2011, and AD-based WTE project was the principal technology in 95% of these projects (Clercq et al., 2017). China's “13th Five-Year Plan” budgets an investment of 2.7 billion USD for FW treatment facilities (mainly AD-based WTE technology) and demonstration cities under the scheme are required to achieve a 30% FW treatment rate by 2020 (MHURD & NDRC, 2016). However, GHG emission reduction potentials of FW treatment subjected to WTE across the country are still unknown, which we aim to provide in this analysis as well.

In summary, the goal of this study is to clearly quantify the historical and future generation of FW in China and explore its GHG emissions reduction potentials resulting from FW treatment subjected to WTE technologies implementation. This project results could create tangible economic opportunities, improve the supply of clean energy to our society, create local jobs, and contribute to China's green energy transition.

2. Materials and methods

2.1. Data collection and model quantification

- **Statistical data.** Demographic data related to urban and tourist populations, GDP, and MSW generation in 31 provinces and municipalities (which were grouped into four social-economic regions, as detailed in section S1 in supporting information (SI)), and end-of-life flows, along with some other important factors affecting waste generation, as specified in Table S1-Table S10 in the SI.
- **Primary data.** To understand the flows and treatment of CFW, field investigations on CFW treatment in four provinces have been conducted, including Guangdong in South China, Hubei in Central China, and Zhejiang and Jiangsu in East China. These surveys mainly focused on: (1) the relevant behaviors of consumers, collectors, and recyclers; and (2) characterization of FW, as well as the consumption and output of energy in 2017. See Fig S2-1, Fig S2-2 and Table S11 and Table S12 in the SI.
- **Other key parameters** Other key parameters related to GWP impact were mainly taken from references, site surveys of typical AD plants, and the Ecoinvent database (Table S13-Table S16 in the SI).

To summarize, three key steps were used to quantify the historical and future FW generation and the consequent GHG emissions in FW treatment.

**Step 1 – Methodologies for characterizing FW generation**

(1) Determining the average CFW and HFW generation rates (kg per person per day) of 31 provinces or municipalities in China Mainland from 2001 to 2018, based both on empirical/literature waste generation rates and proxy data in given years. Surveys and statistics data related to CFW generation rates were shown in Fig. 1, Table S17-Table S20 in the SI, involving various types of catering enterprises in 32 cities or municipalities reported by 47 publications. Similarly, the mean percentage of HFW in total MSW (%) of 31 provinces or municipalities were obtained as 191 data points reported in 56 publications (Fig. 2, Table S21-1-Table S22 in the SI).

(2) Estimating the total FW generation in year \(y\). The total amount of FW each year was derived from the sum of HFW, CFW, and WCO, as shown in Equations (1)–(5).

\[
G_{HFW_y} = \frac{\sum_{i=1}^{m} \sum_{j=1}^{n} \sum_{k=1}^{x} G_{MSW_{ij}} \times \bar{R}_{HFW_{ijk}}}{q} \tag{1}
\]

\[
D_y = \frac{\sum_{q=1}^{t} P_{yq} \times D_{yq}}{\sum_{q=1}^{t} P_{yq}} \tag{2}
\]

## Page 3

Fig. 1. (a) Data at estimation and sources for CFW generation rate by province by year; and (b) locations of cities with empirical data. Note: The numbers in the circles in Fig. 1 (a) indicating the reference numbers and the abbreviations of province names are detailed in section S2.3 and Table S17 in the SI.

## Page 4

(a) represent empirical HFW shares in MSW reported in the literature covering one city (e.g., LN 2000), two cities (e.g., LN 2007), and more than two cities (e.g., LN 2006), respectively, for that particular province; indicates the five-year averages of the same province used as a proxy for those years when empirical data on HFW shares in MSW are not available (e.g., the average between LN 2000 and LN 2005 used for LN 2001 and LN 2002); and represents the regional averages used as a proxy for those provinces in the corresponding region where data are not at all available (e.g., all shares for JL were based on the average of Northeast China).

Fig. 2. (a) Data estimation and sources for HFW shares in MSW by province by year; and (b) locations of cities with empirical data. Note: The numbers in the circles in Fig. 2 (a) indicating the reference numbers and the abbreviations of province names are detailed in section S2.4 and Table S21-1 to S21-3 in the SI.

## Page 5

2.2. Brief description of LCA approach and system definition

The life cycle assessment (LCA) approach was employed to quantify the GHG emissions (measured in CO\(_2\) equivalents, or CO\(_2\)e) related to FW. The three main steps required for LCA of FW treatment were: (1) determining the study goal and system, (2) quantifying the GWP impacts of FW (Fig. 1), and (3) modeling various scenarios (e.g., using advanced AD-based WTE technologies) to estimate the amount of GHG emissions avoided. Specific description of LCA was in section S5 in the SI.

In this study, FW refers only to leftovers after eating, including HFW, CFW, and WCO. CFW was collected from restaurants (including fast-food restaurants), canteens, snack bars, bar rooms, and hotels, all of which varied in sizes and types. WCO, as an additional component of CFW, was collected from catering enterprises and included gutter oil, waste frying oil, and swill, which were separately collected and treated by generators or collectors for reuse or recycling. The GWP impacts of FW treatment come mainly from the transportation (from generator to facility), ultimate treatment, and disposal stages (Fig. 3). The energy recovery derived from FW could offset the carbon emission derived from traditional disposal methods (especially for landfill) to some extent, further increasing adverse environmental impact. The WTE technologies of FW in China is still in its initial stage. WCO usually could be used to generate diesel (ADB), while HFW and CFW could be disposed by AD coupled with power generation and biodiesel (ADPB hereafter).

2.3. Scenarios setting

With full consideration of the advantages of WTE technologies and their application, scenario analysis for the projection of the GHG emissions of FW treatment by 2040 was conducted (Table 1). Business-as-usual (BAU) refers to the current practice in which the majority of FW is not separated from MSW and is co-disposed with MSW, while only a small fraction is for recycling. The reference year for BAU is 2018, and scenarios S1–S3 refer to three from conservative to moderate to optimistic scenarios. The CFW and WCO in China are more prone to be collected, separated at source, and treated via informal channels compared to HFW, thus higher recycling rates for CFW and WCO were set in S1–S3 scenarios. For WCO, the percentage of FW blended with MSW and turned into 'gutter oil' is almost equal to the percentage for pilot cities such as Beijing (Liu et al., 2018). As a result, a percentage of 50% was set as in all scenarios in 2018.

Since the majority of FW was mixed in MSW, the present percentage of WTE is below 5% at the national level (Clercq et al., 2017). Therefore, the percentage of WTE such as AD-ADPB for HFW and CFW and ADB for WCO were set as 5% for both BAU scenario over 2018–2040 and the other scenarios for the initial scenario year 2018. Given the planning target of WTE (35% by 2020 in China) (MHURD & NDRC, 2016), and the management level of FW in pilot cities (the percentage ranging from 10 to 100%, Table S11 in SI), the maximum percentage of WTE for FW treatment in 2020 and 2040 were set as 10%, 20% and 35% for S1–S3 scenarios, and 30%, 50% and 80% for S1–S3 scenarios, respectively.

3. Results and discussion

3.1. Historical and future FW generation

Our study shows that per capita CFW in China linearly increased with time in various regions (Table S18 and Table S19 in SI), with a range of 0.065–0.314 kg/day (mean value ± standard deviation, 0.116 ± 0.045 kg/day). Owing to the differences in socio-economic factors, demographics, and regional catering culture (Wang et al.,

## Page 6

2017), per capita CFW during 2001–2018 was ranked in the following order: West China (0.123 ± 0.054 kg/day) > East China (0.117 ± 0.033 kg/day) > Middle China (0.116 ± 0.030 kg/day) > Northeast China (0.080 ± 0.015 kg/day). Among this, a positive correlation between per capita CFW and per capita GDP was observed for all regions (Fig. 4, especially for East China with a high correlation factor of 0.92), which is in line with studies in Germany (Hafner et al., 2012; Blanke et al., 2014). If the daily generation rate was upscaled to the entire year (Table 19 in the SI), China's total CFW generation value would be 1–10 times of that in industrialized countries such as Japan (Liu et al., 2016), Sweden (NCM, 2012), Germany (Leal Filho et al., 2015), France and Finland (Jörissen et al., 2015; NCM, 2012) Specific data in the Table S29.

The percentage of HFW in total MSW in present study varied by time and region (Table S10), the corresponding value in East China with high GDP and population was significantly higher than that in other regions (Table S22). For example, the mean value ranged from 53.7 ± 4.4% (2000–2005) to 59.4 ± 6.4% (2006–2010) and 61.6 ± 5.0% (2011–2018) in East China, while this mean ranged from 40.8 ± 11.3% to 43.9 ± 10.8% and 48.7 ± 13.3% in West China over the same period.

The amount of HFW in previous studies was usually calculated by a constant percentage of HFW in total MSW irrespective of time or regional difference. Such constant percentage varied by study.

## Page 7

over a range of 51%–63% (Gu et al., 2017; Wen et al., 2016; Zhang et al., 2014; Zhou et al., 2014). Accordingly, the quantity of HFW in China was estimated to be 90 Mt in 2010 (Wen et al., 2016; Zhang et al., 2014), 96 Mt in 2013 (Zhou et al., 2014), and 109 Mt in 2014 (Gu et al., 2017), which were lower than our estimate in this study.

Te FW generation of varying composition and from various regions of China has experienced rapid growth in the past two decades, from 78 Mt in 2001 to 170 ± 30 Mt in 2018 (Fig. 5a and b). Although FW in China is dominated by HFW, CFW is also an important component, and it has steadily increased from 18% in 2001 to 23% in 2018. The WCO portion of CFW has a mean percentage of 5%. Significant spatial variations existed in regional FW generation, and their value in 2018 are in an ascending order from East China (88 Mt, 51%), to Central China (36 Mt, 21%), West China (34 Mt, 19%), and Northeast China (14 Mt, 8%). This is consistent with the changing trend of regional population and economic development (Fig. 6, Table 30 in the SI). For instance, three provinces, Guangdong, Jiangsu, and Zhejiang, accounted for 63% and 27% of total GDP, and 53% and 21% of urban population, respectively (Table 30 in SI and Fig. 6).

When compared to other countries, the quantity of CFW in China was 1–10 times that of the UK and the USA (Lee et al., 2010; NCM, 2012; Parry et al., 2015), while on a per capita level CFW in China was still lower than both. As for some other countries (Table S29 and Table 31 in SI, Fig. 5 (c) and Fig. 5 (d)), the quantities of CFW and HFW in China are between 10 and 280 times of the amounts in those countries.

FW is expected to increase dramatically in China (Fig. 7), from 171 Mt (average value) in 2018 to approximately 205, 215, 228 Mt, respectively, in 2040 for the low, medium, and high scenarios, according to our simulation (see Section S3, Figs. S3–1 to Figs. S3–5, and Table S23-S28 in the SI). The key factors for FW generation included GDP per capita growth rate, urban population, and urbanization rate, as well as other factors such as per capita consumption expenditure, per capita food expenditure, per capita energy consumption, construction land area, and urban green space area (Table S27). This anticipated rapid increase of FW generation, combined with improper treatment methods, is drawing growing attention on environmental impacts and loss of potential resources, not only for China, but also for many other emerging economies worldwide (Li et al., 2019).

3.2. Present and future climate impact of FW treatment in China

The total GHG emissions from FW treatment in China have increased rapidly by time, from approximately 64 ± 14 Mt CO₂e in 2001 to 137 ± 26 Mt CO₂e in 2018, with three fourths (75%) from HFW, followed by CFW (22%) and WCO (3%) (Fig. S5 and Fig. S6 in the SI). The GHG emissions from FW treatment are mainly in the forms of direct GHG emissions, which are generated under anaerobic conditions of degraded organic waste in sanitary landfills. Therefore, in order to reduce the total GHG emissions related to FW treatment, the separation, collection, and recycling (either as WTE or for other purposes) rates should be improved, especially for HFW and its direct GHG emissions.

The total GHG emissions from FW treatment in China in 2018 accounted for almost 4% of the fuel-combustion caused GHG emissions in Asia (excluding China) in 2016 (IEA, 2017). This amount is significantly higher than the national fossil fuel combustion caused emissions of countries such as the Philippines (104 Mt CO₂e) and Viet Nam (102 Mt CO₂e, Coal) in Asia, Egypt (120 Mt CO₂e, Coal) in Africa, Belgium (93 Mt CO₂e) and the United

## Page 8

**Fig. 5. FW generation in China by source by year and comparison with other countries (total and per capita).**

**Note: (a) Geographical distribution of FW generation from 2001 to 2018 in China; (b) Composition changes of FW in China; (c) Comparisons of the total FW across countries; (d) Comparisons of per capita FW across countries.**

**Data source: China-16 (2016, this study), Finland-13 (2013) (Jörissen et al., 2015), France-04 (2004) (NCM, 2012), UK-13 (2013) (Parry et al., 2015), Germany-13 (2013) (Leal Filho et al., 2015), Sweden-12 (2012) (NCM, 2012), USA-04 (2004) (Buchner et al., 2012), Australia-13 (2013) (Verghese et al., 2015), South Africa-11 (2011) (Nahman and Lange, 2013), Singapore-08 (2008) (Khoo et al., 2010), Japan-11 (2011) (Liu et al., 2016).**

**Kingdom (89 Mt CO₂e, Coal) in Europe, Canada (75 Mt CO₂e, Coal) in North America, and Venezuela (90 Mt CO₂e, Coal) in South America (Fig. 8).**

**As shown in the BAU scenario (Table 1), the present use of WTE for FW treatment is still low in China and a majority of HFW and CFW are still commingled with regular MSW, disposed of via landfills and incinerators. If the current FW management practice remains unchanged under the BAU scenario, the total GWP impact**

## Page 9

of FW treatment in China would increase significantly from 137 ± 26 Mt CO₂e in 2018 to 164–182 Mt CO₂e in 2040.

It is evident that WTE technologies are the most favorable alternatives in terms of GHG emissions reduction, as the amounts of GHGs per ton FW treated with ADB (90 kg CO₂e) and ADPB (13 kg CO₂e) are much lower than that with traditional disposal methods (e.g., 1138 kg CO₂e for sanitary landfill) (Section 5.3 in the SI). According to the data collected from AD demonstration cities such as Guangzhou and Shenzhen (Wen et al., 2016), one ton of FW can produce about 72.4–125 m³ of biogas, 30–60 kg of biodiesel, and 200 KWh of electricity per day (Figs. S2–1 and Figs. S2–2, Table S12 in the SI).

As expected, the application of WTE technologies can significantly reduce the GWP impact associated with FW treatment (Fig. 9a). Compared to the BAU scenario (Fig. 9a) based on medium socio-economic and demographic development, the scenarios subject to WTE could significantly mitigate the growth of emissions, especially in S2 (Moderate) and S3 (Optimistic), with a cumulative reduction of 1.5 and 1.9 Bt CO₂e by 2040, respectively. As the world’s largest GHGs emitter, China has made a commitment to reduce CO₂ emissions intensity (measured as CO₂e per GDP) by 50–55% by 2025 and 60–65% by 2030 (compared to the 2005 level) (Fig. 9b) (NDRC, 2015). Meanwhile, China has already made a short-term commitment to a corresponding reduction, which will reduce the emissions by 16% and 18% by 2016 and 2020, respectively, compared to 2015 levels (MHURD & NDRC, 2016).

The assumed scenarios for the emission reductions from FW treatment have been evaluated whether the scenarios can meet its...

## Page 10

proportional contribution (as percentage change) to the national goals. Model results (Fig. 9b) imply that, except for S3, none of the scenarios can satisfy the goals set forth in the “13th Five-Year Plan.” However, all the scenarios (S1–S3) could satisfy the goal by 2030.

3.3. Flow of FW and its management

Effective management and treatment of FW is an increasingly prominent issue all over the world (Clercq et al., 2016a), especially in developing countries. Following China, India produces 72 Mt of HFW annually (Commonwealth of Australia, 2017). As in China, only a small fraction of HFW (approximately 5%) is recycled, because of inadequate legislative and technological systems (Commonwealth of Australia, 2017). Similar problems are evident even in the case of a few industrialized countries. For example, previous studies have shown that 97% of HFW (33 Mt) ended up in landfills in 2010 in the United States (USEPA, 2011), and 94% of HFW (10 Mt) was treated through incineration or landfilled in Japan in 2011, with only 4% of HFW and 16% of CFW being recycled (Liu et al., 2016). Even in some industrialized countries where FW is prohibited in landfills, their recycling rates are still low. For example, only 10–15% of FW was recycled via anaerobic digestion (AD) in 2010 in Singapore (Khoo et al., 2010).

As depicted in Fig. S7 in the SI, HFW is the largest component of FW and a major composition of MSW. The majority of HFW is still commingled with regular MSW, and approximately 95% of MSW was disposed of via landfills and incinerators in 2016, partly because the serious challenge of ‘Not-In-My-Back-Yard, NIMBY’ (MHURD & NDRC, 2016; NBSC, 2017) has inhibited the construction of WTE facilities in China in the past years.

CFW deserves a closer look as well. More than 90% of the CFW in China is collected and treated via informal channels (Fig. S7 in SI). The rate for WTE application was almost zero before 2011, and over 80% of CFW was reused as animal feed via sterilization or organic fertilizer via composting (Li et al., 2016). Some WTE pilot programs have been conducted since 2011 (Wen et al., 2016). Specifically, AD technologies can gradually replace the two traditional waste reutilization approaches (animal feed and organic fertilizer). While all the provinces involved in the pilot projects used mainly AD technologies, the rate of WTE for CFW is still low at the national level (Clercq et al., 2017). Even in some demonstration cities for WTE application, the rate significantly varied by time and by region, ranging from 10% to 100% (Table S11 and Fig. S5 in SI); for example, it was only 13.7% in Beijing in 2015 (Clercq et al., 2017), while it was approximately 75% in Changsha in 2017.

One study shows that recovering biofuel from WCO using AD-

## Page 11

based technologies is promising from both technical and economic perspectives (Clercq et al., 2017). This technology can not only solve the problem of "gutter oil" (Liu et al., 2018; Zhang et al., 2015), but also reduce GHG emissions (Virginia and Julieta, 2018). As substitutes for fossil diesel, crude vegetable oil and WCO biodiesel can contribute to 76% and 91% of GHG emissions reduction, respectively (Virginia and Julieta, 2018), and the cost of obtaining WCO is around 2.5–3.5 times lower than producing vegetable oil (Rehana et al., 2018). However, owing to the shortage of mandatory regulations and economic incentives, the percentage of waste oil used as biofuel is still less than 20% in China (Liang et al., 2013; China Energy News, 2019). A majority of China's WCO in CFW is illegally used as gutter oil; for example, 50% was estimated to return to the dining table (Wang et al., 2014). Even in some pilot cities such as Beijing, only half of restaurants deliver the WCO to formal collectors; and the remaining WCO is mixed with MSW and thus mainly turned into gutter oil (Liu et al., 2018). There were approximately 200 non-authorized WCO-to-energy companies in China at the end of 2015. Increasing the number of these companies can improve the efficiency of WCO reuseTable S33...Table S32 documents futher details on the management, policies, and strategies of FW treatment in China.

3.4. Uncertainty, sensitivity, and limitation

The uncertainties in present study arise from a combination of inaccuracies in parameter estimation. The error associated with the official statistical data was generally very low. For example, error on national population data is set to less than 5% by the State Council. Inaccuracies resulted from other parameters were estimated to be higher based on Crystal Ball (see specific values in Fig. S4 in the SI). The detailed sensitivity analysis results of about twenty variable parameters (Tables S11–S23 in SI) for life cycle GHG emission of FW treatment in China are shown in Fig. S8 in the SI. It can be seen that the share of HFW in total MSW and CFW generation rate contributed greatly (31.5% and 20.4%, respectively) to the total GHG emissions. The other factors correlated with direct GHG emissions were also of importance. For example, degradable organic carbon (DOC), moisture content of FW, and resource utilization rate of waste ranked as the 3rd (15.2%), 4th (10.8%), and 5th (7.9%) most important contributor.

The present study has several limitations. For example, for GHG mitigation potentials of FW treatment only the promotion of waste recycling based on AD technology was considered, but technologies still under development such as AD followed by gasification (AD-gas) were not included yet. Earlier study showed that the best score for global warming mitigation was observed in AD-gas, mainly ascribed to its highest electricity output and carbon sequestration of biochar compared to other WTE technologies (Tong et al., 2018). Further research could evaluate GHG mitigation potentials of FW treatment based on AD-gas options from a life cycle perspective as well. Additionally, due to lack of food waste data in rural areas, this study only included FW generated by urban population. In fact, rural population still accounted for over 40% of total population in China (1395 Million) (NBSC, 2019), and the development of waste management system in rural area is still much behind urban areas. Therefore, future research related to FW quantification and treatment should be extended to the rural areas as well.

4. Conclusions

This study systematically characterized FW generation in China at national level. Our results show that the total amount of FW generation is large and has significantly increased over time, especially from East China due to fast population increase and rapid economic development, indicating that waste management policy of Eastern China should be paid more attention.

A majority of FW is still disposed of via landfills and incinerators in China at present. If the FW treatment method does not change in the near future, the total GWP impact of FW treatment will significantly increase, from 60 Mt in 2001 to 164–180 Mt CO₂e in 2040. Improving the implementation and efficiency of WTE for FW treatment is thus effective and proper to help mitigate carbon emissions and environmental impacts in China. Specifically, the application of AD technologies can not only help fulfill the carbon intensity reduction plan of China, but also prevent 'gutter oil' from being returned to dining tables.

In many developing countries, growing population, rapid urbanization, and steady improvement of living standards have resulted in a booming generation of FW. The problem is exacerbated, further, by lack of adequate waste management system and advanced WTE technologies, due largely to their relatively high cost. As the world's top generator of both FW and GHG emissions, China has an urgent responsibility to build a sound management system for FW treatment. China's efforts to convert the fast-growing FW stream into renewable energy could therefore shed light on other emerging economies as well.

Author contributions

The manuscript was written through contributions of all authors. All authors have given approval to the final version of the manuscript.

Notes

The authors declare no competing financial interest.

CRediT authorship contribution statement

Hui Zhang: Writing - original draft, Writing - review & editing. Gang Liu: Conceptualization, Supervision, Formal analysis, Writing - review & editing. Li Xue: Investigation, Data curation, Writing - review & editing. Jian Zuo: Methodology, Writing - review & editing. Ting Chen: Investigation, Data curation. Arun Vuppaladadiyam: Investigation, Data curation. Huabo Duan: Conceptualization, Supervision, Project administration.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Acknowledgements

This work was financially supported by the Shenzhen Science and Technology Plan (JCYJ20190808123013260, JCYJ20170412105839839). and the National Natural Science Foundation of China (51878611). Li Xue thanks financial support provided by the CLIFF-GRADS Fellowship with support from the United States Agency for International Development (USAID) for her stay at University of Southern Denmark.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2020.123490.

## Page 12

### References

Blanke, M.M., 2014. Reducing ethylene levels along the food supply chain: a key to reducing food waste? J. Sci. Food Agric. 94, 2357–2361. Buchner, B., Fischler, C., Gustafson, E., Reilly, J., Riccardi, G., Ricordi, C., Veronesi, U., 2012. Food Waste: Causes, Impacts and Proposals. Barilla Center for food and Nutrition, Italy. https://www.barillacfn.com/media/publications/food-waste-causes-impactproposals.pdf. China Energy News, 2019. Domestic Trench Oil in Europe Has Become a "hot Goods"! Export Volume of Biodiesel as Raw Material Reaches 300,000 Tons Per Year. China Energy News, 05-14-2019. http://www.nengyuanjie.net/article/26583.html. Clercq, D.D., Wen, Z., Fan, F., Caicedo, L., 2016a. Biomethane production potential from restaurant food waste in megacities and project level-bottlenecks: a case study in Beijing. Renew. Sustain. Energy Rev. 59, 1676–1685. Clercq, D.D., Wen, Z., Gottfried, O., Schmidt, F., Fei, F., 2017. A review of global strategies promoting the conversion of food waste to bioenergy via anaerobic digestion. Renew. Sustain. Energy Rev. 79, 204–221. Commonwealth of Australia, 2017. National Food Waste Strategy: Halving Australia's Food Waste by 2030. FAO, 2013. Food Waste Footprint: Impacts on Natural Resources. Summary Report, Rome. Hafner, G., Barabosz, J., Schneider, F., Lebersorger, S., Scherhaufer, S., Schuller, H., Leverenz, D., Kranert, M., 2012. Determination of discarded food and proposals for a minimization of food waste in Germany. Clin. Exp. Rheumatol. 11, 681–683. Han, X.Q., Chen, N.N., Yan, J.J., Liu, J.P., Liu, M., Karellas, S., 2019. Thermodynamic analysis and life cycle assessment of supercritical pulverized coal-fired power plant integrated with No.0 feedwater preheater under partial loads. J. Clean. Prod. 233, 1106–1122. IEA, 2017. CO2 Emissions from Fuel Combustion (Highlights). Detailed data by International Energy Agency (IEA). Jorissen, J., Priefer, C., Bräutigam, K., 2015. Food waste generation at household level: results of a survey among employees of two European research centers in Italy and Germany. Sustainability 7 (3), 2695–2715. Khoo, H., Lim, T., Tan, R., 2010. Food waste conversion options in Singapore: environmental impacts based on an LCA perspective. Sci. Total Environ. 408, 1367–1373. Lee, P., Willis, P., Hollins, O., 2010. Waste Arising in the Supply of Food and Drink to Households in the UK. WRAP, Banbury. Leal Filho, W., Kovaleva, M., 2015. Food Waste and Sustainable Food Waste Management in the Baltic Sea Region. Hamburg University of Applied Sciences, Germany. Li, Y., Jin, Y., Li, J., Chen, Y., Gong, Y., Li, Y., Zhang, J., 2016. Current situation and development of kitchen waste treatment in China. Procedia Environ. Sci. 31, 40–49. Li, Y., Jin, Y., Aiduan, B., Li, H., 2019. Current status of food waste generation and management in China. Bio Technol. 273, 654–665. Liu, G., 2014. Food Losses and Food Waste in China: A First Estimate. Published by the online library of the Organization for Economic Cooperation and Development (OECD, Paris). Liu, C., Hotta, Y., Santo, A., Hengsebahug, M., Watabe, A., Totoki, Y., Allen, D., Bengtsson, M., 2016. Food waste in Japan: trends, current practices and key challenges. J. Clean. Prod. 133, 557–564. Liu, T., Liu, Y., Wu, S., Xue, J., Wu, Y., Li, Y., Kang, X., 2018. Restaurants' behaviour, awareness, and willingness to submit waste cooking oil for biofuel production in Beijing. J. Clean. Prod. 204, 636–642. Liang, S., Liu, Z., Xu, M., Zhang, T., 2013. Waste oil derived biofuels in China bring brightness for global GHG mitigation. Bio Technol. 131, 139–145. Majdinasab, A., Yuan, Q., 2017. Performance of the biotic systems for reducing methane emissions from landfill sites: a review. Ecol. Eng. 104, 116–130. MHURD, 2012. Technical Code on Food Waste Treatment (CJ) 184-2012). Published by China Ministry of Housing and Urban-Rural Development (MHURD, China). MHURD & NDRC, 2016. Thirteenth Five-Year Plan for the Construction of Environmentally Sound Treatment Facilities for Municipal Domestic Waste (2016-2020). China National Development and Reform Commission (NDRC) & Ministry of Housing and Urban-Rural Development (MHURD, China). Moulta, J.A., Allan, S.R., Hewitta, C.N., Berners-Lee, M., 2018. Greenhouse gas emissions of food waste disposal options for UK retailers. Food Pol. 77, 50–58. Nahman, A., Lange, W.D., 2013. Costs of food waste along the value chain: evidence from South Africa. Waste Manag. 33 (11), 2493–2500. NBSC, 2017. China Statistical Yearbook (2017). National Bureau of Statistics of China (NBSC): China Statistics Press, Beijing. NBSC, 2019. China Statistical Yearbook (2019). National Bureau of Statistics of China (NBSC): China Statistics Press, Beijing. NCM, 2012. Prevention of Food Waste in Restaurants, Hotels, Canteens and Catering. Nordic Council of Ministers (NCM). NDRC, 2015. Intended Nationally Determined Contribution (INDC): Enhanced Actions on Climate Change. National Development and Reform (NDRC). Parry, A., Bleazard, P., Okawa, K., 2015. Preventing Food Waste: Case Studies of Japan and the United Kingdom. OECD, Paris. Paritosh, K., Kushwaha, S.K., Yadav, M., Pareek, N., Chawade, A., Vivekanand, V., 2017. Food waste to energy: an overview of sustainable approaches for food waste management and nutrient recycling. BioMed Res. Int. 2, 1–19. Qu, X., Li, Z., Xie, X., Sui, Y., Yang, L., Chen, Y., 2009. Survey of composition and generation rate of household wastes in Beijing, China. Waste Manag. 29 (10), 2618–2624. Rehana, M., Gardy, J., Demirbasc, A., Rashidd, U., Budzianowskie, W.M., Pant, D., Nizamia, A.S., 2018. Waste to biodiesel: a preliminary assessment for Saudi Arabia. Waste to biodiesel: a preliminary assessment for Saudi Arabia. Bio Technol. 250, 17–25. State Council of China, 2016. Notice of the State Council on Issuing the Work Plan for Greenhouse Gas Emission Control during the 13th Five-Year Plan Period. Tong, H., Shen, Y., Zhang, J., Wang, C., Ge, T., Tong, Y., 2018. A comparative life cycle assessment on four waste-to-energy scenarios for food waste generated in eateries. Appl. Energy 225, 1143–1157. USEPA, 2011. Landfill Methane Outreach Program. United States Environmental Protection Agency (USEPA), Washington D.C. Verghese, K., Lewis, H., Lockrey, S., Williams, H., 2015. Packaging's role in minimizing food loss and waste across the supply chain. Packag. Technol. Sci. 28, 603–620. Virginia, C.R., Julieta, S.R., 2018. Biodiesel production as a solution to waste cooking oil (WCO) disposal. Will any type of WCO do for a transesterification process? Qual. Assess. J. Environ. Manage. 228, 117–129. Wang, P., Ren, L., Gan, X., 2013. Investigation and output factors analysis of restaurant garbage for cities in China. Environ. Sci. Technol. 36, 180–185 (In Chinese). Wang, P., Liu, Y., Yang, C., 2014. Added value chemicals from used cooking oil: advances and prospects. Chem. Ind. Eng. Prog. 33, 1022–1029 (in Chinese). Wang, L., Liu, G., Liu, X., Liu, Y., Gao, J., Zhou, B., Gao, S., Cheng, S., 2017

