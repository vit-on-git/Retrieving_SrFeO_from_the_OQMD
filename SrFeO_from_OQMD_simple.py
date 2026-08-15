import qmpy_rester as qr

with qr.QMPYRester() as q:
    # Pull data from OQMD API
    response = q.get_oqmd_phases(element_set="Sr,Fe,O")
    
    # Extract the actual list of entries from the "data" key
    phase_list = response.get("data", [])

    # Correctly loop through each dictionary entry
    for entry in phase_list:
        composition = entry.get("composition")
        
        # Double-check that composition exists and contains our elements
        if composition and "Sr" in composition and "Fe" in composition and "O" in composition:
            print(
                f"Name: {entry.get('name')}, "
                f"Space Group: {entry.get('spacegroup')}, "
                f"Prototype: {entry.get('prototype')}"
            )

