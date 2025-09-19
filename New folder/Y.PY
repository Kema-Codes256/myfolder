import json

class UniversityApplication:
    def __init__(self, name, post_a_level_institution=None, sponsorship=None, medical_comment=None):
        self.name = name
        self.post_a_level_institution = post_a_level_institution
        self.sponsorship = sponsorship
        self.medical_comment = medical_comment
        self.how_knew_about_university = None

    def set_how_knew_about_university(self, choice):
        valid_choices = [
            'A. Television Advert',
            'B. Radio Advert',
            'C. Newspaper',
            'D. Magazines',
            'E. Other'
        ]
        if choice in valid_choices:
            self.how_knew_about_university = choice
        else:
            print("❌ Invalid choice. Please choose from: ", valid_choices)

    def display_application_details(self):
        print("\n===== Application Details =====")
        print("Applicant Name: ", self.name)
        print("Post A-Level Institution: ", self.post_a_level_institution)
        print("Sponsorship: ", self.sponsorship)
        print("Medical Comment: ", self.medical_comment)
        print("How Knew About University: ", self.how_knew_about_university)

    def to_dict(self):
        """Convert the object into a dictionary for JSON saving"""
        return {
            "name": self.name,
            "post_a_level_institution": self.post_a_level_institution,
            "sponsorship": self.sponsorship,
            "medical_comment": self.medical_comment,
            "how_knew_about_university": self.how_knew_about_university
        }


# ---------- JSON Storage Functions ----------
def save_applications(applications, filename="applications.json"):
    data = [app.to_dict() for app in applications]
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)
    print(f"✅ Applications saved to {filename}")


def load_applications(filename="applications.json"):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        apps = []
        for item in data:
            app = UniversityApplication(
                item["name"],
                item["post_a_level_institution"],
                item["sponsorship"],
                item["medical_comment"]
            )
            app.how_knew_about_university = item["how_knew_about_university"]
            apps.append(app)
        print(f"📂 Loaded {len(apps)} applications from {filename}")
        return apps
    except FileNotFoundError:
        print("⚠️ No saved applications found.")
        return []


# ---------- Example Usage ----------
if __name__ == "__main__":
    # Load existing applications
    applications = load_applications()

    # Add a new applicant
    applicant1 = UniversityApplication("John Doe", "High School XYZ", "Government", "No issues")
    applicant1.set_how_knew_about_university("C. Newspaper")
    applications.append(applicant1)

    applicant2 = UniversityApplication("Jane Smith", "ABC College", "Private", "Asthma condition")
    applicant2.set_how_knew_about_university("A. Television Advert")
    applications.append(applicant2)

    # Display all applicants
    for app in applications:
        app.display_application_details()

    # Save all applicants to JSON
    save_applications(applications)
