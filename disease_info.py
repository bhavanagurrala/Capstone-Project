"""
Disease Information Database
Contains detailed information about all 33 plant diseases supported by the model
"""

def get_disease_slug(disease_name):
    """Convert disease name to URL-friendly slug"""
    return disease_name.lower().replace(' ', '-')

# Comprehensive disease information database
DISEASE_DATABASE = {
    'Apple scab': {
        'plant': 'Apple',
        'scientific_name': 'Venturia inaequalis',
        'severity': 'High',
        'description': 'Apple scab is a fungal disease that affects apple trees, causing significant damage to leaves, fruit, and young twigs.',
        'symptoms': [
            'Dark, olive-green to brown spots on leaves',
            'Velvety or fuzzy appearance on leaf spots',
            'Premature leaf drop',
            'Scabby lesions on fruit',
            'Deformed or cracked fruit'
        ],
        'causes': [
            'Fungal infection by Venturia inaequalis',
            'Cool, wet weather conditions',
            'Infected fallen leaves from previous season',
            'Poor air circulation around trees'
        ],
        'treatment': [
            'Apply fungicides at regular intervals during spring',
            'Remove and destroy infected leaves and fruit',
            'Prune trees to improve air circulation',
            'Use resistant apple varieties',
            'Apply lime sulfur spray during dormant season'
        ],
        'prevention': [
            'Plant scab-resistant varieties',
            'Ensure proper spacing between trees',
            'Remove fallen leaves in autumn',
            'Avoid overhead irrigation',
            'Apply preventive fungicide sprays'
        ]
    },
    'Apple Black rot': {
        'plant': 'Apple',
        'scientific_name': 'Botryosphaeria obtusa',
        'severity': 'High',
        'description': 'Black rot is a serious fungal disease affecting apple trees, causing fruit rot, leaf spots, and limb cankers.',
        'symptoms': [
            'Purple or reddish spots on leaves',
            'Brown to black circular lesions on fruit',
            'Mummified fruit that remains on tree',
            'Cankers on branches and trunk',
            'Premature fruit drop'
        ],
        'causes': [
            'Fungal pathogen Botryosphaeria obtusa',
            'Warm, humid weather',
            'Infected plant debris',
            'Wounds or injuries on tree'
        ],
        'treatment': [
            'Remove and destroy infected fruit and branches',
            'Apply appropriate fungicides',
            'Prune out cankers during dormant season',
            'Improve tree vigor through proper fertilization'
        ],
        'prevention': [
            'Remove mummified fruit from tree and ground',
            'Prune to improve air circulation',
            'Apply preventive fungicide sprays',
            'Maintain tree health with proper care'
        ]
    },
    'Apple Cedar apple rust': {
        'plant': 'Apple',
        'scientific_name': 'Gymnosporangium juniperi-virginianae',
        'severity': 'Medium',
        'description': 'Cedar apple rust is a fungal disease that requires both apple and cedar trees to complete its life cycle.',
        'symptoms': [
            'Bright orange or yellow spots on upper leaf surface',
            'Small tube-like projections on leaf undersides',
            'Premature leaf drop',
            'Fruit lesions with raised edges',
            'Reduced fruit quality'
        ],
        'causes': [
            'Fungal spores from cedar trees',
            'Wet spring weather',
            'Presence of both apple and cedar trees nearby'
        ],
        'treatment': [
            'Apply fungicides during spring',
            'Remove nearby cedar trees if possible',
            'Prune infected branches'
        ],
        'prevention': [
            'Plant resistant apple varieties',
            'Remove cedar trees within 2 miles',
            'Apply preventive fungicide sprays',
            'Ensure good air circulation'
        ]
    },
    'Apple healthy': {
        'plant': 'Apple',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy apple leaf with no signs of disease or pest damage.',
        'symptoms': [
            'Vibrant green color',
            'Smooth leaf surface',
            'No spots or discoloration',
            'Normal leaf shape and size'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Maintain good cultural practices',
            'Provide adequate water and nutrients',
            'Monitor regularly for early disease detection',
            'Ensure proper pruning and spacing'
        ]
    },
    'Cherry Powdery mildew': {
        'plant': 'Cherry',
        'scientific_name': 'Podosphaera clandestina',
        'severity': 'Medium',
        'description': 'Powdery mildew is a common fungal disease affecting cherry trees, covering leaves with white powdery growth.',
        'symptoms': [
            'White powdery coating on leaves',
            'Distorted or curled leaves',
            'Stunted shoot growth',
            'Reduced fruit quality',
            'Premature leaf drop'
        ],
        'causes': [
            'Fungal pathogen Podosphaera clandestina',
            'High humidity with dry conditions',
            'Poor air circulation',
            'Dense canopy'
        ],
        'treatment': [
            'Apply sulfur-based fungicides',
            'Remove severely infected leaves',
            'Prune to improve air flow',
            'Apply horticultural oil sprays'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Ensure adequate spacing',
            'Prune for good air circulation',
            'Avoid excessive nitrogen fertilization'
        ]
    },
    'Cherry healthy': {
        'plant': 'Cherry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy cherry leaf showing no signs of disease or damage.',
        'symptoms': [
            'Dark green, glossy leaves',
            'Uniform leaf color',
            'No fungal growth or spots',
            'Normal leaf texture'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Regular monitoring',
            'Proper irrigation',
            'Balanced fertilization',
            'Good orchard hygiene'
        ]
    },
    'Corn Cercospora leaf spot Gray leaf spot': {
        'plant': 'Corn',
        'scientific_name': 'Cercospora zeae-maydis',
        'severity': 'High',
        'description': 'Gray leaf spot is a significant fungal disease of corn causing rectangular lesions and yield loss.',
        'symptoms': [
            'Small, rectangular lesions on leaves',
            'Gray to tan colored spots',
            'Lesions parallel to leaf veins',
            'Premature leaf death',
            'Reduced photosynthesis'
        ],
        'causes': [
            'Fungal pathogen Cercospora zeae-maydis',
            'Warm, humid conditions',
            'Infected crop residue',
            'Continuous corn cropping'
        ],
        'treatment': [
            'Apply appropriate fungicides',
            'Remove infected plant debris',
            'Rotate crops',
            'Use resistant hybrids'
        ],
        'prevention': [
            'Plant resistant corn varieties',
            'Practice crop rotation',
            'Tillage to bury crop residue',
            'Adequate plant spacing'
        ]
    },
    'Corn Common rust': {
        'plant': 'Corn',
        'scientific_name': 'Puccinia sorghi',
        'severity': 'Medium',
        'description': 'Common rust is a fungal disease producing characteristic rust-colored pustules on corn leaves.',
        'symptoms': [
            'Small, reddish-brown pustules on leaves',
            'Pustules on both leaf surfaces',
            'Yellow halo around pustules',
            'Premature leaf drying',
            'Reduced kernel development'
        ],
        'causes': [
            'Fungal pathogen Puccinia sorghi',
            'Cool to moderate temperatures',
            'High humidity',
            'Wind-borne spores'
        ],
        'treatment': [
            'Apply fungicides if severe',
            'Remove infected leaves',
            'Monitor disease progression'
        ],
        'prevention': [
            'Plant resistant hybrids',
            'Early planting to avoid peak infection',
            'Balanced fertilization',
            'Field scouting and monitoring'
        ]
    },
    'Corn Northern Leaf Blight': {
        'plant': 'Corn',
        'scientific_name': 'Exserohilum turcicum',
        'severity': 'High',
        'description': 'Northern Leaf Blight causes large, cigar-shaped lesions on corn leaves, significantly reducing yield.',
        'symptoms': [
            'Long, elliptical gray-green lesions',
            'Lesions turn tan or brown as they age',
            'Lesions may merge and kill entire leaf',
            'Most common on lower leaves first',
            'Reduced grain fill'
        ],
        'causes': [
            'Fungal pathogen Exserohilum turcicum',
            'Moderate temperatures and high humidity',
            'Infected corn residue',
            'Susceptible corn varieties'
        ],
        'treatment': [
            'Apply foliar fungicides',
            'Remove crop residue',
            'Crop rotation',
            'Use resistant hybrids'
        ],
        'prevention': [
            'Plant resistant corn hybrids',
            'Rotate with non-host crops',
            'Bury crop residue through tillage',
            'Maintain balanced fertility'
        ]
    },
    'Corn healthy': {
        'plant': 'Corn',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy corn leaf with normal green coloration and no disease symptoms.',
        'symptoms': [
            'Bright green color',
            'No lesions or spots',
            'Normal leaf structure',
            'Vigorous growth'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Select adapted hybrids',
            'Proper nutrient management',
            'Adequate moisture',
            'Regular field monitoring'
        ]
    },
    'Grape Black rot': {
        'plant': 'Grape',
        'scientific_name': 'Guignardia bidwellii',
        'severity': 'High',
        'description': 'Black rot is one of the most serious diseases of grapes, causing severe fruit and leaf damage.',
        'symptoms': [
            'Circular tan to brown spots on leaves',
            'Black pycnidia (tiny dots) in leaf spots',
            'Fruit turns brown then black and mummifies',
            'Shriveled berries hanging on clusters',
            'Young shoot lesions'
        ],
        'causes': [
            'Fungal pathogen Guignardia bidwellii',
            'Warm, wet weather',
            'Infected mummified berries',
            'Poor vineyard sanitation'
        ],
        'treatment': [
            'Apply fungicides regularly',
            'Remove mummified fruit',
            'Prune infected canes',
            'Improve air circulation'
        ],
        'prevention': [
            'Remove mummified berries from vine and ground',
            'Prune for good air movement',
            'Apply preventive fungicide program',
            'Remove wild grape vines nearby'
        ]
    },
    'Grape Esca': {
        'plant': 'Grape',
        'scientific_name': 'Multiple fungi',
        'severity': 'Very High',
        'description': 'Esca (Black Measles) is a complex fungal disease affecting grapevines, often fatal to mature vines.',
        'symptoms': [
            'Tiger-stripe pattern on leaves (yellow and green)',
            'Leaf edges turn brown and curl',
            'Dark streaks in wood when cut',
            'Berry spotting and shriveling',
            'Sudden vine death (apoplexy)'
        ],
        'causes': [
            'Complex of multiple fungi',
            'Pruning wounds',
            'Stressed vines',
            'Old vine age'
        ],
        'treatment': [
            'No cure available',
            'Remove severely infected vines',
            'Trunk surgery to remove infected wood',
            'Reduce vine stress'
        ],
        'prevention': [
            'Protect pruning wounds',
            'Minimize vine stress',
            'Balanced water and nutrients',
            'Delay pruning until late winter'
        ]
    },
    'Grape Leaf blight': {
        'plant': 'Grape',
        'scientific_name': 'Pseudocercospora vitis',
        'severity': 'Medium',
        'description': 'Leaf blight causes irregular lesions on grape leaves, reducing photosynthesis and vine vigor.',
        'symptoms': [
            'Irregular brown spots on leaves',
            'Spots may have yellow halos',
            'Premature defoliation',
            'Reduced vine vigor',
            'Dark brown to black lesions'
        ],
        'causes': [
            'Fungal pathogen',
            'Warm, humid conditions',
            'Poor air circulation',
            'Dense canopy'
        ],
        'treatment': [
            'Apply copper-based fungicides',
            'Remove infected leaves',
            'Improve canopy management',
            'Ensure good drainage'
        ],
        'prevention': [
            'Proper canopy management',
            'Adequate vine spacing',
            'Remove leaf debris',
            'Apply preventive fungicides'
        ]
    },
    'Grape healthy': {
        'plant': 'Grape',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy grape leaf displaying normal color and structure.',
        'symptoms': [
            'Deep green color',
            'No spots or discoloration',
            'Normal leaf shape',
            'Healthy veins'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Good vineyard practices',
            'Proper canopy management',
            'Regular monitoring',
            'Balanced nutrition'
        ]
    },
    'Peach Bacterial spot': {
        'plant': 'Peach',
        'scientific_name': 'Xanthomonas arboricola pv. pruni',
        'severity': 'High',
        'description': 'Bacterial spot is a serious disease of peaches causing fruit and leaf damage, reducing marketability.',
        'symptoms': [
            'Small, dark spots on leaves',
            'Centers of spots may fall out (shot-hole)',
            'Sunken lesions on fruit',
            'Fruit cracks and gummosis',
            'Premature leaf drop'
        ],
        'causes': [
            'Bacterial pathogen Xanthomonas',
            'Wet, windy weather',
            'Rainfall and water splash',
            'Infected plant material'
        ],
        'treatment': [
            'Apply copper-based bactericides',
            'Remove infected branches',
            'Improve air circulation through pruning',
            'Avoid overhead irrigation'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Apply copper sprays preventively',
            'Prune for air circulation',
            'Avoid working with wet foliage'
        ]
    },
    'Peach healthy': {
        'plant': 'Peach',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy peach leaf with no disease symptoms.',
        'symptoms': [
            'Bright green leaves',
            'Smooth leaf texture',
            'No spots or holes',
            'Normal growth'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Proper tree care',
            'Regular pruning',
            'Adequate watering',
            'Disease monitoring'
        ]
    },
    'Pepper bell Bacterial spot': {
        'plant': 'Pepper',
        'scientific_name': 'Xanthomonas campestris',
        'severity': 'High',
        'description': 'Bacterial spot severely affects pepper plants, causing leaf spots and fruit lesions.',
        'symptoms': [
            'Small, dark spots on leaves',
            'Raised, brown spots on fruit',
            'Spots may have yellow halos',
            'Leaf drop and defoliation',
            'Reduced fruit quality'
        ],
        'causes': [
            'Bacterial pathogen Xanthomonas',
            'Warm, humid weather',
            'Water splash from rain or irrigation',
            'Contaminated seeds or transplants'
        ],
        'treatment': [
            'Apply copper-based bactericides',
            'Remove infected plants',
            'Improve air circulation',
            'Reduce humidity'
        ],
        'prevention': [
            'Use disease-free seeds',
            'Plant resistant varieties',
            'Practice crop rotation',
            'Avoid overhead watering',
            'Apply preventive copper sprays'
        ]
    },
    'Pepper bell healthy': {
        'plant': 'Pepper',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy pepper plant leaf with vibrant color.',
        'symptoms': [
            'Dark green leaves',
            'No spots or blemishes',
            'Normal leaf size',
            'Healthy appearance'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Good cultural practices',
            'Proper spacing',
            'Adequate nutrition',
            'Regular monitoring'
        ]
    },
    'Potato Early blight': {
        'plant': 'Potato',
        'scientific_name': 'Alternaria solani',
        'severity': 'High',
        'description': 'Early blight is a common fungal disease causing characteristic target-spot lesions on potato leaves.',
        'symptoms': [
            'Dark brown spots with concentric rings',
            'Target-like circular patterns',
            'Lower leaves affected first',
            'Yellowing around lesions',
            'Premature defoliation'
        ],
        'causes': [
            'Fungal pathogen Alternaria solani',
            'Warm temperatures',
            'High humidity and leaf wetness',
            'Stressed plants'
        ],
        'treatment': [
            'Apply fungicides regularly',
            'Remove infected lower leaves',
            'Improve air circulation',
            'Ensure adequate nutrition'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Practice crop rotation (3-4 years)',
            'Avoid overhead irrigation',
            'Remove crop debris',
            'Maintain plant vigor'
        ]
    },
    'Potato Late blight': {
        'plant': 'Potato',
        'scientific_name': 'Phytophthora infestans',
        'severity': 'Very High',
        'description': 'Late blight is the most devastating potato disease, historically causing famines. Can destroy entire crops rapidly.',
        'symptoms': [
            'Water-soaked lesions on leaves',
            'White fungal growth on leaf undersides',
            'Brown to black lesions spreading quickly',
            'Entire plants can collapse',
            'Tuber rot with brown, granular flesh'
        ],
        'causes': [
            'Oomycete pathogen Phytophthora infestans',
            'Cool, wet weather',
            'Infected seed potatoes',
            'Wind-borne spores'
        ],
        'treatment': [
            'Apply systemic fungicides immediately',
            'Remove and destroy infected plants',
            'Destroy infected tubers',
            'Harvest promptly in dry weather'
        ],
        'prevention': [
            'Plant certified disease-free seed',
            'Use resistant varieties',
            'Apply preventive fungicide program',
            'Monitor weather and disease forecasts',
            'Ensure good drainage'
        ]
    },
    'Potato healthy': {
        'plant': 'Potato',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy potato leaf with normal green color.',
        'symptoms': [
            'Vibrant green leaves',
            'No lesions or spots',
            'Healthy growth',
            'Normal leaf texture'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Use certified seed potatoes',
            'Proper hilling and cultivation',
            'Adequate moisture',
            'Regular scouting'
        ]
    },
    'Strawberry Leaf scorch': {
        'plant': 'Strawberry',
        'scientific_name': 'Diplocarpon earlianum',
        'severity': 'Medium',
        'description': 'Leaf scorch is a fungal disease affecting strawberry plants, causing distinctive purple-bordered spots.',
        'symptoms': [
            'Purple to brown spots on leaves',
            'Spots have reddish-purple borders',
            'Centers of spots turn gray or tan',
            'Leaves may turn brown and dry out',
            'Reduced plant vigor'
        ],
        'causes': [
            'Fungal pathogen Diplocarpon',
            'Warm, humid weather',
            'Overhead irrigation',
            'Dense plant growth'
        ],
        'treatment': [
            'Apply appropriate fungicides',
            'Remove infected leaves',
            'Improve air circulation',
            'Reduce humidity around plants'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Adequate plant spacing',
            'Drip irrigation instead of overhead',
            'Remove old leaves after harvest',
            'Rotate planting beds'
        ]
    },
    'Strawberry healthy': {
        'plant': 'Strawberry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy strawberry leaf with bright green color.',
        'symptoms': [
            'Bright green leaves',
            'No discoloration',
            'Healthy trifoliate leaves',
            'Normal growth'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Good bed preparation',
            'Proper watering',
            'Balanced fertilization',
            'Regular monitoring'
        ]
    },
    'Tomato Bacterial spot': {
        'plant': 'Tomato',
        'scientific_name': 'Xanthomonas spp.',
        'severity': 'High',
        'description': 'Bacterial spot causes significant damage to tomato leaves and fruit, reducing yield and quality.',
        'symptoms': [
            'Small, dark brown spots on leaves',
            'Spots may have yellow halos',
            'Raised spots on green fruit',
            'Scab-like lesions on ripe fruit',
            'Severe defoliation'
        ],
        'causes': [
            'Bacterial pathogens Xanthomonas',
            'Warm, wet conditions',
            'Contaminated seeds',
            'Water splash from rain'
        ],
        'treatment': [
            'Apply copper-based products',
            'Remove severely infected plants',
            'Improve air flow',
            'Reduce leaf wetness'
        ],
        'prevention': [
            'Use disease-free seeds and transplants',
            'Practice crop rotation',
            'Avoid overhead irrigation',
            'Stake and prune for air circulation',
            'Apply preventive copper sprays'
        ]
    },
    'Tomato Early blight': {
        'plant': 'Tomato',
        'scientific_name': 'Alternaria solani',
        'severity': 'High',
        'description': 'Early blight is a common tomato disease causing target-spot lesions and progressive defoliation.',
        'symptoms': [
            'Brown spots with concentric rings',
            'Bull\'s-eye or target pattern',
            'Lower, older leaves affected first',
            'Leaf yellowing and drop',
            'Lesions on stems and fruit'
        ],
        'causes': [
            'Fungal pathogen Alternaria solani',
            'Warm, humid weather',
            'Heavy dews',
            'Stressed plants'
        ],
        'treatment': [
            'Apply fungicides at first symptoms',
            'Remove infected lower leaves',
            'Mulch to prevent soil splash',
            'Improve plant nutrition'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Rotate crops (3-4 years)',
            'Space plants adequately',
            'Use drip irrigation',
            'Apply preventive fungicides'
        ]
    },
    'Tomato Late blight': {
        'plant': 'Tomato',
        'scientific_name': 'Phytophthora infestans',
        'severity': 'Very High',
        'description': 'Late blight can destroy tomato crops rapidly, especially in cool, wet conditions.',
        'symptoms': [
            'Large, water-soaked lesions on leaves',
            'White fungal growth on leaf undersides',
            'Brown to black stem lesions',
            'Greasy-looking spots on fruit',
            'Rapid plant collapse'
        ],
        'causes': [
            'Oomycete Phytophthora infestans',
            'Cool temperatures (60-70°F)',
            'High humidity and rainfall',
            'Infected transplants or nearby potatoes'
        ],
        'treatment': [
            'Apply systemic fungicides immediately',
            'Remove and destroy infected plants',
            'Bag plants before removal to prevent spread',
            'Do not compost infected material'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Monitor disease forecast systems',
            'Apply preventive fungicides in conducive weather',
            'Ensure good air circulation',
            'Avoid overhead watering'
        ]
    },
    'Tomato Leaf Mold': {
        'plant': 'Tomato',
        'scientific_name': 'Passalora fulva',
        'severity': 'Medium',
        'description': 'Leaf mold primarily affects greenhouse tomatoes, causing yellow patches and fuzzy growth on leaves.',
        'symptoms': [
            'Pale green to yellow patches on upper leaf surface',
            'Olive-green to brown fuzzy growth underneath',
            'Lower leaves affected first',
            'Leaves curl and die',
            'Flower drop may occur'
        ],
        'causes': [
            'Fungal pathogen Passalora fulva',
            'High humidity (above 85%)',
            'Poor air circulation',
            'Common in greenhouses'
        ],
        'treatment': [
            'Reduce humidity below 85%',
            'Improve greenhouse ventilation',
            'Apply appropriate fungicides',
            'Remove infected leaves'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Maintain good air circulation',
            'Control humidity levels',
            'Space plants adequately',
            'Heat and ventilate greenhouses'
        ]
    },
    'Tomato Septoria leaf spot': {
        'plant': 'Tomato',
        'scientific_name': 'Septoria lycopersici',
        'severity': 'High',
        'description': 'Septoria leaf spot is a common tomato disease characterized by numerous small spots with gray centers.',
        'symptoms': [
            'Numerous small, circular spots on leaves',
            'Gray to tan centers with dark borders',
            'Tiny black dots (fungal structures) in spots',
            'Lower leaves affected first',
            'Progressive defoliation upward'
        ],
        'causes': [
            'Fungal pathogen Septoria lycopersici',
            'Warm, wet weather',
            'Splashing rain or irrigation water',
            'Infected crop debris'
        ],
        'treatment': [
            'Apply fungicides regularly',
            'Remove infected lower leaves',
            'Mulch to reduce soil splash',
            'Improve air circulation'
        ],
        'prevention': [
            'Use disease-free transplants',
            'Rotate crops',
            'Remove crop debris',
            'Use drip irrigation',
            'Apply preventive fungicides'
        ]
    },
    'Tomato Spider mites': {
        'plant': 'Tomato',
        'scientific_name': 'Tetranychus urticae',
        'severity': 'Medium',
        'description': 'Spider mites are tiny pests that suck plant sap, causing stippling and webbing on tomato plants.',
        'symptoms': [
            'Fine stippling or speckling on leaves',
            'Yellowing and bronzing of leaves',
            'Fine webbing on leaves and stems',
            'Leaf drop in severe cases',
            'Reduced plant vigor'
        ],
        'causes': [
            'Two-spotted spider mites',
            'Hot, dry weather',
            'Dusty conditions',
            'Excessive nitrogen'
        ],
        'treatment': [
            'Spray with water to dislodge mites',
            'Apply insecticidal soap or oil',
            'Use miticides if severe',
            'Introduce predatory mites'
        ],
        'prevention': [
            'Regular monitoring',
            'Maintain adequate moisture',
            'Avoid water stress',
            'Remove heavily infested leaves',
            'Encourage beneficial insects'
        ]
    },
    'Tomato Target Spot': {
        'plant': 'Tomato',
        'scientific_name': 'Corynespora cassiicola',
        'severity': 'High',
        'description': 'Target spot produces concentric ring lesions similar to early blight but with different characteristics.',
        'symptoms': [
            'Brown spots with concentric rings',
            'Lighter colored center than early blight',
            'Affects all plant parts',
            'Leaf yellowing and drop',
            'Fruit lesions affecting quality'
        ],
        'causes': [
            'Fungal pathogen Corynespora',
            'Warm, humid conditions',
            'Prolonged leaf wetness',
            'Infected plant debris'
        ],
        'treatment': [
            'Apply appropriate fungicides',
            'Remove infected plant material',
            'Improve air circulation',
            'Reduce humidity'
        ],
        'prevention': [
            'Use resistant varieties if available',
            'Practice crop rotation',
            'Mulch to prevent soil splash',
            'Avoid overhead irrigation',
            'Space plants for air flow'
        ]
    },
    'Tomato Yellow Leaf Curl Virus': {
        'plant': 'Tomato',
        'scientific_name': 'TYLCV',
        'severity': 'Very High',
        'description': 'TYLCV is a devastating viral disease transmitted by whiteflies, causing severe yield losses.',
        'symptoms': [
            'Upward curling of leaf margins',
            'Yellowing between leaf veins',
            'Stunted plant growth',
            'Reduced fruit set',
            'Small, hardened leaves'
        ],
        'causes': [
            'Tomato Yellow Leaf Curl Virus',
            'Transmitted by whiteflies (Bemisia tabaci)',
            'Infected transplants',
            'Nearby infected plants'
        ],
        'treatment': [
            'No cure - remove infected plants',
            'Control whitefly populations',
            'Use reflective mulches',
            'Apply insecticides for whiteflies'
        ],
        'prevention': [
            'Plant resistant varieties',
            'Use insect-proof screens in greenhouses',
            'Control whiteflies with insecticides',
            'Remove infected plants immediately',
            'Use virus-free transplants'
        ]
    },
    'Tomato mosaic virus': {
        'plant': 'Tomato',
        'scientific_name': 'ToMV',
        'severity': 'High',
        'description': 'Tomato mosaic virus causes mottled, distorted leaves and reduced fruit quality and yield.',
        'symptoms': [
            'Mottled light and dark green on leaves',
            'Distorted, fern-like leaves',
            'Stunted plant growth',
            'Mottled, uneven fruit ripening',
            'Reduced fruit size'
        ],
        'causes': [
            'Tomato Mosaic Virus',
            'Mechanical transmission via tools, hands',
            'Contaminated seeds',
            'Contact between plants'
        ],
        'treatment': [
            'No cure - remove infected plants',
            'Sanitize tools and hands',
            'Bag infected plants before removal',
            'Do not handle plants when wet'
        ],
        'prevention': [
            'Use disease-free seeds and transplants',
            'Plant resistant varieties',
            'Sanitize tools regularly',
            'Wash hands before handling plants',
            'Control weeds that serve as reservoirs'
        ]
    },
    'Tomato healthy': {
        'plant': 'Tomato',
        'scientific_name': 'N/A',
        'severity': 'None',
        'description': 'Healthy tomato plant with vibrant green leaves and vigorous growth.',
        'symptoms': [
            'Deep green leaves',
            'No spots or discoloration',
            'Healthy, upright growth',
            'Normal leaf shape'
        ],
        'causes': ['N/A - Healthy plant'],
        'treatment': ['No treatment needed'],
        'prevention': [
            'Proper spacing and staking',
            'Regular watering',
            'Balanced fertilization',
            'Disease monitoring',
            'Good garden hygiene'
        ]
    }
}

def get_disease_info(disease_name):
    """Get detailed information for a specific disease"""
    return DISEASE_DATABASE.get(disease_name, None)

def get_all_diseases():
    """Get list of all diseases"""
    return list(DISEASE_DATABASE.keys())

def get_diseases_by_plant(plant_name):
    """Get all diseases for a specific plant"""
    return {name: info for name, info in DISEASE_DATABASE.items() 
            if info['plant'].lower() == plant_name.lower()}

def search_diseases(query):
    """Search diseases by name or plant"""
    query = query.lower()
    results = {}
    for name, info in DISEASE_DATABASE.items():
        if (query in name.lower() or 
            query in info['plant'].lower() or
            query in info['description'].lower()):
            results[name] = info
    return results
