import csv
from pathlib import Path
from datetime import datetime
from app.config.settings import EXPORTS_DIR
from app.models.prescription import Prescription

class ExportService:
    @staticmethod
    def export_prescription_text(prescription: Prescription) -> Path:
        """
        Exports prescription to a formatted text report in the exports folder.
        """
        filename = f"prescription_{prescription.patient_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        file_path = EXPORTS_DIR / filename

        content = f"""
================================================================================
                    APEX CARE CLINICAL PRESCRIPTION REPORT
================================================================================
Patient ID:        {prescription.patient_id}
Doctor Name:       {prescription.doctor_name or 'Dr. Nilesh Pandey'}
Date Issued:       {prescription.issue_date}
Expiration Date:   {prescription.exp_date}

--------------------------------------------------------------------------------
MEDICATION DETAILS
--------------------------------------------------------------------------------
Tablet Name:       {prescription.tablet_name}
Reference No:      {prescription.reference_no}
Dose:              {prescription.dose}
No. of Tablets:    {prescription.no_of_tablets}
Lot Number:        {prescription.lot_no}
Daily Dosage:      {prescription.daily_dose}

--------------------------------------------------------------------------------
CLINICAL & SAFETY NOTES
--------------------------------------------------------------------------------
Blood Pressure:    {prescription.blood_pressure}
Side Effects:      {prescription.side_effects}
Storage Advice:    {prescription.storage_advice}
Doctor Notes:      {prescription.notes or 'None'}
================================================================================
        """

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content.strip())

        return file_path

    @staticmethod
    def export_patients_csv(patients_list) -> Path:
        """
        Exports patient registry list to CSV file.
        """
        filename = f"patients_registry_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        file_path = EXPORTS_DIR / filename

        headers = ["Patient ID", "Name", "DOB", "Gender", "Phone", "Email", "Blood Group", "Address"]
        with open(file_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            for p in patients_list:
                writer.writerow([p.patient_id, p.name, p.dob, p.gender, p.phone, p.email, p.blood_group, p.address])

        return file_path
