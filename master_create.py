import pandas as pd
import os

# Folder path
DATA_DIR = r"C:\Users\visl2441\workspace\fastapi_assignment\master"
os.makedirs(DATA_DIR, exist_ok=True)

# Master data (2 columns only)
master_df = pd.DataFrame([
    ("I-50PX3CEPRPCP", "Polycab 50 SQMM X 3 CORE EPR PCP RUBBER CABLE"),
    ("I-95PX4CAYFYFRLS", "Polycab 95 SQMM X 4 CORE STR STANDARD STRANDED"),
    ("I-4PX4CEPRPCP", "Polycab 4 SQMM X 4 CORE EPR PCP RUBBER CABLE"),
    ("I-40S4IE21LE73PTC", "Siemens Motor 40 HP 30 kW 4 Pole 1500 RPM"),
    ("I-2S2IE21LE7380V60HZ", "Siemens Motor 2 HP 1.5 kW 2 Pole 3000 RPM"),
    ("I-AS90P1846HSB3", "Bonfiglioli AS Gearbox 50 HP 37 kW Inline Helical"),
    ("I-5SL61637RC", "Siemens MCB 63 Amp 1P Single Pole 7.5kA"),
    ("I-5SL61326RC", "Siemens MCB 32 Amp 1P Single Pole 7.5kA"),
    ("I-5SL71107RC", "Siemens MCB 10 Amp 1P Single Pole 15kA"),
    ("I-1SYS274012R0504", "ABB MCB 63 Amp 4P Four Pole 10kA")
], columns=["item_code", "description"])

# Save as Excel
excel_path = os.path.join(DATA_DIR, "master_items.xlsx")
master_df.to_excel(excel_path, index=False)

print(f"Master file created at: {excel_path}")