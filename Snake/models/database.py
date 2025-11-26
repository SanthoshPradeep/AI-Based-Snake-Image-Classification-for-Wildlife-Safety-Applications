"""
Database models and initialization
"""
import sqlite3
import os

DATABASE = 'venom_snakes.db'

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with schema and sample data"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create snakes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS snakes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            scientific_name TEXT,
            venomous BOOLEAN NOT NULL,
            venom_impact TEXT,
            precautions TEXT,
            habitat TEXT,
            distribution TEXT,
            image_url TEXT
        )
    ''')
    
    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM snakes')
    if cursor.fetchone()[0] == 0:
        # Insert sample snake data
        sample_snakes = [
            ('King Cobra', 'Ophiophagus hannah', True, 
             'HIGH - Neurotoxic venom that affects the central nervous system. Can cause respiratory paralysis, blurred vision, dizziness, and death within 30 minutes if untreated. Average fatal dose: 7-9ml. Without treatment, mortality rate is 50-60%.',
             '1. Keep at least 3 meters distance (striking range). 2. Seek immediate medical attention. 3. Apply pressure immobilization bandage to affected limb. 4. Do NOT cut the wound or attempt to suck venom. 5. Keep victim calm and still. 6. Antivenom is available and should be administered ASAP.',
             'Dense highland forests, bamboo thickets, mangrove swamps', 'Southeast Asia, India, Southern China'),
            
            ('Rattlesnake', 'Crotalus spp.', True,
             'MODERATE TO HIGH - Hemotoxic venom causing severe tissue damage, bleeding disorders, and necrosis. Symptoms include intense pain, severe swelling, nausea, weakness, low blood pressure, and potentially fatal internal bleeding.',
             '1. Stay calm and keep the bitten area below heart level. 2. Remove jewelry and constrictive clothing. 3. Call emergency services immediately (911). 4. Do NOT apply a tourniquet, cut the wound, or apply ice. 5. Do NOT attempt to suck out venom. 6. Antivenom treatment is required for severe envenomations.',
             'Deserts, grasslands, rocky hillsides, forests', 'North, Central, and South America'),
            
            ('Black Mamba', 'Dendroaspis polylepis', True,
             'EXTREMELY HIGH - Fast-acting neurotoxic and cardiotoxic venom. Can kill an adult human in 20 minutes. Causes rapid onset of respiratory failure, paralysis, cardiovascular collapse, and death if untreated. Fatal dose: 10-15mg.',
             '1. IMMEDIATE medical attention is critical - every second counts. 2. Apply pressure immobilization bandage immediately. 3. Immobilize the affected limb with a splint. 4. Transport to hospital urgently. 5. Antivenom is essential and must be administered quickly. 6. Do NOT delay seeking treatment.',
             'Savannas, rocky areas, semi-arid regions', 'Sub-Saharan Africa (Eastern and Southern)'),
            
            ('Garter Snake', 'Thamnophis sirtalis', False,
             'NONE - Non-venomous to humans. May produce mild toxins in saliva that are harmless to humans and only effective on small prey.',
             '1. No special precautions needed for humans. 2. Can be handled safely, but wash hands after handling. 3. May bite if threatened but bite is harmless. 4. If bitten, simply clean the wound with soap and water.',
             'Gardens, fields, meadows, near streams and ponds', 'North America (US and Canada)'),
            
            ('Burmese Python', 'Python bivittatus', False,
             'NONE - Non-venomous. Kills prey by constriction, not venom. However, large specimens can deliver powerful bites.',
             '1. Handle with extreme care due to size (can grow over 5 meters). 2. Can bite if threatened - bites can be painful and may cause infection. 3. Large pythons should only be handled by experienced professionals. 4. Wash bite wounds thoroughly with soap and water.',
             'Tropical forests, grasslands, marshes', 'Southeast Asia, introduced to Florida, USA'),
            
            ('Russell\'s Viper', 'Daboia russelii', True,
             'HIGH - Highly hemotoxic venom causing severe bleeding, tissue necrosis, and organ damage. Can cause acute kidney failure, bleeding disorders, and death. Mortality rate: 2-3% without treatment.',
             '1. Seek immediate medical attention. 2. Keep the victim still and calm. 3. Apply pressure bandage but do NOT restrict blood flow completely. 4. Elevate affected limb slightly. 5. Antivenom is critical and widely available. 6. Monitor for signs of bleeding disorders.',
             'Grasslands, agricultural areas, forests', 'Indian subcontinent, Southeast Asia'),
            
            ('Copperhead', 'Agkistrodon contortrix', True,
             'MODERATE - Hemotoxic venom causing severe pain, swelling, and tissue damage. Rarely fatal to healthy adults but can be dangerous to children, elderly, or those with compromised health. Fatalities are uncommon with proper treatment.',
             '1. Seek medical attention promptly. 2. Keep bite area still and below heart level. 3. Remove constrictive items (rings, watches, tight clothing). 4. Monitor symptoms closely. 5. Antivenom may be recommended for severe cases. 6. Clean wound area but do NOT cut or apply ice.',
             'Forests, rocky areas, swamps, suburban areas', 'Eastern United States'),
            
            ('Eastern Coral Snake', 'Micrurus fulvius', True,
             'HIGH - Powerful neurotoxic venom affecting the nervous system. Can cause respiratory paralysis and death. Symptoms may be delayed 12 hours or more. Fatal dose: 4-5mg.',
             '1. Seek immediate medical attention even if symptoms seem mild. 2. Symptoms may be delayed - do not wait. 3. Apply pressure immobilization bandage. 4. Keep victim calm and still. 5. Antivenom is available but must be administered in hospital. 6. Do NOT delay treatment.',
             'Wooded areas, sandy areas, under debris', 'Southeastern United States'),
            
            ('Boa Constrictor', 'Boa constrictor', False,
             'NONE - Non-venomous. Kills prey by constriction. Large specimens can deliver painful bites and have strong muscles.',
             '1. Handle carefully due to size and strength (can grow 3-4 meters). 2. Can deliver painful bite if threatened but not dangerous. 3. Large boas should be handled by experienced keepers. 4. Clean any bite wounds with antiseptic. 5. Watch for signs of infection.',
             'Tropical rainforests, semi-arid regions', 'Central and South America'),
            
            ('Inland Taipan', 'Oxyuranus microlepidotus', True,
             'EXTREMELY HIGH - Most toxic snake venom known. Neurotoxic and myotoxic venom. Can kill an adult in 30-45 minutes. Fatal dose: Only 0.03mg/kg. However, this snake is very shy and bites are extremely rare.',
             '1. IMMEDIATE medical attention is absolutely critical. 2. Apply pressure immobilization immediately. 3. Do NOT delay - time is crucial. 4. Antivenom must be administered as soon as possible. 5. Keep victim completely still. 6. Transport to hospital immediately.',
             'Dry plains and grasslands', 'Central Australia')
        ]
        
        cursor.executemany('''
            INSERT INTO snakes (name, scientific_name, venomous, venom_impact, precautions, habitat, distribution)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', sample_snakes)
        
        conn.commit()
        print("✓ Database initialized with sample snake data")
    
    conn.close()

def get_snake_by_id(snake_id):
    """Get snake by ID"""
    conn = get_db_connection()
    snake = conn.execute('SELECT * FROM snakes WHERE id = ?', (snake_id,)).fetchone()
    conn.close()
    return dict(snake) if snake else None

def get_snake_by_name(name):
    """Get snake by name (partial match)"""
    conn = get_db_connection()
    snake = conn.execute(
        'SELECT * FROM snakes WHERE name LIKE ? LIMIT 1',
        (f'%{name}%',)
    ).fetchone()
    conn.close()
    return dict(snake) if snake else None

def get_all_snakes():
    """Get all snakes"""
    conn = get_db_connection()
    snakes = conn.execute('SELECT * FROM snakes ORDER BY name').fetchall()
    conn.close()
    return [dict(snake) for snake in snakes]


