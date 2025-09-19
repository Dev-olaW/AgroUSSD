import json  # Built-in Python module to work with JSON files
import os    # To check if a file exists

# File name where farmer data will be saved
FARMERS_FILE = 'farmers.json'

# Load farmers from the file (returns a list of dictionaries)
def load_farmers():
    if not os.path.exists(FARMERS_FILE): 
        return []
    with open(FARMERS_FILE, 'r') as f:
        return json.load(f)
    
# Save farmers to the file (takes a list of dictionaries)
def save_farmers(farmers):
    with open(FARMERS_FILE, 'w') as f:
        json.dump(farmers, f, indent=4)