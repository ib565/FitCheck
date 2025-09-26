# scripts/download_data.py
import requests
from pathlib import Path

# --- Configuration ---
# We define our target here. If we want to add more later, we just add to this list.
PDB_IDS = ["1HCK"] 
# Using pathlib is good practice; it makes paths work on Windows, Mac, and Linux.
DATA_DIR = Path("./data") 
# ---------------------

def download_pdb(pdb_id: str, output_dir: Path):
    """
    Downloads a PDB file from the RCSB database, the official source.
    
    A .pdb file is a text file that describes a 3D structure. For every atom,
    it has a line with its atom type, residue name, chain, and x, y, z coordinates.
    Think of it like a 3D model file (e.g., .obj), but for molecules.
    """
    url = f"https://files.rcsb.org/download/{pdb_id}.pdb"
    output_path = output_dir / f"{pdb_id}.pdb"
    
    # Don't re-download if we already have it.
    if output_path.exists():
        print(f"File {output_path} already exists. Skipping.")
        return

    print(f"Downloading {pdb_id} from {url}...")
    try:
        response = requests.get(url, timeout=30)
        # This will raise an error if the download fails (e.g., 404 Not Found).
        response.raise_for_status()  
    except requests.exceptions.RequestException as e:
        print(f"Error downloading {pdb_id}: {e}")
        return
    
    # Create the directory if it doesn't exist.
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(response.text)
    print(f"Saved to {output_path}")

if __name__ == "__main__":
    # We'll keep our downloaded, untouched data in a 'raw' folder.
    # This is a good data science practice. Never modify your raw data.
    raw_dir = DATA_DIR / "raw"
    for pdb_id in PDB_IDS:
        target_dir = raw_dir / pdb_id
        download_pdb(pdb_id, target_dir)