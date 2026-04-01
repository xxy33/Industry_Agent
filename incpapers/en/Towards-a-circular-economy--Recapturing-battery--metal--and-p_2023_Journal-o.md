## Page 1

Towards a circular economy: Recapturing battery, metal, and plastic from soil-size and gravel-size municipal solid waste incineration bottom ash using convolutional neural networks

Chun-Yuan Chen \(^{a,b}\), Teng-To Yu \(^{a,*}\)

\(^{a}\) Department of Resources Engineering, National Cheng Kung University, No. 1, University Road, Tainan City, 701, Taiwan, ROC
\(^{b}\) Ministry of Environment, No. 83, Zhonghua Rd. Sec. 1, Zhongzheng District, Taipei City, 100006, Taiwan, ROC

A R T I C L E I N F O

A B S T R A C T

Handling Editor: Jing Meng

Keywords:
Waste management
Incineration bottom ash
Convolutional neural networks
Municipal solid waste
Artificial intelligence

Utilizing municipal solid waste incineration bottom ash (MIBA) to replace natural aggregate as building material substitutes is running under a circular economy worldwide. Applying pretreatments on MIBA to achieve manageable environmental impacts due to the complex composition of it becomes as a necessary route. We explored the convolutional neural network (CNN) techniques to identify quality scenarios of soil-size (<2 mm) and gravel-size (4-19 mm) MIBA, using 10,122 customized images divided into groups of 5060 normal/visible images and 5062 infrared images with different image resolutions. The CNN models achieved an interpretation accuracy ranging from 83.1% to 97.33% for scenarios of quality consideration under normal and infrared illumination. In addition, the visibility analysis revealed that well-trained CNNs models could detect the unsuitable remains/residues features of metals and batteries, in MIBA. The findings highlighted this model's considerable potential in the field of waste recycling and the recapturing of battery, metal, and plastic from soil-size and gravel-size MIBA.

1. Introduction

The global annual waste generated will increase by 73% by 2050 as compared to 2020 because of an increasing population and people's lifestyles (World Bank, 2020; Zambrano-Monserrrate et al., 2021). Most municipal solid waste (MSW) treatment will shift from landfills to MSW incinerations (MSWI) in the coming future; the reasons are not only the challenges in building new waste landfills but also the benefit of incineration that recovers energy, reduces waste pollution, and achieves a circular economy (Pan et al., 2015; Van Cangehem et al., 2019). MSWI bottom ash (MIBA) is expected to become an urgent issue because of the demand for increasing MSW (Gupta et al., 2021; Chen et al., 2022). Recently, MIBA has been used as an alternative to natural granules, such as sand, gravel, and cement, primarily for road paving, base filling, and controlled low-strength material (Blasenbauer et al., 2020). As such, waste can be considered part of a more circular economy than just being disposed in landfills.

Research highlights MIBA utilization, including the leaching impact on the local environment (Hjelmar et al., 2007). Recovery metal from MIBA (Kuo et al., 2007) has been considered for replacing natural aggregates as building materials (Dou et al., 2017; Joseph et al., 2018). Advantages of reducing the natural sources mining, reducing carbon emissions, and achieving circular economy goals are currently a popular issue. The utilization of MIBA is restricted and limited, not only in specific locations/areas but also in how they are used, even though most areas are still prohibited (Gupta et al., 2021). The complex physicochemical properties of MIBA imply that the risk cannot be addressed or adequately controlled because of its composition, which makes it challenging to replace natural aggregates. One of the underlying causes is the heterogeneous nature of MSW, leading to variations in the physicochemical compositions of MIBA. Its natural composition is typically associated with MSW while treated through an incineration plant. As the circular economy framework is developing worldwide, recovering metals, and separating unburned combustion remains from MIBA are necessary to improve stability and safety. This characteristic secures the usage of MIBA as building material substitutes. Unsuitable residue can re-enter the processing chain or be recovered after treatments to achieve controllable environmental impacts (Zhu et al., 2021). The pretreatment of MIBA in Taiwan (Tsai et al., 2020) and Europe (Syc et al., 2020) includes recovering metals and separating unburned materials by air separation, magnetic separation, and eddy.

* Corresponding author.
E-mail addresses: paricachen@gmail.com (C.-Y. Chen), yutt@mail.ncku.edu.tw (T.-T. Yu).

https://doi.org/10.1016/j.jclepro.2023.139737
Received 29 June 2023; Received in revised form 9 September 2023; Accepted 11 November 2023
Available online 16 November 2023
0959-6526/ © 2023 Elsevier Ltd. All rights reserved.

## Page 2

<table><td colspan="2">List of acronymsResNets residual networksMIBAmunicipal solid waste incineration bottom ashAbbreviations of MIBA quality scenarios for CNNsCNNsconvolutional neural networksDA absence of unsuitable remains in soil-size MIBARFrandom forestBA battery/battery remains in soil-size MIBAWtEwaste-to-energyCA large plastic remains in soil-size MIBAAIartificial intelligenceMA metal remains in soil-size MIBAMSWmunicipal solid wasteXA mixed substance remains in soil-size MIBAMSWIMSW incinerationPA small plastic/plastic remains in soil-size MIBASVMsupport vector machineLDA absence of unsuitable remains in gravel-size MIBAANN/DNNartificial/deep neural networkLMA metal remains in gravel-size MIBAFCfully connectedLPA small plastic/plastic remains in gravel-size MIBAGAPglobal average poolingLBA battery/battery remains in gravel-size MIBA</table>  

Advanced techniques need to be applied to recover resources and improve the quality of MIBA, thus securing environmental safety and controllable risk when processing as an alternative engineering material. Kuo et al. (2007) and Syc et al. (2020) revealed that approximately \(10\%\) of metals remain in MIBA, and more techniques to extract these metals are needed. According to Matos and Sousa- Coutinho (2022), MIBA- related construction materials might have metallic aluminum remains, and this could lead to pores and cracking. Furthermore, the additional proportion of MIBA in construction materials has a threshold to limit its negative impacts on the property and quality of such products. Not only does this improve the performance of the products prepared from MSWI but it has also led to the development of standardized quality- control protocols (Chen et al., 2022). Studies related to quality, including hydrothermal stabilization (Etoh et al., 2009; Jing et al., 2013), the additional material strength related to brick making (Park et al., 2007), and the curing effect (Suescum- Morales et al., 2022) are ongoing.  

Macroscopic studies such as unsuitable remains/residues, appearances, remaining particle sizes/shapes, the influence of unburned substances, and even the metals or battery residues can be carried out using image recognition to improve the effective determination performance and quality in practice. Whether there is an unsuitable residue after pretreatment is a probability issue and some technical barriers still exist. The macroscopic aspect ensures meeting the expected strength of MIBA- made materials, excluding unsuitable remains/residues, and avoiding dissolution from harmful substances, such as batteries or uncertain materials. The restricted utilization becomes acceptable because the risk could be effectively or adequately controlled by limiting the utilization and keeping a threshold limit (Gupta et al., 2021). This ensures the controllable risk impacts; meanwhile, when the unexpected risk should occur, then the top priority is to stop pollution on a controllable scale with the safest and most conservative way. Such an issue depends on manual sorting to mitigate problems, which typically is the most labor- intensive step in the MIBA plants of Europe (Syc et al., 2020) and Taiwan.  

Based on the significant improvement of artificial intelligence (AI) techniques, the chances to overcome these quality issues, particularly CNN algorithms that continually benefit various fields, have increased (Alzubaidi et al., 2021). These benefits include improvements to treat waste and research on the interpretation of the image recognition of household waste, medical waste (Zhou et al., 2022), marine waste, and resource recycling by AI (Mao et al., 2021; Alsubaiei et al., 2022). However, state- of- the- art CNN- related studies associated with MIBA image recognition have yet to be adopted in practice. Although applying AI to improve quality involves bottom ash- related techniques, most research has focused on quantity data- related prediction. For instance, predicting strength associated with concrete products made from fly ash depends on quantity data input (Elevado et al., 2018; Huang et al., 2021; Khambra and Shukla, 2023) and comparing different techniques between random forest (RF) and deep neural network (DNN) in the case of fly ash involves product intensity predictions through quantity data input, such as the proportion of cement, aggregate water, and fly ash (Song et al., 2020), which are not associated with image recognition.  

between random forest (RF) and deep neural network (DNN) in the case of fly ash involves product intensity predictions through quantity data input, such as the proportion of cement, aggregate water, and fly ash (Song et al., 2020), which are not associated with image recognition.  

Therefore, the present research proposes an AI concept for the MIBA image interpretation technique using CNNs. We performed model experiments to recognize the non- combustion remains/residues in MIBA after processing in a pretreatment plant. Further, we compared the model performance in conjunction to various machine learning schema. The use of image recognition techniques to achieve quality improvement and automation inspection in pretreatment plant processing to replace or aid the phase of manual sorting requires suitable development of AI applications. MIBA image recognition is more difficult than general waste image recognition because of its low contrast and complex background, particularly for objects smaller than 20 mm that are difficult to distinguish by manual or general mechanical separation; despite this, it considers the adverse high- temperature environment in some incineration plants where manual picking is almost impossible.  

Our approach attempted to improve the classification quality by using innovative AI techniques of CNN models to recognize quality scenarios through the images of non- combustible remains/residues. To the best of our knowledge, this study is the first to apply CNN techniques to image recognition related to MIBA, and this study provides the following contributions:  

1. Propose innovative CNN techniques for image recognition that are first applied to MIBA-related image recognition, including demonstrating fine-tuned models and bringing more appropriate methods to improve the reliability of ash utilization to achieve circular economy and zero-waste goals. 
2. Provide CNN image recognition related to quality control and provide specific feature visibility assessment related to unsuitable items to explain the proposed model's abilities and understand how CNNs perform, thus opening the research area on the appearance of MIBA through image recognition under a macroscopic lens. 
3. Investigate the identification of batteries, metals, and plastics amidst various MIBA backgrounds, encompassing two grain sizes (soil-size <2 mm and gravel-size 4-19 mm) and two types of lighting (regular and infrared), utilizing three distinct image resolutions (80 × 80, 160 × 160, and 320 × 320). This research facilitates valuable insights for future advancements and feasible applications in relevant domains.  

Neural network- related AI techniques are being developed owing to the high efficiency of computer processing. A famous example that illustrates the success of this technology is how the AlphaGo game can beat Chess King by 8:2 (Silver et al., 2016). A similar technique was used to explore planets in space (Shallue and Vanderburg, 2017) and to predict molecular density (Afzal et al., 2019). Image- related recognition

## Page 3

research fields based on CNNs include comparing the related face recognition from the early 1990s (Lawrence et al., 1997); the development of CNNs and the simplification of the related training parameter settings help the development of large-scale CNN image recognition techniques to rapidly interpret a vast number of image classes (Krizhevsky et al., 2012). More details on the CNN-based performance have been presented by Alzubaidi et al. (2021).

Research regarding remote sensing, such as satellite images, includes using CNNs to develop satellite hyperspectral image classification (Chen et al., 2016). Research also surrounds the use of CNNs for plant categories by crewless aerial vehicles (Ayhan et al., 2020). Li et al. (2018) introduced the development trends of CNNs and stated the significant effect on plant categories from a research review on remote sensing image classification. Research has also explored using CNNs to interpret satellite images of barren land, trees, grass, roads, buildings, and water bodies (Ramanath et al., 2019). CNNs have been used in asbestos roof recognition (Krowczynska et al., 2020; Yu et al., 2022). Related research uses CNNs to analyze the satellite extraction of river locations and has found that it is more efficient than other AI techniques. There is a study on CNN-based forest management with temporal and spatial remote sensing images (Liu et al., 2021). Research related to engineering quality includes topics such as the application of the automatic detection of defects/cracks in constructing engineering structures and concrete (Davtalab et al., 2022). Studies on porosity image recognition in concrete have found that the recognition performance was comparable to that of experts (Song et al., 2020). Research on whether workers wear helmets in construction (Wu and Zhao, 2018) as compared to workers who do not involve images but artificial/deep neural networks (ANN/DNN), such as using the trucks' relevant data to predict the production volume of underground mines and achieve a high correlation coefficient of 0.99 via a 2.49% error rate (Baek and Choi, 2019). Regarding mineral science, Shoji et al. (2018) used CNNs to identify the particle shape/size of volcanic ash minerals by examining 200 frames of each basal shape that is blocky, vesicular, elongated, and rounded separately. In all, 800 frames of \(50 \times 50\)-pixel images were fed to CNNs and indirectly obtained the type of volcanic eruption through an analysis of mineral particle size. Furthermore, CNNs can be used to predict ash content in the coal-mine flotation concentrate process and achieve high prediction accuracies that improve production efficiency (Wen et al., 2021).

Regarding waste, CNN-based AI can detect waste images containing glass, metal, paper, and plastic with a prediction accuracy of 87% (Adedeji and Wang, 2019). CNNs can be used in real-time to interpret the resource recycling materials found in waste, including plastic, metal, glass, and cardboard, with a 95.5%-98.33% accuracy, designed for use in resource recycling plants (Melinte et al., 2020). Optimized CNNs dominate 99.6% accuracy of recycling waste classification (Mao et al., 2021). CNNs can be applied to waste object detection and classification linked to small-size garbage that achieved a performance of 98.61% accuracy (Alsubaei et al., 2022). Research on CNN-based AI techniques can predict biomass, glass, metal and plastic, non-recyclable, other, paper, and unknown to interpret and classify waste (Majchrowska et al., 2022). Regarding medical-related waste recognition, research related to medical waste including gauze, gloves, infusion bags, bottles, infusion instruments, and syringes, has found 3480 images trained a CNN model achieved 97.2% accuracy (Zhou et al., 2022). The concept of the Internet of Things (IoT) combined with CNNs was applied to waste-related image recognition, which improved environmental protection and waste management (Rahman et al., 2022). A review of waste-related applications can be found with more detail in Wu et al. (2023).

Machine learning is brought in to predict the strength of concrete products made from coal-fired fly ash, including methods of ANN, SVM, and RF (Khambra and Shukla, 2023). Regarding the productivity of coal-ash prediction, research based on the consumption of bituminous coal and the capacity of the device indicates that the neural-likes model is best compared with RF and SVM-related methods, which accurately predict the coal ash production of power plants and is beneficial by managing the generation of ash in advance (Qi et al., 2022) Past research has also used ANNs to predict the engineering strength of waste ceramic tile, fly ash, and cement blending (Elevado et al., 2018). Predicting the mechanical strength of environmentally friendly rubber-made concrete production through ANN/DNN helps to reduce construction time and achieve net-zero emissions (Huang et al., 2021). Regarding fly ash intensity, research has discussed the comparison of RF and ANN/DNN-related prediction (Song et al., 2020; Yang et al., 2022).

To summarize previous research, although CNN-based AIs are widely used in image recognition via high-efficiency performance, research regarding MIBA is limited and has mainly focused on recognizing waste-related aspects, according to our literature survey. Based on our research, we have found that image-related CNN studies are currently lacking not only in MIBA but also regarding macroscopic imagery related to quality, such as unsuitable remains/residues, metals, and/or battery residues in ash. According to the EPA Taiwan criteria, MIBA should be free of non-combustibles, ferrous metals, non-ferrous metals, batteries, and identifiable commercial products, which should be determined before use (Tsai et al., 2020). This research proposed an AI solutions via RGB and NIR imagery to automatic sorting for quality inspection of MIBA.

2. Materials and methods

Our research process included image collection, model establishment, training, performance evaluation, and visibility analysis of various features such as size and color.

2.1. Image collection

According to the EPA Taiwan criteria, the unsuitable remains in MIBA include battery/batteries (30 mm × 10 mm), metals (10 mm × 2 mm for screws and 20 mm × 10 mm for keys), plastic items (10 mm × 10 mm and 25 mm × 10 mm unburned can caps in colors of white and red, respectively), and the mixed unsuitable items above are viewed as "unqualified-MIBA". As such, this study used "qualified-MIBA", which means free of unsuitable remains, and two grain sizes: soil-size (<2 mm) and gravel-size particles (4-19 mm). We applied these items to establish a computing routine with the combined model parameters setting called "considered quality", which elicits various scenarios to be discussed.

The above materials were used to simulate the quality situations related to MIBA via an image sampler assembly. The assembly included a base, a camera, and lamps; the base was adjustable at 30 and 45 cm; when the camera and the light were fixed, the camera-captured spectral range was 400-700 nm. Additionally, two types of light were used, namely normal/visible light and infrared. The wavelength range was 400-700 nm and 700-1400 nm, respectively. The configuration of this sample assembly was imported from the sorting work on a conveyor in pretreatment plants. The testing sample included images of \(3000 \times 3000\) pixels with RGB (red, green, and blue). Image processing software was applied to clip the central area into \(2000 \times 2000\)-pixel images to remove the blur effect due to the lens curvature for the model input. The following steps were conducted to perform image acquisition:

Step 1. Determine the quality category of the image sample.
Step 2. Put items into the sample assembly and take a photo representing the quality category with two light types to conduct image couples.
Step 3. Change the situation by rearranging item(s) randomly.
Step 4. Retake pictures to obtain the second frame to represent the quality category.
Step 5. Repeat Steps 2, 3, and 4 until enough frames are obtained.
Step 6. Bundle an image label representing the quality category of the obtained photos.

## Page 4

Step 7. Repeat Steps 1–6 for each sample and label until enough samples are obtained.

The images were divided into 10 categories, including soil-size (<2 mm) and gravel-size (4–19 mm) grain MIBA with or without items under the shooting height of 30 and 45 cm. Each image couple was divided into a standard light group taken under visible light and no light (indoor natural light) and infrared taken under weak infrared and strong infrared. We rotated one image from the images coupled by 180° once; then, we turned it again for all the images in the couple, including the previous one, rotated by 90° while retaining the original images. This process could magnify one image into two images from different angles offline, which is like the concept of “Tai Chi”, a folk tradition in Chinese, meaning that “positive” and “negative” things can be mixed uniformly. In all, 10,122 images were evaluated in this model, including illuminated by normal light, 5060 images, and under infrared, 5062 images datasets, called “TaiChi_MIBA” in this research.

2.2. CNNs architecture, hyper-parameters, and training processing

We used a 4G RAM GeForce GTX 1650 GPU processor on an Intel Core i5 CPU with 16G RAM operated by Microsoft Windows OS. CNN models built using Python 3.8, TensorFlow 2.3 packages, and a Keras module (downloaded from https://keras.io) were used for the process training and valuation. The CNN-based algorithm was developed based on Yamashita et al. (2018). The CNN architecture used in this work included the input layer, convolutional layer-integrated blocks, and classification/output layer to classify the considered quality scenarios. Fig. 1 shows an example of the \(80 \times 80\)–CV4 architecture, Table 1 lists the schematic architectures and hyper-parameters related to the proposed models. We developed \(80 \times 80\)-pixel, \(160 \times 160\)-pixel, and \(320 \times 320\)-pixel inputs with RGB channels, and the output associated with the routine of the considered quality scenarios for the image classification.

“TaiChi_MIBA” datasets included normal light, 5060 images, and under infrared, 5062 images. Each group was divided into 80% for training and 20% for testing (test data are not seen by model during training iterations). The number of training iterations was 800 epochs, with every 32 images containing a training batch randomly fetched from all training images until all of them were selected. This process concluded with 126 batch-trainings for each epoch cycle and the following evaluation with the valuation/test images once finished per iteration. The best interpretation performance of the valuation accuracy was retrieved during all the 800-training epochs.

The convolutional layer was run in \(3 \times 3\) convolution windows/filters, and the max pooling layer was run in a \(2 \times 2\) stride to move and amplify the feature signal to \(1 \times 1\). In other words, this handling selected the maximum value for each region (\(2 \times 2\) stride window) of the map to generate a new enhanced features map. The dropout layer was a hyper-parameter of 0.2 for convolution layers, meaning that it randomly cut off a specified 20% of the network’s inter-layer connections during each

### Table 1
CNN hyper-parameters and architectures.

| Hyper-parameters | CV1 | CV2 | CV3 | CV4 | CV5 | GAP layer |
|-------------------|-----|-----|-----|-----|-----|------------|
| Convolution kernel | 3 × 3 | 3 × 3 | 3 × 3 | 3 × 3 | 3 × 3 | – |
| Filters/neural layers | 32 | 64 | 128 | 256 | 512 | – |
| Max pooling | stride = 2 | stride = 2 | stride = 2 | stride = 2 | stride = 2 | – |
| Dropout | 0.2 | 0.2 | 0.2 | 0.2 | 0.2 | – |
| Activation Architecture | ReLU | ReLU | ReLU | ReLU | ReLU | – |
| \(80 \times 80\)–CV2 | + | + | – | – | – | + |
| \(80 \times 80\)–CV3 | + | + | + | – | – | + |
| \(80 \times 80\)–CV4 | + | + | + | + | – | + |
| \(160 \times 160\)–CV2 | + | + | + | – | – | + |
| \(160 \times 160\)–CV3 | + | + | + | – | – | + |
| \(160 \times 160\)–CV4 | + | + | + | + | + | + |
| \(160 \times 160\)–CV5 | + | + | + | + | + | + |
| \(320 \times 320\)–CV3 | + | + | + | + | – | + |
| \(320 \times 320\)–CV4 | + | + | + | + | – | + |
| \(320 \times 320\)–CV5 | + | + | + | + | + | + |

Note: “+” apply; “–” no apply.

## Page 5

training iteration based on parameter settings. This avoided overfitting. Another way to prevent overfitting was to use image enhancement techniques. Images were randomly rotated, scaled, and flipped in our training scope. This technique processed images in real-time before feeding them to CNNs during the training phase to achieve image augmentation (online image augmentation). We used a rotation with a range of \(\pm 20^\circ\), a zoom with a range of \(\pm 8\%\), and horizontal and vertical flips. These were conducted using the built-in module Keras from the ImageDataGenerator function to perform the operations. Each training batch randomly input a different rotation degree, zoom, and flip from the original image to the model within the range of the hyper-parameters mentioned above. After each batch of network weights was updated, the same process was performed in the next batch by feeding random augmented images and updating the weights again. This process was determined by training each batch with different images changed randomly.

Two connection techniques before the output layer of CNNs are described below:

1. Fully connected (FC) layer: Mostly used in CNNs, consisting of dense layers of connected nodes before the output layer. This concept refers to the study of Lecun et al. (1998) in the early stages of AI development, wherein many networks had extended use, such as AlexNet and VGGs (Yamashita et al., 2018).

2. Global average pooling (GAP) layer: This pooling operation is designed to replace the FC layer in CNNs. It generates one feature map for each corresponding category of the classification task in the last layer before the output layer. GAP keeps the feature maps so that they can be easily interpreted as confidence map categories. Further, unlike the FC layer, no additional parameters are optimized in this layer to avoid overfitting. Moreover, GAP summarizes and preserves the spatial information of input data; thus, it is more robust to retrieve the spatial output. The concept of GAP used in the present study was based on the model developed by Lin et al. (2014).

Based on the comparison of GAP and FC above, we used GAP instead of FC before the output layer for our models. This technique was similarly adopted in ResNets (He et al., 2015). The activation functions used in the present study were rectified linear unit (ReLU) for hidden layers and Softmax for the output/classification layer. Networks were then trained using a stochastic gradient descent (SGD) optimizer (Bottou, 2010) with a set of learning rate = 0.01, learning decay = \(10^{-6}\), momentum = 0.9, and Nesterov = true. The preprocessed images were RGB colors with \(80 \times 80\), \(160 \times 160\), and \(320 \times 320\) pixels, separately. The pixel values were normalized into 0.00–1.00, which were fed into this study's CNNs. During training, once the image was fed, using a convolution of the \(3 \times 3\) kernel generated 32 filters, and each filter formed a convolution map. Taking our \(80 \times 80\)-pixel input image, for example, it generated 32 convolution maps composed of \(76 \times 76\)-pixel blocks, representing the extracted features of the image. Then, we used the \(2 \times 2\) filtering of the max pooling layer (stride = 2) to convert the 32 convolution maps composed of the \(76 \times 76\)-pixel block into a \(38 \times 38\)-pixel block. The second convolution layer used a \(3 \times 3\) kernel and 64 filters to generate \(36 \times 36\) blocks with 64 convolution maps and then used the max pooling layer (stride = 2) again to generate \(18 \times 18\) blocks with 64 convolution maps. These were ready to classify by connecting to the GAP layer to recognize the extracted features of the input image. Once we determined the final layer output, we calculated the probability related to the considered quality scenarios via Softmax by obtaining the highest one for the prediction.

The algorithms for the convolutional layer can be expressed as follows:

\[
F_j = H(\Sigma k_{ij} \otimes x_i + b_j)
\]  

where \(x_i\) and \(F_j\) denote the \(i\)th input map and the \(j\)th output, respectively, and \(k_{ij}\) is a convolutional kernel. The symbol \(\otimes\) denotes convolution, and \(b_j\) is the bias parameter; \(H\) is the activation function mentioned above marked as follows:

(a) For hidden convolution layers:

\[
\text{ReLU}(x) = \max(0, x)
\]  

(b) For output layer:

\[
\text{Softmax} \sigma(x)_i = \frac{e^{x_i}}{\sum_{j=1}^{N} e^{x_j}} \text{ for } j = 1 \text{ to } N
\]  

where \(j\) is the index of the class and \(N\) is the number of neurons linked to the output layer and represents a probability for class \(i\).

3. Results and discussion

3.1. Quality scenarios of MIBA in Taiwan

We utilized a total of ten classes of prepared images for our study, consisting of 5060 images under normal light and 5062 images under infrared, as shown in Table 2. These images were transformed into the "TaiChi_MIBA" image datasets and were fed into our models.

All the images were converted into \(80 \times 80\) pixels, \(160 \times 160\) pixels, and \(320 \times 320\) pixels, separately. In this case, the "qualified" group indicates that they met the quality regulations based on the scenario of {DA, LDA}. In contrast, the "unqualified" group consisted of {BA, CA, MA, XA, PA, LMA, LPA, LBA}, which indicates that they failed to meet the regulations because of unsuitable remains. These images represented the "considered quality" scenarios while being input into our models. A few image samples shown in Figs. 2 and 3 were only the initial 64 images from our 10,122-image database.

3.2. Performance evaluation

The models' performance was scored according to accuracy, precision, recall, and F1-score, respectively. These were calculated from the confusion matrix, consisting of true positive (TP), false positive (FP), true negative (TN), and false negative (FN). Each item is defined as follows:

TP: Indicates that the quality scenarios of MIBA predicted by the model are the same as its true quality scenario. For example, when MIBA was combined with the battery, the model correctly predicted that it was combined with the battery. FP: When the sample did not belong to the

Table 2
Quality scenarios of "TaiChi_MIBA" image datasets.

| Abbreviation | Quality scenario    | Normal light | Infrared |
|---------------|----------------------|--------------|-----------|
| DA            | Soil-size dense MIBA    | 488          | 488       |
| BA            | Battery/battery remains in soil-size MIBA | 420 | 418 |
| CA            | Large plastic remains in soil-size MIBA | 404 | 404 |
| MA            | Metal remains in soil-size MIBA | 492 | 490 |
| XA            | Mixed substance remains in soil-size MIBA | 416 | 420 |
| PA            | Small plastic remains in ash | 480 | 480 |
| LDA            | Gravel-size dense MIBA    | 516          | 518       |
| LMA            | Metal/metal remains in gravel-size MIBA | 660 | 654 |
| LPA            | Small plastic/plastic remains in gravel-size MIBA | 632 | 634 |
| LBA            | Battery/battery remains in gravel-size MIBA | 552 | 556 |
|               | Total                | 5060         | 5062      |

## Page 6

category, but the model classified the sample into this category. For example, when MIBA was not mixed with plastic, but the model predicted that it was mixed with plastic. TN: When a sample did not belong to the category, and the model correctly predicted that the sample did not belong to the category. For example, when MIBA was not mixed with the battery, the model predicted that it was not mixed with the battery. FN: When a sample did not belong to a class, the model predicted that the sample did belong to that class. For instance, when an object was in the category of MIBA with batteries, the model predicted that it was not in the battery category. The performance of image classification was denoted by accuracy, precision, recall, and F1-score as defined by (Li et al., 2018).

Accuracy: This was a primary indicator used for model evaluation. The value represents the ratio of correct predictions among all prediction results that are denoted as follows:

\[
\frac{TP + TN}{TP + TN + FP + FN} \times 100\%
\]

(4)

Precision: This is a measure of the proportion of all positive predictions made that are true positive predictions, denoted as follows:

\[
\frac{TP}{TP + FP}
\]

(5)

Recall: This was the measure of the rate at which all positive numbers in a sample were predicted to be positive, described as follows:

\[
\frac{TP}{TP + FN}
\]

(6)

F1-score: This was defined as the Harmonic mean of precision and recall. The Harmonic mean is another way to calculate the arithmetic mean. It is often better to examine the harmony of data than to use the traditional arithmetic mean, as follows:

\[
\frac{2 \times \text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}
\]

(7)

3.3. Results and training history

The results listed in Table 3 show that the classification tasks achieved 42.49%-97.33% accuracy depending on their resolutions and light conditions. In general, the deeper the network was, the higher was the accuracy. The performance gain ranged from 83.1% to 97.33% on the CV4 and CV5 network depth. Note that there was a significant gain jump between CV2 and CV3, reflecting that at least three convolution layers were required to secure the CNN performance. CNNs performed with an accuracy of 48.61%-87.55% in 80 × 80-pixel, 42.49%-90.21% in 160 × 160-pixel, and 82.21%-95.05% in 320 × 320-pixel inputs under normal light. Among them, the model trained with images that flipped randomly, horizontally, and vertically achieved the highest accuracy of 95.05%. CNN-infrared performed with accuracies of 54.34%-83.10% in 80 × 80 pixels, 58.89%-93.47% in 160 × 160 pixels, and 81.71%-97.33% in 320 × 320 pixels. The model trained with the image augmentation of horizontal/vertical flipped images randomly also exhibited the highest accuracy of 97.33%. The sensitivity between different light conditions was not significant but ensured that CV4 exhibited the performance of >80% of the required network depth. An exception was seen regarding the 320 × 320-pixel input under infrared, according to the accuracy of 71.83%, 71.93%, and 81.71% in CV4 under different resolutions. These results indicated that extending network depths adequately improved the performance of CNN models and

Fig. 2. Example of 64 shuffled normal images; the entire image set is available here: https://drive.google.com/drive/folders/1bn_2sS9OcGvUm4IUiurTciMRd9Pfl4fu?usp=share_link (expires on 2023.12.31).

## Page 7

Table 3 Summary of overall performance (Unit: %).

| Image resolution | CV2 | CV3 | CV4 | CV5 |
|------------------|-----|-----|-----|-----|
|                  | Top-1 accuracy | Top-2 accuracy | Top-1 accuracy | Top-2 accuracy | Top-1 accuracy | Top-2 accuracy | Top-1 accuracy | Top-2 accuracy |
| CNNs-normal      | 48.61 | 79.84 | 86.26 | 97.92 | 87.55 | 98.41 | - | - |
| 160 × 160       | 42.49 | 72.92 | 84.98 | 96.93 | 90.21 | 97.62 | 88.63 | 82.21 |
| 320 × 320       | -    | -    | 82.21 | 95.25 | 87.94 | 97.82 | 95.05 | 89.92 |
| CNNs-infrared   | 54.34 | 73.51 | 71.83 | 89.82 | 83.10 | 95.05 | - | - |
| 160 × 160       | 58.89 | 84.48 | 71.93 | 89.13 | 87.05 | 96.93 | 93.47 | 81.42 |
| 320 × 320       | -    | -    | 81.71 | 95.15 | 90.41 | 97.33 | 97.33 | 91.99 |

a Trained with flips.  
b Trained without flips.

increased the overall accuracy, as did high resolutions. Our results indicated that the Top-2 accuracies exceeded 95% in CV3, CV4, and CV5 under normal light and various resolutions. Similarly, the infrared group achieved this accuracy in CV4 and CV5, except for the 160 × 160 resolution in CV5.

The training histories of CV4 and CV5 are presented in Appendix A, including the accuracy and loss related to the training and test batches under network depth stand. Overfitting was not an issue for the CNNs.

## Page 8

because the training and valuation losses followed the same decreasing trend curve. A comparison of the data related to accuracy and loss revealed that convergence appeared within the initial 300 epochs and increased gradually during later epochs until the end; meanwhile, the accuracies were kept around 80%-97% during this period. As mentioned earlier, we applied image augmentation techniques during the data feeding stage of models. In general, the accuracies consisted of a gap between pieces of training and testing in lower resolutions but not at the 320 × 320 resolution. Furthermore, the training records indicated that when the network became deeper, more stability of recoded values was demonstrated. There was also no significant difference between curves under every light type regarding the recorded historical data. Finally, revealing higher recognition scores under higher resolution images fit here, which is also reflected in the confusion matrices illustrated in Appendix B. Moreover, the training time of each epoch of CNN was longer at the larger input resolution. The 320 × 320 input was the longest, with each epoch spending 55-60 s in a whole period of 12 h for our training process. The lowest was the 80 × 80 input with each epoch spending 4-5 s within an entire period of 40 min in our hardware specification (CNNs architectures list in Appendix C).

3.4. Recognition for considered quality

3.4.1. Multi-class task

Although the overall performance of each model was obtained, several issues remain, such as the scores related to the identification of metal, battery, and unburned combustible materials, which remained in the MIBA. Further, the necessity to conduct an in-depth study by widely examining each item to address these circumstances by analyzing the scores of multi-class tasks is critical. The presented results provide information for future research in the related domains. This section examines the verification results of the ten types of quality scenarios depicted in Table 4. The scores of considered quality including precision, recall, and F1-score related to CNNs listed is computed based on various resolutions of inputs. We discuss the results of CV4, including the difference between each light type depending on its resolutions.

3.4.1.1. Clean MIBA. Recognizes that the qualified, i.e., free of unsuitable items remaining in small particle size ash (DA) works well in 160 × 160 and 320 × 320-pixel inputs; the precision can be up to 0.9787-1.0 under normal light. With large particle sizes (LDA), the task works better under infrared than under normal light, as indicated by a comparison of the results of 0.9038-0.9485 and 0.8081-0.8387 under infrared and normal rays. The scores were more sensitive to its input resolution in classifying DA than LDA and differed mainly in the impact of particle size on the task performed.

3.4.1.2. Battery. Regarding the BA scores, generally, the normal lights worked better than infrared regarding recall of 0.9318-1.0 and 0.6591-0.8977, respectively. It is also evident that batteries in small-size ashes (BA) were slightly better than in larger-size ashes (LBA), mainly because the similar shape and color between large ashes and batteries led to the difficulty of being classified. A comparison of the recall scores ranging from 0.6979 to 0.8646 and from 0.8404 to 0.9255 under both normal light and infrared, respectively, revealed the better performance of the LBA class presented in infrared. The scores were not sensitive to both resolutions and light types in this case; this could be attributed to the fact that the battery remaining was a large object as compared to the surrounding ash and could be distinguished via various light types and resolution changes.

3.4.1.3. Metals. The classification scores of MA and the recall scores were 0.7813-0.9583 and 0.7629-0.9897 between different array inputs under standard and infrared light, respectively. The LMA recall scores were 0.7483-0.8707 under normal light and 0.7639-0.9792 under infrared light. The scores were highly sensitive to both resolutions and light types; this could be attributed to the fact that the metal remaining was a small object and was of a similar color to that of ash and could not resist the light types and resolution changes. In general, the higher resolution input exhibited higher performance. This was mainly because the similar shape between small ash and small-size metals (i.e., screws) made the classification difficult at a low resolution. The highest recall score dominated by the infrared in the 320 × 320-pixel inputs was 0.9792, indicating the advantage of classifying tasks under infrared light.

3.4.1.4. Plastics. Two types of plastic were considered in our study, as mentioned above: the large can cap in red, and the small can cap in

Table 4
Summary of multi-class scores.

| Quality scenarios | 80 × 80 b | 160 × 160 b | 320 × 320 b |
|-------------------|-----------|-------------|-------------|
|                   | Precision | Recall | F1-score | Precision | Recall | F1-score | Precision | Recall | F1-score |
| CNNs-normal a     |           |           |           |           |           |           |           |           |           |
| DA                | 0.7925    | 0.9130   | 0.8485    | 1.0000    | 0.9891   | 0.9945    | 0.9787    | 1.0000   | 0.9892    |
| BA                | 0.9535    | 0.9318   | 0.9425    | 1.0000    | 1.0000   | 1.0000    | 0.9886    | 0.9886   | 0.9886    |
| CA                | 0.9176    | 0.9512   | 0.9341    | 0.9101    | 0.9878   | 0.9474    | 0.9000    | 0.9878   | 0.9419    |
| MA                | 0.7576    | 0.7813   | 0.7692    | 0.9020    | 0.9583   | 0.9293    | 0.9101    | 0.8438   | 0.8757    |
| XA                | 0.9474    | 0.9000   | 0.9231    | 0.9846    | 0.8000   | 0.8828    | 0.9846    | 0.8000   | 0.8828    |
| PA                | 0.9630    | 0.8298   | 0.8914    | 0.9381    | 0.9681   | 0.9529    | 0.8491    | 0.9574   | 0.9000    |
| LDA               | 0.8081    | 0.8333   | 0.8205    | 0.8387    | 0.8125   | 0.8254    | 0.8370    | 0.8021   | 0.8191    |
| LMA               | 0.8013    | 0.8503   | 0.8251    | 0.8029    | 0.7483   | 0.7746    | 0.7273    | 0.8707   | 0.7926    |
| LPA               | 0.9923    | 0.9149   | 0.9520    | 0.9375    | 0.9574   | 0.9474    | 0.9044    | 0.8723   | 0.8881    |
| LBA               | 0.8830    | 0.8646   | 0.8737    | 0.7830    | 0.8646   | 0.8218    | 0.8816    | 0.6979   | 0.7791    |
| CNNs-infrared a   |           |           |           |           |           |           |           |           |           |
| DA                | 0.7350    | 0.9348   | 0.8230    | 0.8333    | 0.9239   | 0.8763    | 0.9375    | 0.9783   | 0.9574    |
| BA                | 0.8406    | 0.6591   | 0.7389    | 0.8495    | 0.8977   | 0.8729    | 0.9420    | 0.7386   | 0.8280    |
| CA                | 0.8395    | 0.8293   | 0.8344    | 0.8831    | 0.8293   | 0.8553    | 0.9091    | 0.8537   | 0.8805    |
| MA                | 0.5920    | 0.762

## Page 9

white. These items present in small-size ash were viewed as CA and PA quality issues, respectively, and the small white caps present in large-size ash were viewed as an LPA quality issue. The scores differed based on their color under different light types; the CA recall ranged from 0.9512 to 0.9878 under normal light, while under infrared, it ranged from 0.8293 to 0.8593, slightly worse than that under normal light. We surmised that the red color of the cap itself led to the increasing difficulty of classifying it under infrared light. In contrast, the white item showed a recall performance ranging from 0.8298 to 0.9681 and from 0.8191 to 0.9255 in PA under normal light and infrared, respectively. In LPA, the recall ranged from 0.8723 to 0.9574 under normal light while scoring between 0.9161 and 0.9301 under infrared. LPA still gained good performance even at a lower resolution in the case of both light types. This finding suggested that the color of an item affected the model classification. This indicated that the training strategy did not always incur a higher cost to obtain good performance, according to the finding that it scored better at lower than higher resolutions.

3.4.1.5. Mixed items. Regarding the scores of the XA classification task, the recall under normal light was 0.8–0.9, and under infrared, it was 0.6625–0.7875, indicating better performance under normal light. This study's findings indicated that the red cap item mainly affected the results and did not indicate that the score could be improved by increasing the resolution of the input image; in some cases, a higher resolution was even worse.

3.4.2. Confusion matrices

We analyzed the recognition scores of the considered quality by examining the value of the confusion matrices. This can lead to the development of a routine that applies this approach to the automatic sorting of MIBA in the pretreatment stage. As such, an in-depth understanding of all the possible factors affecting the scores is required. Confusion matrices are listed in Appendix B. They were obtained based on our validation images captured under different light types; only CV4 and CV5 networks are included in this section for the best performances among all. The rows and columns represent the “Actual” and “Predicted” arranged according to DA, BA, CA, MA, XA, PA, LDA, LMA, LPA, and LBA per row/column, respectively. The results indicated that the models could accurately discriminate the particle size between small and large MIBA, except for CV4 with 80 square inputs, according to zero values in each matrix's upper right and lower left corners. Additionally, the cells marked in the bottom line highlight the numerical changes, which help to identify how the models performed related to specific items or quality conditions. Regarding the increase and/or decline in the cell changes shown in the lower right corners of each matrix, generally, the robustness task worked well for large particle ash under infrared than under normal light at higher resolutions in both the CV4 and the CV5 networks.

The significant change in the scores was that the model misidentified MA as DA, indicating that the value in the fourth column and the first row, under normal light based on different resolutions in each matrix, declined: \(18 \rightarrow 0 \rightarrow 1\). Furthermore, this was associated with the MA identified as MA, showing the value in the fourth column and row: change \(75 \rightarrow 92 \rightarrow 81\). The results that exhibited poor performance in the 80 square images could be mitigated at higher resolutions by classifying MA tasks with the CV4 network. Moreover, under 320 square inputs, we found that MA was identified as PA instead of DA; see the value listed in the fourth column and the sixth row: increase: \(2 \rightarrow 4 \rightarrow 14\). This explained why the higher-resolution model under normal light shifted the performance to gain the recall of DA and to sacrifice the precision of PA as compared to that under infrared, i.e., to sacrifice the recall of BA to achieve a recall of MA and precision of DA: \(74 \rightarrow 87 \rightarrow 95\).

LDA can be identified as LMA, as shown in the values in the seventh column and the eighth row under normal light: change: \(14 \rightarrow 16 \rightarrow 16\); under infrared, change: \(4 \rightarrow 13 \rightarrow 6\), as shown in the task of classifying the LDA performance, where there was a gap between normal light and infrared in the case of such large particle sizes being difficult to classify.

LMA can be identified as LBA, as shown in the values in the eighth column and the tenth row under infrared; decline: \(27 \rightarrow 8 \rightarrow 1\), and under normal light, the change was \(6 \rightarrow 18 \rightarrow 1\). This was also associated with the LMA identified as LMA as shown in the value in the eighth column and row; change: \(125 \rightarrow 110 \rightarrow 128\), \(110 \rightarrow 128 \rightarrow 141\) under normal light and infrared, respectively. This indicated the good classification performance of the LMA task under infrared at high resolutions.

3.5. Visualization task

As we combined the CNNs with GAP techniques, a deeper understanding of the visual evaluation of images related to quality features reflected by items was achieved. Thus, examining the models in this fashion avoided CNNs being viewed as a “black box” operation. The final GAP before the output helped to highlight the specific features of the unsuitable residue and provided additional insight for explaining our proposed models. We devised heat maps from the CNN technique, for example, where the represented heat/red color areas offered more probability of features in this area than those in the cold/blue color areas. The color map addressed the probability intensity in specific areas. Examples of this mapping technique are shown in Figs. 4 and 5 under different light types, indicating that our CNN models illustrated the characteristics of these images and determined what type of quality they belonged to depending on specific features.

This study highlighted how CNNs functioned by integrating feature maps via global average pooling through combined weights while normalizing them into one heat map. Heat maps of integrated features indicated that the larger heat zone appeared in \(80 \times 80\) pixels while it was smaller in \(160 \times 160\) pixels and \(320 \times 320\) pixels. This explained why the low producer index recognized small objects with a high misidentification rate for the task of classifying DA and MA, but had a higher index for identifying large objects, such as large plastic (CA). This high producer index did not degrade for the task of classifying small plastic under gravel-size ashes around (LPA) and under soil-size ashes around (PA); refer to Fig. 4(b), (d), and (e), which show the good separation capability of CA, PA, and LPA, respectively. Additionally, there was a different way of recognizing ash between \(80 \times 80\) pixels and \(320 \times 320\) pixels; a wide-range heat map indicated that they were more divergent under \(160 \times 160\) and \(320 \times 320\) under both light types, as illustrated in Figs. 4(a) and 5(a) Moreover, regarding the CNN's ability to determine the features from a wide ash-covered image, it seemed to accurately assess the large-scale heat map particle arrangements for the DA classification task under such inputs. This might be the reason for achieving higher accuracy. Furthermore, the \(80 \times 80\) pixel input tended to miss the extract features, as shown in Figs. 4(e) and 5(b). Moreover, the task to classify metals from soil- and gravel-size ashes demonstrated samples shown in Figs. 4(f) and 5(c) and (f). We found that even low-light circumstances worked well. Figs. 4(c) and (g) and 5(b) and (g) show the task of classifying BA and LBA under different light types.

3.5.1. Softmax values analysis of test images

Figs. 6-8 illustrate the clustering of Softmax values for ten quality scenarios of test images obtained using the uniform manifold approximation and projection (UMAP) technique (McInnes et al., 2018). In general, the UMAP projected clusters farther apart from each other for better classification effectiveness and closer together for poorer classification. Our analysis of the graphics revealed that the clustering effect achieved by gravel-size MIBA was not significant, particularly in the LDA, LBA, and LMA scenarios. These scenarios showed competition with each other in the overlapping areas between clusters at Softmax values ranging from 0.2 to 0.8. This is currently the model's bottleneck, and future applications of TOP-2 accuracy can address these boundary items. Sorting strategies can be developed by gathering, reworking, and/or sending these items as intermediate products to professional resource

## Page 10

Fig. 4. Visual images/maps under normal light from left to right represent the original images, \(80 \times 80\), \(160 \times 160\), and \(320 \times 320\) pixels, respectively. (a) DA: qualified soil-size ashes; (b) CA: plastic remains in soil-size ashes; (c) BA: battery remains in soil-size ashes; (d) PA: plastic remains in soil-size ashes; (e) LPA: plastic remains in gravel-size ashes; (f) LMA: metal remains in gravel-size ashes; and (g) LBA: battery remains in gravel-size ashes.

Fig. 5. Visual images/maps under infrared from left to right are original images, \(80 \times 80\), \(160 \times 160\), and \(320 \times 320\) pixel maps. (a) DA: qualified soil-size ashes; (b) BA: battery remains in soil-size ashes; (c) MA: metal remains in soil-size ashes; (d) PA: plastic remains in soil-size ashes; (e) LPA: plastic remains in gravel-size ashes; (f) LMA: metal remains in gravel-size ashes; and (g) LBA: battery remains in gravel-size ashes.

recovery plants for further processing.

4. Conclusion and recommendations

In our study, codes with CNNs algorithms were developed to automatic identify the unqualified remains/residual in the pretreatment process of MSWI bottom ash with accuracy up to 83.1–97.33%; those classified objects are including batteries, plastics, metals, and mixed items. Results indicated the high performance in regarding to apply CNNs as image classification handling algorithms for the considered-quality scenarios of MSWI. This study’s models could distinguish particle sizes well, as small as 2 mm, to meet the official requirement of Europe and Taiwan then revealed the significant potential of initiating CNNs and AI techniques to the automatic identification process in the pretreatment plants to improve sorting quality. This work also opens the research area on the detection of MIBA through macroscopic image recognition via AI. We suggest that researchers continue to explore the related image application aspects in further studies. For instance, research should expand on interpreting particle size, shapes, and macroscopic and microscopic connections. The standard images collected from different pretreatment plants worldwide for robust models by combining various AI techniques will elicit more appropriate methods to improve the reliability of ash utilization to achieve a circular economy and zero-waste goals. The key findings are summarized below:

- The accuracy of classification tasks was influenced by their image resolutions and illumination conditions. In general, deeper AI networks led to higher accuracy, and the recognition scores were higher for metals captured by higher-resolution images.
- The color of an item could also impact model performance, as evidenced by the finding that the plastics recognition task scored better at lower resolutions image set. If the remains are covered by a layer of calcium when quicklime were added into the processes than the performance of model shall be decided by the portion of coverage on top of remains and weather the shape of remains been altered or not.

## Page 11

Fig. 6. UMAP clusters of the tested Softmax values. Panel (a) shows the clusters labeled based on the 80 × 80-CV4 normal light model, and several noteworthy situations are highlighted in panels (b) to (e) for the LDA, LBA, LMA, and MA scenarios, respectively. The cluster values are distributed sequentially, and it is evident that the boundaries between each cluster display competition for Softmax values. Furthermore, it can be observed that the rate of misidentification for patterns is relatively high for the samples in these areas.  

Fig. 7. UMAP clusters of tested Softmax values. Panel (a) shows the clusters labeled based on the 160 × 160-CV4 normal light model, and several noteworthy situations are highlighted in panels (b) to (e) for the LPA, LBA, LMA, and MA scenarios, respectively.

## Page 12

(a) (b) (c) (d) (e) Fig. 8. UMAP clusters of tested Softmax values. Panel (a) shows the clusters labeled based on the \(320 \times 320\)-CV4 normal light model, and several noteworthy situations are highlighted in panels (b) to (e) for the LDA, LBA, LMA, and LPA scenarios, respectively.

● CNNs shown the best performance in recapturing battery, metal, and plastic objects from soil- and gravel-size MIBA, with differences primarily attributed to the impact of grain size, color, and shape.
● In general, recapturing items from soil-size MIBA resulted in higher performance than that in the case of gravel-size MIBA, leaving room for further development targeted at gravel-size MIBA tasks. Our UMAP clustering results suggested the need for a TOP-2 accuracy sorting strategy development.

Regarding this study's limitations, the present models used in this research were not necessarily applicable to the various quality situations of concern. As such, we recommend that the routine processing with this approach still be trained with suitable images. Future research should adopt measures for local conditions based on the uncertainty of the on-site environment, the nature of MSW worldwide, the technology used in incineration, and the regulatory restrictions related to MIBA utilization, which are not necessarily identical across countries and regions. The proposed method is not limited to MIBA, and any extension of the as-related imagery to detect quality issue is possible. The different item shapes and colors impacted the model performance, illustrating the necessity to develop an optimized training strategy by combining ensemble networks and various CNN techniques (e.g., ResNets-based) development for image training to be further explored. The infrared ray images captured more reflected information from metal particles that improve the classification scores via proposed method. Our finding suggests that four bands camera work slightly better in automatic classify the metal parts of MIBA remain than normal three bands optical camera. From this example that we found at least 3 layers of CNNs is required for above 80% classification accuracy via this technology, and the imagery incorporated into model training should be randomly flip/rotated/reversed to increase the abundant capability of training model. To detect the particles smaller than 2 mm, capture images with higher definition camera shall perform better than reducing the shooting distance between lens and sample. Since by reduced the distance in half will shrink 50% field of view thus produce four times of images to cover the same turf.

Credit Author Statement

Chun-Yuan Chen: Conceptualization, Methodology, Software, Data curation, Original Draft; Teng-To Yu: Methodology, Draft preparation and revision Investigation, Supervision.

Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

Data availability

Data will be made available on request.

Appendix A. Supplementary data

Supplementary data to this article can be found online at https://doi.org/10.1016/j.jclepro.2023.139737.

References

Adedeji, O., Wang, Z., 2019. Intelligent waste classification system using deep learning convolutional neural network. Procedia Manuf. 35, 607–612. https://doi.org/10.1016/j.promfg.2019.05.086.
Afzal, M.A.F., Sonpal, A., Haghighatlari, M., Schultz, A.J., Hachmann, J., 2019. A deep neural network model for packing density predictions and its application in the study of 1.5 million organic molecules. Chem. Sci. 10 (36), 8374–8383. https://doi.org/10.1039/C9SC02677K.
Alsubaiei, F.S., Al-Wesabi, F.N., Hilal, A.M., 2022. Deep learning-based small object detection and classification model for garbage waste management in smart cities and IoT environment. Appl. Sci. 12, 2281. https://doi.org/10.3390/app12052281.

## Page 13

Alzubaidil, L., Zhang, J., Humaidi, A.J., Al-Dujaili, A., Duan, Y., Al-Shamma, O., Santamaria, J., Fadhel, M.A., Al-Amidie, M., Farhan, L., 2021. Review of deep learning: concepts, CNN architectures, challenges, applications, future directions. J. Big Data. 8, 53. https://doi.org/10.1186/s40537-021-00444-8.  
Ayhan, B., Kwan, C., Budavari, B., Kwan, L., Lu, Y., Perez, D., Li, J., Skarlatos, D., Vlachos, M., 2020. Vegetation detection using deep learning and conventional methods. Remote Sens. 12 (15), 2502. https://doi.org/10.3390/rs12152502.  
Baek, J., Choi, Y., 2019. Deep neural network for ore production and crusher utilization prediction of truck haulage system in underground mine. Appl. Sci. 9, 4180. https://doi.org/10.3390/app9194180.  
Blaenbauer, D., Huber, F., Lederer, J., Quina, M.J., Blanc-Biscarat, D., Bogush, A., Bontempi, E., Blondeau, J., Chimenos, J.M., Dahlbo, H., Fagerqvist, J., Giro-Paloma, J., Hjelmar, O., Hyks, J., Keaney, J., Lupsea-Toader, M., O'Caollai, C.J., Orupold, K., Pajak, T., Simon, F.G., Svecova, L., Syc, M., Ulvang, R., Vaajasaari, K., van Caneghem, J., van Zomeren, A., Vasarevicius, S., Wénger, K., Fellner, J., 2020. Legal situation and current practice of waste incineration bottom ash utilization in Europe. Waste Manag. 102, 868-883. https://doi.org/10.1016/j.wasman.2019.11.031.  
Bottou, L., 2010. Large-scale machine learning with stochastic gradient descent. Proc. Comput. https://doi.org/10.1007/978-3-7908-2604-3.16.  
Chen, D., Zhang, Y., Xu, Y., Nie, Q., Yang, Z., Sheng, W., Qian, G., 2022. Municipal solid waste incineration residues recycled for typical construction materials—a review. RSC Adv. 12 (10), 6279-6291. https://doi.org/10.1039/d1ra08050d.  
Chen, Y., Jiang, H., Li, C., Jia, X., Ghamisi, P., 2016. Deep feature extraction and classification of hyperspectral images based on convolutional neural networks. IEEE Trans. Geosci. Remote 54, 1-20. https://doi.org/10.1109/TGRS.2016.2584107.  
Davlatov, O., Kazemian, A., Yuan, X., Khoshnevis, B., 2022. Automated inspection in robotic additive manufacturing using deep learning for layer deformation detection. J. Intell. Manuf. 33, 771-784. https://doi.org/10.1007/s10845-020-01684-w.  
Dou, X., Ren, F., Nguyen, M.Q., Ahamed, A., Yin, K., Chan, W.P., Chang, V.W.C., 2017. Review of MSWI bottom ash utilization from perspectives of collective characterization, treatment and existing application. Renew. Sustain. Energy Rev. 79, 24-38. https://doi.org/10.1016/j.rser.2017.05.044.  
Elevado, K.J.T., Galupino, J.G., Gallardo, R.S., 2018. Artificial neural network (ANN) modeling of concrete mixed with waste ceramic tiles and fly ash. Int. J. GEOMATE 15 (51), 154-159. https://doi.org/10.21660/2018.51.58567.  
Etoh, J., Kawagoe, T., Shimako, T., Watanabe, K., 2009. Hydrothermal treatment of MSWI bottom ash forming acid-resistant material. Waste Manag. 29 (3), 1048-1057. https://doi.org/10.1016/j.wasman.2008.08.002.  
Gupta, G., Datta, M., Ramana, G.V., Alappat, B.J., Bishnoi, S., 2021. Contaminants of concern (CoCs) pivotal in assessing the fate of MSW incineration bottom ash (MIBA): first results from India and analogy between several countries. Waste Manag. 135, 167-181. https://doi.org/10.1016/j.wasman.2021.08.036.  
He, K., Zhang, X., Ren, S., Sun, J., 2015. Deep Residual Learning for Image Recognition. arXiv preprint. https://doi.org/10.48550/arXiv.1512.03385.  
Hjelmar, O., Holm, J., Crillesen, K., 2007. Utilisation of MSWI bottom ash as sub-base in road construction: first results from a large-scale test site. J. Hazard. Mater. 139 (3), 471-480. https://doi.org/10.1016/j.jhazmat.2006.02.059.  
Huang, X., Zhang, J., Sresakoolchai, J., Kaewunrung, S., 2021. Machine learning aided design and prediction of environmentally friendly rubberised concrete. Sustainability 13 (4), 1691. https://doi.org/10.3390/su13041691.  
Jing, Z., Fan, X., Zhou, L., Fan, J., Zhang, Y., Pan, X., Ishida, E.H., 2013. Hydrothermal solidification behavior of municipal solid waste incineration bottom ash without any additives. Waste Manag. 33 (5), 1182-1189. https://doi.org/10.1016/j.wasman.2013.01.038.  
Joseph, A.M., Snellings, R., van den Heede, P., Matthys, S., De Belie, N., 2018. The use of municipal solid waste incineration ash in various building materials: a Belgian point of view. Materials 11 (1), 141. https://doi.org/10.3390/mat11010141.  
Khambra, G., Shukla, P., 2023. Novel machine learning applications on fly ash based concrete: an overview. Mater. Today: Proc. 80 (3), 3411-3417. https://doi.org/10.1016/j.matpr.2021.07.262.  
Krizhevsky, A., Sutskever, I., Hinton, G.E., 2012. ImageNet classification with deep convolutional neural networks. Commun. ACM 60, 84-90. https://doi.org/10.1145/3065386.  
Krówczyńska, M., Raczko, E., Staniszewska, N., Wilk, E., 2020. Asbestos-cement roofing identification using remote sensing and convolutional neural networks (CNNs). Remote Sens. 12 (3), 408. https://doi.org/10.3390/rs12030408.  
Kuo, N.W., Ma, H.W., Yang, W.F., Hsiao, T.Y., Huang, C.M., 2007. An investigation on the potential of metal recovery from the municipal waste incinerator in Taiwan. Waste Manag. 27, 1673-1679. https://doi.org/10.1016/j.wasman.2006.11.009.  
Lawrence, S., Giles, C.L., Tsoi, A.C., Back, A.D., 1997. Face recognition: a convolutional neural-network approach. IEEE Trans. Neural Network 8 (1), 98-113. https://doi.org/10.1109/72.554195.  
Lecun, Y., Bottou, L., Bengio, Y., Haffner, P., 1998. Gradient-based learning applied to document recognition. Proc. IEEE 86 (11), 2278-2324. https://doi.org/10.1109/5.726791.  
Li, Y., Zhang, H., Xue, X., Jiang, Y., Shen, Q., 2018. Deep learning for remote sensing image classification: a survey. WIREs Data Mining Knowl. Discovery 8, e1264. https://doi.org/10.1002/widm.1264.  
Lin, M., Chen, Q., Yan, S., 2014. Network In Network. arXiv preprint. https://doi.org/10.48550/arXiv.1312.4400.  
Liu, T., Sun, Y., Wang, C., Zhang, Y., Qiu, Z., Gong, W., Lei, S., Tong, X.,

## Page 14

learning approach for medical waste classification. Sci. Rep. 12, 2159. https://doi.org/10.1038/s41598-022-06146-2.Zhu, J., Wei, Z., Luo, Z., Yu, L., Yin, K., 2021. Phase changes during various treatment processes for incineration bottom ash from municipal solid wastes: a review in the application-environment nexus. Environ. Pollut. 287, 117618 https://doi.org/10.1016/j.envpol.2021.117618.

