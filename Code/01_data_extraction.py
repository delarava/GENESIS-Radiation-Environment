from pathlib import Path

# Locate the Python project folder
project_dir = Path(__file__).resolve().parents[1]

# Locate the Genesis Data folder
data_dir = project_dir / "Genesis Data"

# Check whether the data folder exists
print(data_dir.exists())

# List the available data files and folders
for file in data_dir.iterdir():
    print(file.name)