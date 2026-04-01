## Page 1

Estimating national sludge generation and disposal from US drinking water and wastewater treatment plants

Max J. Krause\textsuperscript{a, *}, Katherine E. Bronstein\textsuperscript{b}

\textsuperscript{a} U.S. Environmental Protection Agency, Office of Research and Development, 26 W. Martin Luther King Dr., Cincinnati, OH, 45268, USA
\textsuperscript{b} RTI International, 3040 East Cornwallis Road, Research Triangle Park, NC, 27709, USA

A R T I C L E I N F O

Handling Editor: Mingzhou Jin

Keywords:
Drinking water
Wastewater
Treatment sludge
Quantification
Landfill
Incineration

ABSTRACT

In the United States (U.S.), the management of sludges generated from drinking water and wastewater treatment are overseen by the state agencies and much of that information, especially quantities incinerated or landfilled, are not communicated to the U.S. Environmental Protection Agency (U.S. EPA). Instead, estimates of beneficial use or disposal of sludges have been periodically quantified through time- and resource-intensive surveys of facility operators. Simple methods to estimate annual sludge generation and disposal, informed by publicly available state-level data, were developed. The generation of drinking water treatment plant (DWTP) sludge was estimated using water supply data and a sludge generation factor (SGF) based on existing literature. A process-averaged SGF, 1.3% as wet-weight per gallons treated, resulted in 35-40 mm3 dw sludge/year from 2000 to 2015, yielding 150 kg DWTP sludge dw/person-year. Based on publicly available data from 15 states, WWTP sludge was approximately 1-2% of landfilled waste composition. State-level data regarding the (1) generation or (2) disposal of municipal wastewater treatment plant (WWTP) sludges were used to extrapolate national estimates. From 2010 to 2020, the US generated (1) 7.5-6.8 or (2) 7.9-7.1 mm3 dw WWTP sludge/year. National figures for WWTP sludge incineration could not be estimated based on limited data. The development of transparent and simple estimation methods that utilize publicly-available data will help improve generation, disposal, and recycling estimates at the national level.

1. Introduction

Municipal drinking water and wastewater treatment processes generate residual sludges that must be managed in a way that is protective of both human health and the environment. Sludges derived from these processes can be stored or disposed on-site, landfilled, incinerated, or further treated prior to land application (Ippolito et al., 2011; Winchell et al., 2021). The United States Environmental Protection Agency (U.S. EPA) and environmental agencies of many States have encouraged beneficial reuse of drinking water treatment plant (DWTP) and wastewater treatment plant (WWTP) sludges, which is an ideal example of sustainable materials management (SMM) and the circular economy paradigm (Ahmad et al., 2016b; Rulkens, 2004).

In 2018, an estimated 53% of biosolids (i.e., treated and dried sewage sludge) were beneficially applied to undeveloped or agricultural lands in the U.S. (Beecher et al., 2022). However, these data come from resource-intense surveys that only capture a retrospective snapshot of the water treatment industry. Although the land application of sewage sludges/biosolids is regulated under the Clean Water Act (40 CFR 503), many states have been delegated the authority to manage these programs and so, the federal government does not directly oversee their management. Furthermore, disposal of sludges into landfills, like the management of all non-hazardous wastes in the U.S. are solely overseen by the 50 United States. Thus, it is unclear, except through rigorous surveys or in cases where states themselves publish information, what the quantities of sludges annually generated, recycled, or disposed actually are. Table 1 presents recent (i.e., post-1999) U.S. national sewage sludge generation estimates. More recent results from Seiple et al. (2017) and Beecher et al. (2022) suggest either stable or declining sludge generation despite population growth. The U.S. EPA (2022) estimate is reported in the annual Greenhouse Gas Inventory, and utilizes a simple Excel function that correlates population growth with sludge generation estimates from the 1990s and Beecher et al. (2007). Thus, it is the only estimate to present a substantial increase in wastewater sludge generation. Despite the substantial effort performing these surveys, Beecher et al. (2022) qualitatively described their confidence in

\textsuperscript{*} Corresponding author.
\textsuperscript{E-mail address: krause.max@epa.gov (M.J. Krause).}

https://doi.org/10.1016/j.jclepro.2024.142121
Received 28 August 2023; Received in revised form 4 February 2024; Accepted 3 April 2024
Available online 9 April 2024
0959-6526/© 2024 Elsevier Ltd. All rights reserved.

## Page 2

the national estimates as "moderate," indicating the need for further improvement.

The risks to the environment and human health from beneficially using these treatment process residuals have been well-studied (Ippolito et al., 2011). In some cases, contaminant levels have eliminated beneficial reuse as an option for treated sludges, leaving disposal via land-filling or incineration as the only feasible option (Vermont Agency of Natural Resources, 2016). Thus, unlike many municipal solid waste (MSW) components, such as aluminum cans or cardboard boxes, the chemical composition of the source material plays a significant role in determining the potential for reuse and recycling. The detection of perfluoroalkyl and polyfluoroalkyl substances (PFAS) in municipal drinking water and wastewater treatment effluents has become an issue for policymakers to understand where and how sludges are managed (Gallen et al., 2018; Loganathan et al., 2007; Michigan EGLE, 2020; Schultz et al., 2006; Sinclair and Kannan, 2006; Tavasoli et al., 2021; U. S. EPA, 2019; Venkatesan and Halden, 2013).

Because of the U.S. EPA's reliance on older estimates for the GHG Inventory, the ability to incorporate more recent data published independently by State environmental agencies, and the interest in understanding the movement and disposal of PFAS-containing materials, new methods are required to estimate national sludge generation more frequently. The primary purpose of this research was to develop an annually reproducible method to estimate DWTP and WWTP sludge generation where current state-level data are lacking. This research highlights significant data gaps regarding drinking water sludge generation including previous attempts at quantification. This article presents available state-level data regarding the generation and use of sewage sludge and develops methodologies to quantify the annual amount of sludge generated from both municipal DWTPs and WWTPs. The methods will allow future life-cycle analyses or fate and transport assessments at the national level.

### 2. Materials and methods

#### 2.1. DWTP sludge estimates

A simple repeatable method to estimate national annual US municipal DWTP sludge generation based on limited available information was developed. The approach estimates total DWTP sludge generation by multiplying US Geological Survey (USGS) public supply water use estimates by a DWTP sludge generation factor (SGF). The approach is based on ranges of sludge generation data for select drinking water treatment processes: chemical coagulation, lime softening, and filtration (U.S. EPA, 2011), as follows:

\[
DWTP_G = PS \times CF \times SGF \times (1 - MC)
\]

where \( DWTP_G = \) Sludge generated from municipal DWTPs (million dry metric tons sludge per year), PS is the total public supply in gallons per day (GPD), \( 1.38 \times 10^{-3} \); CF is the conversion factor from GPD to metric tons per year. SGF was previously defined, and MC is moisture content (here 95% assumed from Keeley et al. (2014)).

As shown in Table 2, USGS water use estimates are available for

### Table 2

Volumes of water treated for US potable water supply.

| Year | U.S. population using public water supply (millions) | Public Water Supply (million m³/day) | Reference |
|------|----------------------------------------------------------|--------------------------------------|------------|
| 2000 | 242                                                   | 164                                   | Hutson et al. (2004) |
| 2005 | 258                                                   | 167                                   | Kenny et al. (2009) |
| 2010 | 268                                                   | 159                                   | Maupin et al. (2014) |
| 2015 | 283                                                   | 148                                   | Dieter et al. (2018) |

Notes: US population data and public supply estimates are sourced from the USGS Estimated Water Use in the United States Circulars, published every 5 years.

### Table 1

Recent national WWTP sludge generation estimates for the U.S.

| Category | Beecher et al. (2007) a | Seiple et al. (2017) b | Rauch-Williams et al. (2018) c | Beecher et al. (2022) | U.S. EPA (2022) e |
|----------|--------------------------|------------------------|---------------------------------|---------------------|---------------------|
| Data Year | 2004                    | 2015                    | 2016-2017                   | 2018               | 2015                |
| Coverage  | National: 16,583 facilities | National: 15,014 facilities | National | National: 14,800 facilities | National |
| Sludge Category | % | mmt dmw | % | mmt dmw | % | mmt dmw | % | mmt dmw |
| Total Raw Sludge | NE | NE | - | 12.56 | NE | NE | NE | NE | NE |
| Total Treated Solids | 100.0 | 6.5 | 100.0 | 6.2 | 100.0 | 6.7 | 100 | 5.8 | 100.0 | 7.9 |
| Land Applied | 38.1 | 2.5 | 35.0 | 2.2 | 36.0 | 2.4 | 43 | 2.3 | 52.5 | 4.1 |
| Compost (Class A EQ) | 10.7 | 0.7 | - | - | 5.0 | 1.0 | 11 | 0.7 | 41.5 | 3.3 |
| AD Biogas and CHP | NE | NE | 36.2 | 2.3 | NE | NE | NE | NE | 0.0 | 0.0 |
| MSW Landfill Cover and Disposal | 30.3 | 2.0 | 18.1 | 1.1 | 32.0 | 2.1 | 26 | 1.7 | 11.0 | 0.9 |
| Incineration | 14.9 | 1.0 | 9.5 | 0.6 | 14.0 | 0.9 | 15 | 0.9 | 47.5 | 3.7 |
| Other | 5.9 | 0.4 | 1.2 | 0.1 | 3.0 | 0.2 | 4 | 0.2 | 26.1 | 2.1 |

mmt dw - million metric tons, dry weight. NE - not estimated; AD - anaerobic digestion; CHP - combined heat and power; EQ - Exceptional Quality.

The "-" indicates data were not presented separately for this category in the reference. Land applied primarily consists of agriculture, reclamation, and forestland.

d Beecher et al. (2022) estimates were compiled from a national survey of WWTP operators.

a Beecher et al. (2007) further break out the land applied category for agriculture, forestland, and reclamation. Estimates were compiled from a national survey of state biosolids coordinators supplemented with 7 state-specific data sources.

b Seiple et al. (2017) present modeled sludge estimates using an idealized wastewater process with primary and conventional activated sludge treatment (aerobic suspended growth), operating with a constant flow rate (average dry weather flow) and uniform waste quantity, composition, and mixing. Advanced treatment is not included. The 12.56 million tons/year estimate is total sludge generated from primary and secondary treatment. The authors present sludge available for use, but not currently used and assume the 6.32 Mt/year could be readily available as waste-to-energy feedstock. The authors consider all sludge that is treated and used to be beneficially used. The disposition categories were revised to align with the other two data sources.

c Rauch-Williams et al. (2018) estimates rely on the Beecher et al. (2007) data and CWNS 2012, supplemented with surveys of select WWTPs (109 survey responses representing 22% of wastewater flow in the U.S.).

d U.S. EPA (2022) is the US National GHG Inventory. Sludge estimates are estimated annually between 1990 to the latest inventory year (2020). The Microsoft Forecast function is used to extrapolate national estimates of sludge generation between 2010 and 2020 based on three years of historical estimates (1988, 1996, 1998) and one year of recent data, the Beecher et al. (2007) estimate for 2004.

## Page 3

2000, 2005, 2010, and 2015. Each report presents water use data for various sectors, including public supply. Public supply refers to water withdrawn by public and private water suppliers that provide water to at least 25 people or have a minimum of 15 connections. Public-supply water is delivered to users for domestic, commercial, and industrial purposes. A portion of the total is used for public services, such as public pools, parks, firefighting, water and wastewater treatment, and municipal buildings, and some is unaccounted for because of leaks, flushing, tower maintenance, and other system losses. Public supply does not include any water sourced directly by users (e.g., households, businesses) from privately owned groundwater wells.

2.2. WWTP sludge dataset

Publicly available data regarding sewage sludge management were collected from state agency and nongovernmental organization websites. Tonnages of sewage sludge and/or biosolids for beneficial reuse, disposal, or other routes were aggregated into a dataset for analysis (see Supplemental Materials). Terms that were acceptable or unacceptable for the dataset are identified in Table 3. Several states regard WWTP sludge as “special waste,” and WWTP sludge is typically not included in calculations of MSW generation, disposal, or recycling (Maine Department of Environmental Protection, 2016; Vermont Agency of Natural Resources, 2016). Many times, the state-reported categories “Other,” “Industrial,” or “Special waste” were noted to include the masses of WWTP sludge among other wastes. These generic terms were also disregarded from this analysis and the dataset to avoid overestimations. Additionally, septage, ash-laden sludge, or other industrial sludge categories were also excluded from the analysis as they are out of the scope of this research.

Unless the document specifically identified the masses in “dry weight” or “dry matter”, the tonnages were normalized by the reported units to metric tons of dry weight (mt dw) assuming dewatered sludge contained 20% solids. Normalized data are reported and used for calculations in the following sections. The dataset contains the original reported values, which are typically in U.S. units, and the standardized values in metric units. All data are reported here in dry weight metric tons (mt dw) or million metric tons (mmt dw).

2.3. WWTP sludge estimates

2.3.1. Approach 1 – extrapolating landfilled sludge data

The masses of landfilled sludge, collected from states where data were available, were used to derive a national sludge landfill rate. This national rate, in turn, was used to estimate WWTP sludge generation from state-level data where all management pathways were reported for more than 10 years: Ohio, Michigan, and New Jersey.

\[
WWTP_{L, nat} = POP_{sew, nat} \times \sum_{i=1}^{n} S_{L,i} / POP_{sew,i}
\]

\[
WWTP_{G1} = WWTP_{L, nat} / R
\]

where WWTP\(_{L, nat}\) is the national WWTP sludge landfill quantity, POP\(_{sew, nat}\) is the national sewer population, S\(_{L,i}\) is the quantity of sludge landfilled in state i, POP\(_{sew,i}\) is the sewer population in state i, WWTP\(_{1}\) is Approach 1 for national WWTP generation quantity, and R is the landfilling: generation ratio from Michigan, Ohio, and New Jersey (varied by year from 31 to 40%). Census data were collected for state populations for years 2010–2020 (U.S. Census Bureau, 2021) and are provided in Table S1. The sewer population of the US (74.8%) is reported by the US Census Bureau for years 1950–1990; percentages from the most recent decade available (1990) were used and are provided in Table S2 (U.S. Census Bureau, 1990).

2.3.2. Approach 2 – relating MSW disposal to sludge generation

Because of the lack of instances where the sludge management process is known in full (3 of 50 states), a second repeatable approach to estimate national WWTP sludge generation was developed, leveraging more information regarding sludge disposal at MSW landfills to extrapolate the amount of WWTP sludge generated.

\[
WWTP_{L2} = MSW_{L, T} \times \sum_{i=1}^{S_{L,i}} \frac{S_{L,i}}{MSW_{L,i}} \times (1 - MC)
\]

\[
WWTP_{G2} = WWTP_{L2} \times R
\]

where WWTP\(_{L2}\) is the Approach 2, total sludge landfilled from municipal WWTPs (million metric tons sludge per year dry weight, mmt dw/y); MSW\(_{L,T}\) is the national total municipal solid waste landfilled; S\(_{L,i}\) was previously defined; MSW\(_{L,i}\) is the quantity of MSW landfilled in state i, MC is sludge moisture content, and WWTP\(_{G2}\) is the Approach 2 national sludge generation. Moisture content was assumed 25% here in accordance with regulatory requirements for sludge management (40 CFR 503).

Sludge generation estimates were then compared to four existing sources of representative municipal WWTP sludge inventories (Beecher, 2016; Rauch-Williams et al., 2018; Seiple et al., 2017; U.S. EPA, 2022).

3. Results and discussion

3.1. Previous national DWTP sludge generation estimates

A U.S. national inventory of DWTP sludge generation does not exist and no estimates or quantifications from individual States could be found. Furthermore, none of the peer-reviewed sources, which reported estimates from other countries, reported a methodological or repeatable DWTP sludge estimation approach. This alone was a critical finding of the literature review. U.S. EPA (2011) presented ranges of DWTP sludge generation for conventional treatment processes (e.g., chemical coagulation, lime softening, ion exchange, and filtration), and these ranges are adapted in Table S3 to develop the SGF. Sludge generation estimates from pretreatment processes are not presented in U.S. EPA (2011); instead, the report notes that a general range of 50%–90% of the influent solids are removed. Sludge generation from the use of granulated activated carbon during secondary treatment or the use of powdered activated carbon during primary treatment is also not quantified. U.S. EPA (2011) notes a general range of 2–5% of finished water results in filtration residuals whereas Fiore et al. (2020) noted a range of 1–3%. These two sources supported the notion that the SGF is likely between 1 and 5% mass of sludge generated per gallon of finished drinking water.

National and per-capita DWTP sludge generation rates are

## Page 4

reproduced from several sources in Table 4, which shows that these estimates for other countries vary significantly. Many sources similarly noted the difficulty in quantifying or extrapolating national estimates because of source-specific treatment requirements (Babatunde and Zhao, 2007; Keeley et al., 2014; Turner et al., 2019). Several of the references qualitatively state that DWTPs generate large quantities of sludge but do not present quantified estimates or calculations. For example, Ahmad et al. (2016a) and Bourgeois et al. (2004) stated that a typical DWTP produces approximately 100,000 tons/y of sludge. Babatunde and Zhao (2007), referencing Dharmappa et al. (1997) include estimates as high as 3.65 mmt/person-year for a DWTP. Basi-buyuk and Kalat (2004) note that in Europe circa 2004, several million tons of sludge were produced annually and suggested that value might double in the next decade. Judy et al. (2009) note there are thousands of DWTPs in the US that use metal salts as coagulants, generating more than 2 mmt of sludge daily (likely wet weight), nearly 200% higher than the Dharmappa et al. (1997) estimate.

It is possible that Ren et al. (2020) and De Carvalho Gomes et al. (2019) may have adjusted an older estimate from Ippolito et al. (1999) for population growth or gross domestic product. Fiore et al. (2020) and Dassanayake et al. (2015) both cross-reference a general range of 1%-3% of sludge (by weight) generated per total volume of treated raw water during the drinking water treatment process. These values were used as a general range to compare against in the development of the SGF. Keeley et al. (2014) noted that ferric and alum sludges contained 4 or 5% solids by weight, respectively, and this was assumed for moisture content of sludges as described in the Methods.

3.2. DWTP generation via sludge generation factor

Considering the sparse and variable DWTP sludge generation data available, an SGF that weight-averaged the U.S. EPA (2011) ranges of sludge generation by conventional treatment process and facility size was developed and applied to the volumes of water treated for public consumption/use. The SGF was found to vary between 0.7 and 1.7% which is in the range of 1-3% estimated by Fiore et al. (2020). This approach yields a national estimate of 35-40 mmt dw from 2000 to 2015 and per-capita rate of 150 kg dw DWTP sludge/person-year. These values are between those reported by (De Carvalho Gomes et al., 2019; Ren et al., 2020). Increasing the SGF to 3% would linearly and proportionally increase the resulting estimates in each year. An SGF = 3% yields 80-90 mmt dw/year and 350 kg dw/person-year. These are generally larger than other estimates provided in Table 4. There is high uncertainty in the parameter values but comparing to the previous estimate may constrain the SGF to an expected range of 1-3%, as previously suggested. Much of the material is stored on site, direct-discharged, or sent to a WWTP for further treatment prior to disposal. Lacking any quantitative data, no statement on the quantities of these pathways is made here, and determination of the quantities of these pathways will need further study.

3.3. Previous national WWTP sludge generation estimates

Sludge management has been extensively studied for large WWTPs serving 10,000 or more people or designed for a capacity greater than 1 million gallons per day (MGD), and most data available in the literature are specific to these large WWTPs. Four inventory estimates of national annual sludge generation are available in the literature. Beecher et al. (2007) estimated that, in 2004, 6.51 mmt dw/y of treated sludge (biosolids) were generated from 16,583 municipal WWTPs. Rauch-Williams et al. (2018) estimated that 6.70 mmt/y of treated sludge (biosolids) are generated annually. Seiple et al. (2017) modeled national sludge generation from 15,014 WWTPs for primary and conventional secondary treatment of 8.19 mmt/y and 5.65 mmt/y, respectively, totaling to 13.84 mmt/y. The U.S. EPA (2022), through the national greenhouse gas inventory, estimates sludge generation using national sludge generation by interpolation between the years where published data are available (1988, 1996, 1998, and 2004) and forecasts national sludge generation between 2005 and 2020 using the Microsoft Excel Forecast function and prior year estimates. These sludge estimates are generally considered representative regardless of the publication years due to the stability of WWTP design capacity, infrastructure, and specific treatment trains employed, and overlap in the underlying data used to create these inventories.

Beecher et al. (2007) surveyed biosolids state coordinators, a select number of WWTPs, and cross-referenced the EPA Clean Watershed Needs Survey (CWNS). Seiple et al. (2017) synthesized facility data in the EPA 2008 and 2012 CWNS and the EPA Integrated Compliance Information System National Pollutant Discharge Elimination System (ICIS NDPES). The modeled sludge generation data assume an idealized wastewater process that includes primary and secondary conventional activated sludge treatment operating with a constant flow rate (average dry weather flow) and uniform waste quantity, composition, and mixing; industry average wastewater solids concentrations and removal rates; and facility-specific daily average influent flows (Seiple et al., 2017). Rauch-Williams et al. (2018) used data from Beecher et al. (2007), more recent data provided by seven state biosolids coordinators, and data from 109 surveyed US WWTPs and 17 Canadian WWTPs representing approximately 22% of nationally treated municipal wastewater flow and approximately 20% of the total mass of biosolids.

Table 4
DWTP sludge/residuals generation estimates for select countries available in the literature.

| Reference | Ren et al. (2020) | De Carvalho Gomes et al. (2019) | Zhao et al. (2018) | Keeley et al. (2014) | Babatunde and Zhao (2007) |
|-----------|-----------------|-----------------------------|-----------------|-----------------|-----------------------------|
| Year      |                 |                             |                 |                 |                             |
| Country   | Per-capita (MT dw/person-year) | Sludge Generation (mmt dw/year)¹ | Per-capita (MT dw/person-year) | Sludge Generation (mmt dw/year)¹ | Sludge Generation (mmt dw/year) |
| China     | 0.063           | 90.2                        | 1.1             | –              | –                           |
| US        | 0.086           | 28.6                        | 1.1             | –              | 6.6                         |
| Japan     | 0.017           | 2.2                         | 2.3             | 2.9             | 0.29                        |
| Germany   | 0.074           | 6.2                         | 1.5             | –              | –                           |
| UK        | 0.030           | 2.0                         | 2.0             | 1.3             | 0.18                        |
| France    | 0.018           | 1.2                         | 1.0             | –              | –                           |
| South Korea| 0.016           | 0.8                         | –              | –              | –                           |
| Spain     | –               | –                          | 2.6             | –              | –                           |
| Australia  | 0.024           | 0.6                         | 1.8             | –              | –                           |
| Netherlands| 0.024          | 0.4                         | 2.0             | 3.3             | –                           |
| Ireland    | 0.000           | 0.02                        | 3.7             | –              | 0.018                       |

Notes: '–' means the source did not include data for this country. 
¹ Calculated from data and units presented in the original source.

## Page 5

produced in the US. The most recent hard data point in the U.S. EPA (2020) methodology is the Beecher et al. (2007) estimate for 2004. Rauch-Williams et al. (2018), Beecher et al. (2007), and U.S. EPA (2020) specifically include sludge generated from WWTPs in Puerto Rico and other U.S. territories.

The EPA Annual Biosolids Reports (as part of the National Pollutant Discharge Elimination System [NPDES] Electronic Reporting Rule, 40 CFR 127) are available for online viewing through the EPA’s Enforcement and Compliance History Online (ECHO) and provide data for a subset of WWTPs – approximately 1500 NPDES entities with a design flow rate equal to or greater than 1 MGD and/or plants that serve 10,000 people or more (i.e., a subset of all WWTPs in the U.S.). On average, reporting WWTPs generate approximately 4.3 mmt dw/y (Rauch-Williams et al. (2018) for 2016 and 2017 ECHO data), or approximately 64% of total treated sludge (biosolids) generated nationally as estimated in available national datasets. Data reported in the Annual Biosolids Reports include, in a free text format, the total biosolids produced; the treatment processes employed (e.g., pathogen reduction, vector attraction reduction); an indication of the biosolids/sludge management practices employed (e.g., land application, surface disposal, incineration with subcategories such as reclamation site application, bagged product); and masses of the biosolids/sludge directed to each management practice. The biosolids end uses reported by facility in the Annual Biosolids Reports are not straightforward to compile due to the way facilities report data and how the data are presented in the ECHO database (i.e., total tons biosolids treated is applied to each treatment process the plant uses, thus overcounting).

Table 1 presents national WWTP sludge generation estimates by end use from existing national inventories. A comprehensive data source on the treatment processes employed at the nation’s WWTPs is needed to estimate sludge generation more accurately. Beecher et al. (2007) estimated approximately 23% of the sludge was treated to Class A standards and 34% to Class B standards, with the remainder landfilled, incinerated, or stored long-term. Aggregated but incomplete data on the specific treatment process employed (covering approximately 50% of states) and the estimated quantity of biosolids produced by treatment process (covering approximately 25% of states) provides some detail about the prevalence of dewatering technologies used in order of generating the largest quantity of biosolids to the least: centrifuge > belt filter press > drying beds > plate and frame press > vacuum filter > screw press > other dewatering technologies (Beecher et al., 2007). Similarly, stabilization technologies used in order of generating the largest quantity of biosolids to the least are aerobic digestion (AD) > composting > lime/alkaline stabilization > thermal (e.g., heat-dried) > lagoons and reed beds > aerobic digestion (as part of the wastewater treatment process at an activated sludge treatment plant) (Beecher et al., 2007). Aerobic digestion is the most common sludge stabilization technology used by WWTPs, as evidenced by the Seiple et al. (2017) model WWTP.

3.4. WWTP sludge estimates

3.4.1. WWTP approach 1 – extrapolating generated sludge from state data

Only three states (Ohio, New Jersey, Michigan) were found to have complete datasets regarding WWTP sludge management for years 2010–2020. Combined, these states represent approximately 10% of the national population. However, for overlapping years, data were collected from 17 states regarding the quantities of WWTP sludge landfilled. Fig. 1 presents the masses of WWTP sludge landfilled for which data were available by state for years 2010–2020. In many cases, reporting was inconsistent or available only for a single year. For example, in reviewing reports of MSW generation, sludges were occasionally subsumed into larger waste categories such as “Other” in some years or data were collected from one-off reports (e.g., reports to the state legislature). For this reason, the lack of data does not mean zero sludge was landfilled from that state. The per capita landfill rate was derived considering only the severed population of states for which data were available in that year. For 2015–2020, 10–17 of 50 States are accounted for, which represent approximately 50% of the severed US population. Over the past decade, Pennsylvania, Texas, and Virginia tend to landfill the largest percentage of sludge, while Washington tends to landfill the least. Although not visible in Fig. 1, the amount of sludge landfilled in Maine has increased substantially in the previous 2 years as a result of a ban on land application due to toxicity concerns regarding PFAS (Maine PFAS Task Force, 2020).

Approach 1 utilized the ratio of sludge landfilled:generated from Ohio, Michigan, and New Jersey, to extrapolate the national sludge landfilling rate from the remaining state data and considering the severed populations of those states and the nation. The estimated annual sludge landfilled from 2010 to 2020 was 2.2–2.7 mmt dw/year. The estimated annual sludge generation was 7.5–6.1 mmt dw/year for the same years, though there were increases up to 10.3 and 10.1 mmt dw/year in 2013 and 2014, respectively, due to more state-level data in those years accounting for more of the US populace. Estimated WWTP incineration from 2010 to 2020, was 2.5–1.4 mmt dw/year and WWTP land application was 2.7–3.6 mmt dw/year.

3.4.2. Approach 2 – linking MSW and WWTP sludge disposal

In light of the lack of data regarding WWTP sludge generation and disposal, another waste stream (i.e., MSW) was used as a surrogate to estimate WWTP disposal and generation. Total waste landfilled, including MSW, is reported to EPA from most active landfills in the country via the GHGRP. For the states presented in Fig. 1, both MSW and sludge masses were collected from state-reported documents. Across theses states WWTP sludge made up 0.1–3.7% by wet-weight of the total waste disposed per year. Some states separately reported quantities of sludge used as daily cover (e.g., New Jersey considers this beneficial use) at MSW landfills; these estimates include the quantity of sludge accepted for beneficial use and disposal as the destination is the same.

From state-reported data, MSW is approximately 60% of the total mass of waste disposed in MSW landfills annually. Based on data from GHGRP regarding the total masses of waste disposed in landfills, the amount of MSW landfilled in each year from 2010 to 2020 was 184–233 mmt wet weight. The calculations used to derive these values are given in Table S4. The remaining 40% is made up of nonhazardous commercial and industrial wastes, including WWTP sludge. WWTP sludge was found to be 0.1–2% of the total landfill waste composition and the ratio

## Page 6

of WWTP sludge landfill:MSW landfilled (both assumed wet weight as reported) was 3.3–5.0% in any year from 2010 to 2020. For the same years it was estimated WWTP sludge landfilling nationally at 2.1–2.8 mmt dw/year. Using the same R value as Approach 1, total WWTP sludge generation varied between 7.1 and 9.4 mmt dw/year in these years. As shown in Fig. 3, these values are generally in line with previous estimates and show slight decreases over time despite increasing national populations, likely reflected by slight increases in treatment efficiencies and gradually reducing sludge generation quantities per gallons of wastewater treated. This phenomenon is generally observed in Fig. 2, where sludge generation in totality has decreased across states. The discrepancies between the two approaches in years 2011, 2014, and 2017 is believed to be due to large changes in the number of states for which data are available in alternating years. For example, in 2018 data from 17 states were available whereas in 2017 and 2019 data from only 12 and 10 were available, respectively. Many of those additional states were in the northeast US, where population density may be lower, less of the population may be on sewer, and the estimate would therefore be driven the down.

Notably, from the data, 17 states contributed at least 1.2 mmt dw WWTP to landfills in 2018. We could infer that the other 33 states would contribute at least another 1.2 mmt dw; therefore, landfilled sludge should be on the order of 2–3 mmt dw per year, higher than survey based estimates (Beecher et al. 2022; Beecher et al., 2007; Rauch-Williams et al., 2018; Seiple et al., 2017) and the estimate from U.S. EPA (2022).

3.5. Limitations

The need for simple repeatable methods arises from the unique conditions within the US federal system whereby states largely regulate their own programs and data that are not specifically called out in regulations to be reported to U.S. EPA are retained at the state level. In cases where data are known, the known data can be used to “fill in the gaps” but the uncertainty of the estimates is high. Despite this uncertainty, the ability to repeat and maintain the estimates is a considerable cost and labor savings over previous federal or NGO-funded surveys. The surveys provide numerous qualitative and quantitative benefits and were valuable in serving as reference points for this analysis. The estimates presented here are a basis to begin to more completely understand the various lifecycles and management pathways of non-MSW streams that end up in landfills or waste incinerators. As more data become available, the need to “fill the gaps” will decrease and reduce the uncertainty of these estimates. Particularly, incorporating data from Texas, Ohio, Michigan, California, and Florida encompasses most of the U.S. population, but the number of states for which data are not reported (i.e., midwestern states) may have significantly different DWTP and WWTP management strategies.

4. Conclusions

Because of the unique legal framework of the Clean Water Act, the management of drinking water and wastewater sludges is reported by operators to their state environmental agencies and much of this information is not further reported at the federal level. The U.S. EPA uses older industry-wide surveys to annually estimate wastewater sludge. New methods, which utilize state-level data, were developed to estimate DWTP and WWTP sludge generation nationally. In the US, for years 2000–2015, DWTP generation was estimated to be 35–40 mmt dw/year nationally or roughly 150 kg dw/person-year. For drinking water sludge, the method has high uncertainty and is sensitive to the assumed SGF and the assumed MC of the sludges. For wastewater sludges, two approaches were developed to estimate national WWTP sludge generation, utilizing data collected on the quantities of WWTP sludge beneficially used or disposed. As shown in Fig. 3, for 2010–2020, Approach 1 estimated 6.8–10.3 (min to max) mmt dw was generated, whereas Approach 2 found 7.1–9.4 mmt dw WWTP sludge/year. Both of the approaches result in larger values than recent estimates by Seiple et al. (2017) and Beecher et al. (2022) for their respective years of analysis.

## Page 7

The overestimates are likely due to the reporting of states that have most of their populations on sewer (e.g., California, Michigan, Ohio, New Jersey, etc.) so the trends are reflective of those states. Data from 18 states were collected but this reflects nearly 60% of the U.S. population. Additionally, these approaches are similarly sensitive to coefficient assumptions of moisture content. As more data become available from individual states, the confidence in the methodology could improve and the uncertainty will be reduced. Currently the estimates serve only as a best-guess for national drinking water and wastewater sludge generation.

**CRediT authorship contribution statement**

Max J. Krause: Conceptualization, Data curation, Writing – review & Katherine E. Bronstein: Data curation, Formal analysis, Methodology, Writing – original draft.

**Declaration of competing interest**

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

**Data availability**

Data will be attached as supplemental file

**Acknowledgments and Disclaimers**

The views expressed in this article are those of the authors and do not necessarily represent the views or policies of the U.S. Environmental Protection Agency. Any mention of trade names, products, or services does not imply an endorsement by the U.S. Government or the U.S. Environmental Protection Agency. The EPA does not endorse any commercial products, services, or enterprises. Katherine Bronstein was supported by contract 68HERD20A0004 to Research Triangle Institute, Inc.

**Appendix A. Supplementary data**

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2024.142121.

**References**

40 CFR 503 40 CFR 503, 1993. Standards for the Use or Disposal of Sewage Sludge. Code of Federal Regulations.
Ahmad, T., Ahmad, K., Alam, M., 2016a. Characterization of water treatment plant’s sludge and its safe disposal options. Procedia Environ. Sci. 35, 950–955. https://doi.org/10.1016/j.proenv.2016.07.088.
Ahmad, T., Ahmad, K., Alam, M., 2016b. Sustainable management of water treatment sludge through 3R’ concept. J. Clean. Prod. 124, 1–13. https://doi.org/10.1016/j.jclepro.2016.02.073.
Babatunde, A.O., Zhao, Y.Q., 2007. Constructive approaches toward water treatment works sludge management: an international review of beneficial reuses. Crit. Rev. Environ. Sci. Technol. 37 (2), 129–164. https://doi.org/10.1080/10643380600776239.
Basibuyuk, M., Kalat, D., 2004. The use of waterworks sludge for the treatment of vegetable oil refinery industry wastewater. Environ. Technol. 25 (3), 373–380.
Beecher, N., 2016. An update on biosolids trends, successes, & challenges across north America. WWOA 34th Annual Spring Biosolids Symposium, Steven’s Point, WI.
Beecher, N., Goldstein, N., Kester, G., Lono-Batura, M., Crawford, K., Dziezyk, E., 2007. National trends in biosolids management: a survey overview. In: Residuals And Biosolids Conference 2007. Water Environment Federation, pp. 249–256.
Beecher, N., Beecher, J., Burke-Wells, J., Lono-Batura, M., Goldstein, N., Kester, G., Tofley, B., 2022. National biosolids data project: biosolids management in the U.S. https://www.biosolidsdata.org. (Accessed 2 January 2024).
Bourgeois, J., Walsh, M., Gagnon, G., 2004. Treatment of drinking water residuals: comparing sedimentation and dissolved air flotation performance with optimal cation ratios. Water Res. 38 (5), 1173–1182. https://doi.org/10.1016/j.watres.2003.11.018.
Dassanayake, K.B., Jayasinghe, G.Y., Surapaneni, A., Hetherington, C., 2015. A review on alum sludge reuse with special reference to agricultural applications and future challenges. Waste Manag. 38, 321–335. https://doi.org/10.1016/j.wasman.2014.11.025.
De Carvalho Gomes, S., Zhou, J.L., Li, W., Long, G., 2019. Progress in manufacture and properties of construction materials incorporating water treatment sludge: a review. Resour. Conserv. Recycl. 145, 148–159. https://doi.org/10.1016/j.resconrec.2019.02.032.
Dharmappa, H., Hasia, A., Hagare, P., 1997. Water treatment plant residuals management. Water Sci. Technol. 35 (8), 45–56. https://doi.org/10.2166/wst.1997.0296.
Dieter, C.A., Maupin, M.A., Caldwell, R.R., Harris, M.A., Ivahnenko, T.I., Lovelace, J.K., Barber, N.L., Linsey, K.S., 2018. Estimated use of water in the United States in 2010. In: U.S. Geological Survey Circular, vol. 1441. U.S.G. Survey, Reston, VA.
Fiore, F.A., Rodgher, S., Ito, C.Y.K., Bardini, V.S.d.S., Klinsky, L.M.G., 2020. Quality of surface water and generation of sludge at water treatment plants. Revista Ambiente Água 15.
Gallen, C., Eaglesham, G., Drage, D., Nguyen, T.H., Mueller, J., 2018. A mass estimate of perfluorooalkyl substance (PFAS) release from Australian wastewater treatment plants. Chemosphere 208, 975–983.
Hutson, S.S., Barber, N.L., Kenny, J.F., Linsey, K.S., Lumia, D.S., Maupin, M.A., 2004. Estimated use of water in the United States in 2000. In: U.S. Geological Survey Circular, vol. 1268. U.S.G. Survey, Reston, VA.
Ippolito, J.A., Barbarik, K.A., Redente, E.F., 1999. Co-Application effects of water treatment residuals and biosolids on two range grasses. J. Environ. Qual. 28 (5), 1644–1650. https://doi.org/10.2134/jee1999.00472425002800050031x.
Ippolito, J.A., Barbarik, K.A., Elliott, H.A., 2011. Drinking water treatment residuals: a review of recent uses. J. Environ. Qual. 40 (1), 1–12. https://doi.org/10.2134/jeq2010.0242.
Judy, J.D., Silveira, M.L., Agyin-Birikorang, S., O’Connor, G.A., 2009. Drinking water treatment residuals to control phosphorus in soils. #SL 300. https://edis.ifas.ufl.edu/publication/SS513. (Accessed 23 August 2023).
Keeley, J., Jarvis, P., Judd, S.J., 2014. Coagulant recovery from water treatment residuals: a review of applicable technologies. Crit. Rev. Environ. Sci. Technol. 44 (24), 2675–2719. https://doi.org/10.1080/10643389.2013.829766.
Kenny, J.F., Barber, N.L., Hutson, S.S., Linsey, K.S., Lovelace, J.K., Maupin, M.A., 2009. Estimated use of water in the United States in 2005. In: U.S. Geological Survey Circular, vol. 1344. U.S.G. Survey, Reston, VA.
Loganathan, B.G., Sajwan, K.S., Sinclair, E., Senthil Kumar, K., Kannan, K., 2007. Perfluoroalkyl sulfonates and perfluorocarboxylates in two wastewater treatment facilities in Kentucky and Georgia. Water Res. 41 (20), 4611–4620. https://doi.org/10.1016/j.watres.2007.06.045.
Maine Department of Environmental Protection, 2016. Maine solid waste generation and disposal capacity report: calendar year 2014. https://www1.maine.gov/dep/ftp/Juniper-Ridge/additional_documents/Maine%20Solid%20Waste%20Generation%20and%20Disposal%20Capacity%20Report%20Calendar%20Year%202014.pdf. (Accessed 4 April 2023).
Maine PFAS Task Force, 2020. Managing PFAS in Maine.
Maupin, M.A., Kenny, J.F., Hutson, S.S., Lovelace, J.K., Barber, N.L., Linsey, K.S., 2014. Estimated use of water in the United States in 2010. In:

## Page 8

U.S. EPA, 2019. Occurrence data from the third unregulated contaminant monitoring Rule (UCMR 3). https://www.epa.gov/dwucmr/occurrence-data-unregulated-contaminant-monitoring-rule. (Accessed 3 July 2023).U.S. EPA, 2022. Inventory of U.S. Greenhouse gas emissions and sinks: 1990-2020. EPA 430-R-22-003. https://www.epa.gov/ghgemissions/inventory-us-greenhouse-gas-emissions-and-sinks-1990-2020. (Accessed 23 August 2023).Venkatesan, A.K., Halden, R.U., 2013. National inventory of perfluoroalkyl substances in archived US biosolids from the 2001 EPA National Sewage Sludge Survey. J. Hazard Mater. 252, 413-418. https://doi.org/10.1016/j.jhazmat.2013.03.016.Vermont Agency of Natural Resources, 2016. Report on the management of wastewater treatment sludge and septage in Vermont: an analysis of the current status and alternatives to land application. https://dec.vermont.gov/sites/dec/files/wmp/residual/Act%2064_Legislative%20Report%20on%20Sludge%20and%20Septage.pdf. (Accessed 23 August 2023).Winchell, L.J., Wells, M.J.M., Ross, J.J., Fonoll, X., Norton, J.W., Kuplicki, S., Khan, M., Bell, K.Y., 2021. Analyses of per- and polyfluoroalkyl substances (PFAS) through the urban water cycle: toward achieving an integrated analytical workflow across aqueous, solid, and gaseous matrices in water and wastewater treatment. Sci. Total Environ. 774, 145257 https://doi.org/10.1016/j.scitotenv.2021.145257.Zhao, Y., Liu, R., Awe, O.W., Yang, Y., Shen, C., 2018. Acceptability of land application of alum-based water treatment residuals – an explicit and comprehensive review. Chem. Eng. J. 353, 717-726. https://doi.org/10.1016/j.cej.2018.07.143.

