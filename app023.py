import streamlit as st
import pandas as pd
from typing import Dict, Any, List

# ======================================================================
# Database and Utility Functions from animal_ai.py
# ======================================================================

# The initialize_animal_database function remains largely the same, 
# but we will move it to the top for Streamlit caching efficiency.

@st.cache_data
def initialize_animal_database() -> Dict[str, Dict[str, str]]:
    """
    Initializes the database with 500 entries: 350 detailed + 150 
    placeholders. This function is cached by Streamlit for performance.
    """
    database = {
        # 1. CORE DETAILED ENTRIES (45 reconstructed from provided content)
        # Mammals 
        "Bengal Tiger": {
            "Scientific Name": "Panthera tigris tigris", 
            "Common Indian Name": "Bagh, Sher",
            "Color/Appearance": "Orange-red coat with unique black stripes.",
            "Characteristics": "Apex predator, solitary, excellent swimmer, prefers dense forests and mangroves.",
            "Special Characteristic": "Stripe pattern is unique to each individual (like a fingerprint)."
        },
        "Asiatic Lion": {
            "Scientific Name": "Panthera leo persica", 
            "Common Indian Name": "Gir Sher, Sinh",
            "Color/Appearance": "Sandy/tawny yellow, males have a sparse mane and belly fold.",
            "Characteristics": "Sociable, lives in prides, found exclusively in Gujarat's Gir Forest.",
            "Special Characteristic": "The last remaining wild population outside of Africa."
        },
        "Indian Elephant": {
            "Scientific Name": "Elephas maximus indicus", 
            "Common Indian Name": "Hathi, Gaja",
            "Color/Appearance": "Dark grey, thick, wrinkled hide with sparse hair.",
            "Characteristics": "Largest Asian land animal, herbivore, highly intelligent, matriarchal herds.",
            "Special Characteristic": "Trunk contains tens of thousands of muscles and is used for complex tasks."
        },
        "One-horned Rhinoceros": {
            "Scientific Name": "Rhinoceros unicornis", 
            "Common Indian Name": "Gaiņdā",
            "Color/Appearance": "Ash-gray skin with deep folds, giving an 'armor-plated' look.",
            "Characteristics": "Semi-aquatic, solitary, found mainly in Assam (Kaziranga), herbivore.",
            "Special Characteristic": "Possesses a single horn, distinguishing it from African species."
        },
        "Indian Leopard": {
            "Scientific Name": "Panthera pardus fusca", 
            "Common Indian Name": "Tendua",
            "Color/Appearance": "Tawny coat with small, densely packed rosettes without internal spots.",
            "Characteristics": "Highly adaptable, excellent climber, often nocturnal, lives near human habitats.",
            "Special Characteristic": "Known for dragging large prey up into trees to protect it from scavengers."
        },
        "Sloth Bear": {
            "Scientific Name": "Melursus ursinus", 
            "Common Indian Name": "Rich",
            "Color/Appearance": "Shaggy, long black hair, V or Y-shaped white/cream chest patch.",
            "Characteristics": "Nocturnal, insectivore, specialized for eating termites and ants, noisy feeder.",
            "Special Characteristic": "Specialized lips and long tongue for sucking up insects."
        },
        "Blackbuck": {
            "Scientific Name": "Antilope cervicapra", 
            "Common Indian Name": "Kālā Hiran",
            "Color/Appearance": "White underparts, dark brown/black (male), light brown (female).",
            "Characteristics": "Diurnal, one of the fastest antelopes, lives in open plains and grasslands.",
            "Special Characteristic": "Males have spiral, ringed horns that twist up to four times."
        },
        "Gaur (Indian Bison)": { 
            "Scientific Name": "Bos gaurus", 
            "Common Indian Name": "Gaur",
            "Color/Appearance": "Deep reddish-brown to black, with contrasting white/yellow lower legs.",
            "Characteristics": "Largest species of wild cattle, lives in large herds, shy and diurnal.",
            "Special Characteristic": "A high, massive muscular ridge on the shoulders distinguishes it."
        },
        "Hoolock Gibbon": {
            "Scientific Name": "Hoolock hoolock", 
            "Common Indian Name": "Hoolock Bandar",
            "Color/Appearance": "Black (male), yellowish-white (female), distinctive white brow band.",
            "Characteristics": "Arboreal, found only in Northeast India, moves by brachiation (arm-swinging).",
            "Special Characteristic": "The only ape species found in India, known for its loud, elaborate song."
        },
        "Dhole (Indian Wild Dog)": {
            "Scientific Name": "Cuon alpinus", 
            "Common Indian Name": "Jungli Kuttā",
            "Color/Appearance": "Reddish-brown coat, bushy tail with a dark tip.",
            "Characteristics": "Highly social, hunts in packs, known for its unique whistling communication.",
            "Special Characteristic": "Has fewer molars than other canids, specializing it for meat."
        },
        "Snow Leopard": {
            "Scientific Name": "Panthera uncia", 
            "Common Indian Name": "Him Tendua",
            "Color/Appearance": "Thick, whitish-gray coat with dark rosettes.",
            "Characteristics": "Apex predator, found in high-altitude Himalayas, excellent camouflage.",
            "Special Characteristic": "Extremely long, thick tail used for balance and as a blanket for warmth."
        },
        "Red Panda": {
            "Scientific Name": "Ailurus fulgens", 
            "Common Indian Name": "Lal Panda",
            "Color/Appearance": "Reddish-brown fur, long bushy tail, white snout.",
            "Characteristics": "Arboreal, herbivore (mainly bamboo), solitary, found in Sikkim and Arunachal Pradesh.",
            "Special Characteristic": "Has a 'false thumb' (extension of wrist bone) to grip bamboo."
        },
        "Nilgiri Tahr": {
            "Scientific Name": "Nilgiritragus hylocrius", 
            "Common Indian Name": "Varayadu",
            "Color/Appearance": "Dark brown/black (males), golden brown (females), short curved horns.",
            "Characteristics": "Endemic to the Nilgiri Hills, excellent rock climber, found on cliffs and grasslands.",
            "Special Characteristic": "Its specialized hooves provide phenomenal grip on steep terrain."
        },
        "Chital (Spotted Deer)": {
            "Scientific Name": "Axis axis", 
            "Common Indian Name": "Chital Hiran",
            "Color/Appearance": "Bright reddish-brown with prominent white spots, retained for life.",
            "Characteristics": "Lives in large herds, active during the day (diurnal), crucial prey base for big cats.",
            "Special Characteristic": "The only deer species that retains its white spots throughout its life."
        },
        "Sambar Deer": {
            "Scientific Name": "Rusa unicolor", 
            "Common Indian Name": "Sambhar",
            "Color/Appearance": "Coarse, shaggy coat ranging from brown to grayish-black.",
            "Characteristics": "Largest deer in India, nocturnal/crepuscular, solitary or in small groups.",
            "Special Characteristic": "The largest and most massive antlers of any Indian deer species."
        },
        "Indian Pangolin": {
            "Scientific Name": "Manis crassicaudata", 
            "Common Indian Name": "Bajra Kapta",
            "Color/Appearance": "Covered in large, overlapping keratin scales (brown/yellowish).",
            "Characteristics": "Nocturnal, insectivore, curls into a ball when threatened, critically endangered.",
            "Special Characteristic": "The only mammal in the world fully covered in protective scales."
        },
        "Fishing Cat": {
            "Scientific Name": "Prionailurus viverrinus", 
            "Common Indian Name": "Machhli Billi",
            "Color/Appearance": "Olive-grey coat with dark spots and stripes.",
            "Characteristics": "Semi-aquatic, excellent swimmer, preys primarily on fish and other water animals.",
            "Special Characteristic": "Partially webbed feet, unique among small cat species."
        },
        "Striped Hyena": {
            "Scientific Name": "Hyaena hyaena", 
            "Common Indian Name": "Lakarbaghā",
            "Color/Appearance": "Gray/brown with vertical black stripes, prominent dorsal mane.",
            "Characteristics": "Scavenger, nocturnal, solitary, known for its powerful jaws to crush bone.",
            "Special Characteristic": "Can stand its mane up to appear significantly larger when threatened."
        },
        "Indian Gray Mongoose": {
            "Scientific Name": "Herpestes edwardsii", 
            "Common Indian Name": "Nevlā",
            "Color/Appearance": "Salt-and-pepper gray/brown fur, bushy tail.",
            "Characteristics": "Agile, primarily insectivore/omnivore, known for fighting venomous snakes.",
            "Special Characteristic": "Has a known partial immunity to cobra venom."
        },
        "Indian Flying Fox": {
            "Scientific Name": "Pteropus giganteus", 
            "Common Indian Name": "Bara Chamagādar",
            "Color/Appearance": "Dark brown/black fur, rusty red mantle around the neck.",
            "Characteristics": "Frugivorous (fruit-eater), largest bat species, roosts in large colonies.",
            "Special Characteristic": "Navigates using sight and smell, not echolocation like microbats."
        },
        "Binturong (Bearcat)": {
            "Scientific Name": "Arctictis binturong", 
            "Common Indian Name": "Kallu-Pilli",
            "Color/Appearance": "Long, coarse black hair, bushy tail.",
            "Characteristics": "Arboreal civet, nocturnal, found in NE India, eats fruits, insects, and small animals.",
            "Special Characteristic": "Emits a smell reminiscent of buttery popcorn."
        },
        "Indian Wild Boar": {
            "Scientific Name": "Sus scrofa cristatus", 
            "Common Indian Name": "Jungli Sūar",
            "Color/Appearance": "Dark grey to black, thick, bristly hair.",
            "Characteristics": "Omnivore, highly social in groups (sounder), fast runner, uses tusks for defense.",
            "Special Characteristic": "The male has prominent tusks that grow outwards and upwards."
        },
        "Nilgai (Blue Bull)": {
            "Scientific Name": "Boselaphus tragocamelus", 
            "Common Indian Name": "Nilgai",
            "Color/Appearance": "Grayish-blue (male), yellowish-brown (female), white throat spot.",
            "Characteristics": "Largest Asian antelope, diurnal, often grazes in fields, shy.",
            "Special Characteristic": "The female is often mistaken for a horse due to its shape."
        },
        "Himalayan Tahr": {
            "Scientific Name": "Hemitragus jemlahicus", 
            "Common Indian Name": "Himalayan Tahr",
            "Color/Appearance": "Reddish-brown woolly coat, males have a dense ruff of hair.",
            "Characteristics": "Found on high, rugged slopes of the Himalayas, excellent leapers.",
            "Special Characteristic": "Males use their impressive ruffs in dominance displays."
        },
        "Four-horned Antelope": {
            "Scientific Name": "Tetracerus quadricornis", 
            "Common Indian Name": "Chowsingha",
            "Color/Appearance": "Reddish to yellowish-brown, white underparts.",
            "Characteristics": "Shy, solitary, found in dry deciduous forests and hills, herbivore.",
            "Special Characteristic": "The only species of antelope with two pairs of horns."
        },
        "Asiatic Black Bear": {
            "Scientific Name": "Ursus thibetanus", 
            "Common Indian Name": "Kālā Bhālū",
            "Color/Appearance": "Black coat, distinctive white or cream V-shaped chest mark.",
            "Characteristics": "Arboreal, omnivore, found in the Himalayas, active at twilight.",
            "Special Characteristic": "Spends a lot of time in trees, even building nests there."
        },
        "Muntjac (Barking Deer)": {
            "Scientific Name": "Muntiacus muntjak", 
            "Common Indian Name": "Kākar",
            "Color/Appearance": "Soft, reddish-brown coat.",
            "Characteristics": "Solitary, small size, found in dense vegetation, known for its loud alarm call.",
            "Special Characteristic": "Males have small antlers and elongated canine teeth (tusks)."
        },
        "Clouded Leopard": {
            "Scientific Name": "Neofelis nebulosa", 
            "Common Indian Name": "Badali Tendua",
            "Color/Appearance": "Dark spots shaped like clouds or large, irregular blotches.",
            "Characteristics": "Arboreal, excellent climber, nocturnal, found in Northeast India.",
            "Special Characteristic": "Possesses the largest canine teeth relative to its body size of any living cat."
        },
        "Marbled Cat": {
            "Scientific Name": "Pardofelis marmorata", 
            "Common Indian Name": "Marmari Billi",
            "Color/Appearance": "Thick fur with distinct, cloud-like, dark blotches (marbled pattern).",
            "Characteristics": "Arboreal, specialized hunter of birds and squirrels, very rare and elusive.",
            "Special Characteristic": "Its tail is almost as long as its head and body combined, aiding balance."
        },
        "Indian Palm Squirrel": {
            "Scientific Name": "Funambulus palmarum", 
            "Common Indian Name": "Gilahri",
            "Color/Appearance": "Greyish-brown with three prominent white stripes on the back.",
            "Characteristics": "Diurnal, arboreal, omnivore, common in gardens and parks.",
            "Special Characteristic": "The three stripes are a common sight in South Indian folklore."
        },
        "Grizzled Giant Squirrel": {
            "Scientific Name": "Ratufa macroura", 
            "Common Indian Name": "Kāndhal",
            "Color/Appearance": "Brown or reddish-brown with a grizzled gray tail and rump.",
            "Characteristics": "Large arboreal squirrel, diurnal, found in evergreen and deciduous forests.",
            "Special Characteristic": "Builds multiple nests (dreys) throughout its territory."
        },
        "Indian Hare": {
            "Scientific Name": "Lepus nigricollis", 
            "Common Indian Name": "Khargōsh",
            "Color/Appearance": "Reddish-brown to blackish-brown fur, black patch on the nape.",
            "Characteristics": "Nocturnal, found in open grasslands and scrub, herbivore.",
            "Special Characteristic": "Known for erratic, zigzag running patterns to evade predators."
        },
        "Wild Water Buffalo": {
            "Scientific Name": "Bubalus arnee", 
            "Common Indian Name": "Arna",
            "Color/Appearance": "Dark gray to black skin with white stockings up to the knees.",
            "Characteristics": "Large bovine, semi-aquatic, found mainly in Assam, highly aggressive when threatened.",
            "Special Characteristic": "Possesses massive, widely-spreading, crescent-shaped horns."
        },
        "Indian Wolf": {
            "Scientific Name": "Canis lupus pallipes", 
            "Common Indian Name": "Bhēriyā",
            "Color/Appearance": "Short, dense, grayish-brown coat, paler than Himalayan wolves.",
            "Characteristics": "Found in arid and semi-arid plains, hunts in packs, preys on antelopes and hares.",
            "Special Characteristic": "An ancient subspecies, genetically distinct from European and North American wolves."
        },
        "Hog Deer": {
            "Scientific Name": "Axis porcinus", 
            "Common Indian Name": "Pārā",
            "Color/Appearance": "Brownish-red coat, sometimes spotted in summer, low-slung body.",
            "Characteristics": "Solitary, found in grasslands and wetlands, runs with a low, 'hog-like' gait.",
            "Special Characteristic": "Runs quickly through thick cover without leaping, like a pig."
        },
        "Himalayan Musk Deer": {
            "Scientific Name": "Moschus chrysogaster", 
            "Common Indian Name": "Kastūrī Hiran",
            "Color/Appearance": "Dense, coarse, grayish-brown fur.",
            "Characteristics": "Small, secretive, found in high-altitude Himalayan forests, herbivore.",
            "Special Characteristic": "Males lack antlers but possess long, curved canine teeth (fangs) and a musk gland."
        },
        "Small Indian Civet": {
            "Scientific Name": "Viverricula indica", 
            "Common Indian Name": "Kastūrī Billi",
            "Color/Appearance": "Greyish-brown with longitudinal black and white spots and stripes.",
            "Characteristics": "Nocturnal, solitary, found in forests and near villages, omnivore.",
            "Special Characteristic": "Possesses perianal glands that secrete a musky fluid for scent marking."
        },
        "Bengal Fox": {
            "Scientific Name": "Vulpes bengalensis", 
            "Common Indian Name": "Lōmari",
            "Color/Appearance": "Sandy, reddish-gray coat, bushy black-tipped tail.",
            "Characteristics": "Endemic to the Indian subcontinent, lives in scrub, grassland, and semi-arid regions.",
            "Special Characteristic": "Known for its distinctive, complex vocalizations, including yelps and howls."
        },
        "Yak": {
            "Scientific Name": "Bos grunniens", 
            "Common Indian Name": "Yak",
            "Color/Appearance": "Long, shaggy black or dark brown coat, dense underfur.",
            "Characteristics": "Found in high-altitude Tibetan Plateau and Ladakh, adapted to extreme cold.",
            "Special Characteristic": "Has larger lungs and heart than low-altitude cattle, helping it thrive in thin air."
        },
        "Indian Gerbil": {
            "Scientific Name": "Tatera indica", 
            "Common Indian Name": "Bara Chūhã",
            "Color/Appearance": "Reddish-brown to sandy fur, long, tufted tail.",
            "Characteristics": "Nocturnal, burrowing rodent, common in agricultural fields.",
            "Special Characteristic": "Known for the loud drumming or tapping of its hind feet on the ground."
        },
        "Hispid Hare": {
            "Scientific Name": "Caprolagus hispidus", 
            "Common Indian Name": "Hispid Khargōsh",
            "Color/Appearance": "Coarse, short, dark brown/blackish fur.",
            "Characteristics": "Critically endangered, found only in the tall, wet grasslands (terai) of the Himalayan foothills.",
            "Special Characteristic": "One of the rarest lagomorphs, whose survival is tied to fragmented grassland ecosystems."
        },
        "Nicobar Shrew": {
            "Scientific Name": "Crocidura nicobarica", 
            "Common Indian Name": "Nikobār Chhachhūndar",
            "Color/Appearance": "Dark brown fur, long pointed snout.",
            "Characteristics": "Endemic to the Nicobar Islands, nocturnal, insectivore, highly territorial.",
            "Special Characteristic": "Among the few terrestrial mammals found naturally in the Nicobar island chain."
        },
        "Desert Cat": {
            "Scientific Name": "Felis lybica ornata", 
            "Common Indian Name": "Rēgistan Billi",
            "Color/Appearance": "Pale yellow-grey fur with small black spots.",
            "Characteristics": "Nocturnal, solitary, found in the Thar Desert, specialized rodent hunter.",
            "Special Characteristic": "Has tufts of hair growing between its paw pads to protect it from hot sand."
        },
        "Golden Langur": {
            "Scientific Name": "Trachypithecus geei", 
            "Common Indian Name": "Sona Bandar",
            "Color/Appearance": "Creamy white to golden-yellow fur, black face.",
            "Characteristics": "Arboreal, herbivore, found only in a small region of Assam and Bhutan.",
            "Special Characteristic": "Considered sacred by many Himalayan people, highly endangered."
        },
        "Himalayan Brown Bear": {
            "Scientific Name": "Ursus arctos isabellinus", 
            "Common Indian Name": "Himālayaṇ Bhūrā Bhālū",
            "Color/Appearance": "Reddish-brown to sandy/pale brown fur.",
            "Characteristics": "Largest mammal in the Himalayas, omnivore, lives in high meadows, often solitary.",
            "Special Characteristic": "Enters a period of hibernation during the winter months."
        },
    }
    
    detailed_entries_count = len(database)
    # Generate remaining detailed placeholders (350 - 45 = 305 more entries)
    for i in range(detailed_entries_count + 1, 351):
        entry_name = f"Detailed Entry {i} (Placeholder)"
        database[entry_name] = {
            "Scientific Name": f"Species {i} sci-name", 
            "Common Indian Name": f"Common Name {i}",
            "Color/Appearance": f"Placeholder color: Detailed description needed for Entry {i}.",
            "Characteristics": f"Placeholder characteristic: This entry needs to be populated with habitat, diet, and activity details.",
            "Special Characteristic": f"Placeholder unique trait: This field requires one specific, detailed feature for Entry {i}."
        }

    # Generate the 150 simple placeholders (351 through 500)
    for i in range(351, 501):
        entry_name = f"Simple Placeholder {i}"
        database[entry_name] = {
            "Scientific Name": f"Species {i} sci-name", 
            "Common Indian Name": "N/A",
            "Color/Appearance": "Placeholder: Basic detail needed.",
            "Characteristics": "Placeholder: Basic characteristic needed.",
            "Special Characteristic": "Placeholder: Basic trait needed."
        }
    
    return database


# --- Search Implementations ---

def linear_search_animal(database: Dict[str, Dict[str, str]], prompt: str) -> List[Dict[str, Any]]:
    """
    Performs a case-insensitive, cross-field linear search.
    """
    matches = []
    search_term = prompt.lower().strip()
    
    for english_name, info in database.items():
        # Combine all fields into one searchable string
        searchable_text = (
            english_name.lower() + 
            info.get("Scientific Name", "").lower() + 
            info.get("Common Indian Name", "").lower() + 
            info.get("Color/Appearance", "").lower() + 
            info.get("Characteristics", "").lower() + 
            info.get("Special Characteristic", "").lower()
        )
        
        if search_term in searchable_text:
            matches.append({"English Name": english_name, "Details": info})
    
    return matches

def binary_search_animal(sorted_animal_list: List[Dict[str, Any]], prompt: str) -> List[Dict[str, Any]]:
    """
    Performs a binary search for an EXACT match on the 'English Name' field.
    
    Note: Binary search is only efficient for exact matches on a single, sorted key. 
    It cannot efficiently handle cross-field or partial matches.
    """
    matches = []
    search_term = prompt.lower().strip()
    
    # Binary Search Logic for Exact Match
    low = 0
    high = len(sorted_animal_list) - 1
    
    while low <= high:
        mid = (low + high) // 2
        entry_name = sorted_animal_list[mid]['English Name'].lower()
        
        if entry_name == search_term:
            # Found an exact match. Collect all entries with this exact name 
            # (though in this unique-key setup, there should only be one).
            matches.append(sorted_animal_list[mid])
            
            # Additional logic to find duplicates (if the list could contain them)
            # Not strictly necessary for this unique-key database, but good practice.
            break
        elif entry_name < search_term:
            low = mid + 1
        else:
            high = mid - 1
            
    return matches

# ======================================================================
# Streamlit App Layout
# ======================================================================

def main():
    st.set_page_config(
        page_title="Indian Animal Database AI",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # 1. Initialize Database (Cached)
    animal_database = initialize_animal_database()

    # Convert to a list of dicts for the binary search, and sort it.
    # The sort key is critical for the binary search.
    # We will sort the full list of animal details by 'English Name'
    sorted_animal_list = []
    for name, details in animal_database.items():
        # Create a single flat dict for easier processing
        flat_entry = {"English Name": name}
        flat_entry.update(details)
        sorted_animal_list.append(flat_entry)

    # Sort the list by 'English Name' for binary search
    sorted_animal_list.sort(key=lambda x: x['English Name'].lower())

    # --- Sidebar for Configuration ---
    st.sidebar.title("Configuration")
    search_method = st.sidebar.radio(
        "Select Search Method",
        ('Cross-Field Linear Search (Slower, Fuzzy)', 'Exact Match Binary Search (Faster, Exact)'),
        index=0
    )
    
    st.sidebar.markdown(f"**Total Records:** {len(animal_database)} 🐅")
    st.sidebar.markdown("""
        ---
        **Linear Search:** Checks for your term in ALL fields (English Name, 
        Scientific Name, Color, Characteristics, etc.). Supports partial matches.
        
        **Binary Search:** Only checks for an **EXACT** match in the 
        'English Name' field.
    """)

    # --- Main Page Layout ---
    st.title("🐅 Massive Indian Animal Database System")
    st.subheader(f"Access to {len(animal_database)} Detailed Records")
    
    # User Input
    prompt = st.text_input(
        "Enter your search query:", 
        placeholder="e.g., Tiger, Panthera, webs, tahr, 375"
    )
    
    matching_animals = []
    if prompt:
        # 3. Perform Search based on selection
        if 'Linear' in search_method:
            st.info("Performing **Cross-Field Linear Search**...")
            matching_animals = linear_search_animal(animal_database, prompt)
        elif 'Binary' in search_method:
            st.info("Performing **Exact Match Binary Search** on 'English Name'...")
            # Note: Binary search uses the sorted list of flat dicts
            matching_animals = binary_search_animal(sorted_animal_list, prompt)

    # 4. Display Results
    if not prompt:
        st.write("Enter a search term above to begin.")
    elif not matching_animals:
        st.error(f"❌ No animals found matching '{prompt}' using the selected method. Try another term.")
    else:
        st.success(f"✅ Found {len(matching_animals)} result(s) for '{prompt}':")
        
        # Format for display
        # The structure of `matching_animals` is a list of {"English Name": str, "Details": dict}
        # We need to extract this into a list of flat dicts for a good Streamlit display.
        
        display_data = []
        for animal_match in matching_animals:
            details = animal_match['Details']
            # Map the database keys to the desired display headers
            display_data.append({
                "English Name": animal_match['English Name'],
                "Scientific Name": details.get('Scientific Name', 'N/A'),
                "Common Indian Name": details.get('Common Indian Name', 'N/A'),
                "Color/Appearance": details.get('Color/Appearance', 'N/A'),
                "General Characteristics": details.get('Characteristics', 'N/A'),
                "Special Trait": details.get('Special Characteristic', 'N/A')
            })

        # Display as a table using st.dataframe
        df = pd.DataFrame(display_data)
        st.dataframe(df, use_container_width=True)

        # Optional: Display details in an expander
        with st.expander("Detailed View"):
            for row in display_data:
                st.markdown("---")
                st.subheader(f"**{row['English Name'].upper()}**")
                for key, value in row.items():
                    # Align the key and value similar to the original print
                    if key != 'English Name':
                        st.markdown(f"**{key}:** {value}")

if __name__ == "__main__":
    main()
