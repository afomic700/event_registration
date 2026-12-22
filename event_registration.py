# This is project for AI &ML class SAIL innovation lab 2026
import csv


# =========================
# ATTENDEE CLASS
# =========================
class Attendee:
    total_registered = 0

    def __init__(self, name, email, phone, ticket_type):
        self.name = name
        self.email = email
        self.phone = phone
        self.ticket_type = ticket_type

        Attendee.total_registered += 1

    def __str__(self):
        return f"{self.name} ({self.email}) - {self.ticket_type}"

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "ticket_type": self.ticket_type,
        }


# =========================
# SESSION CLASS
# =========================
class Session:
    def __init__(self, title, speaker, capacity):
        self.title = title
        self.speaker = speaker
        self.capacity = capacity
        self.attendees = []

    def __str__(self):
        return (
            f"{self.title} by {self.speaker} - "
            f"{len(self.attendees)}/{self.capacity} seats taken"
        )

    def is_full(self):
        return len(self.attendees) >= self.capacity

    def available_seats(self):
        return self.capacity - len(self.attendees)

    def add_attendee(self, attendee):

        if attendee.email in self.attendees:
            print("Attendee already signed up.")
            return False

        if self.is_full():
            print("Session is full.")
            return False

        self.attendees.append(attendee.email)
        print("Session signup successful.")
        return True

    def remove_attendee(self, email):

        if email in self.attendees:
            self.attendees.remove(email)
            return True

        return False


# =========================
# REGISTRATION FUNCTIONS
# =========================
def register_attendee(attendees):

    try:
        name = input("Enter name: ").strip()
        email = input("Enter email: ").strip().lower()
        phone = input("Enter phone: ").strip()
        ticket_type = input(
            "Enter ticket type (Regular/VIP): "
        ).strip().title()

        if email in attendees:
            print("Email already registered.")
            return

        attendee = Attendee(
            name,
            email,
            phone,
            ticket_type
        )

        attendees[email] = attendee

        print("Attendee registered successfully.")

    except Exception as e:
        print("Error:", e)


def sign_up_for_session(attendees, sessions):

    try:
        email = input(
            "Enter attendee email: "
        ).strip().lower()

        if email not in attendees:
            print("Attendee not found.")
            return

        print("\nAvailable Sessions")

        for title in sessions:
            print("-", title)

        session_title = input(
            "\nEnter session title: "
        ).strip()

        if session_title not in sessions:
            print("Session not found.")
            return

        sessions[session_title].add_attendee(
            attendees[email]
        )

    except Exception as e:
        print("Error:", e)


def search_attendee(attendees, query):

    results = []

    query = query.lower()

    for attendee in attendees.values():

        if (
            query in attendee.name.lower()
            or query in attendee.email.lower()
        ):
            results.append(attendee)

    return results


def find_attendee_sessions(sessions, email):

    registered_sessions = []

    for session in sessions.values():

        if email in session.attendees:
            registered_sessions.append(
                session.title
            )

    return registered_sessions


# =========================
# SAVE / LOAD
# =========================
def save_attendees(
    attendees,
    filename="attendees.csv"
):

    try:

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fieldnames = [
                "name",
                "email",
                "phone",
                "ticket_type"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            for attendee in attendees.values():
                writer.writerow(
                    attendee.to_dict()
                )

        print("Attendees saved successfully.")

    except Exception as e:
        print("Error saving attendees:", e)


def load_attendees(
    filename="attendees.csv"
):

    attendees = {}

    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:

                attendee = Attendee(
                    row["name"],
                    row["email"],
                    row["phone"],
                    row["ticket_type"]
                )

                attendees[
                    attendee.email
                ] = attendee

    except FileNotFoundError:
        print("No previous attendee file found.")

    return attendees


# =========================
# EVENT SUMMARY
# =========================
def event_summary(
    sessions,
    attendees
):

    print("\n===== EVENT SUMMARY =====")

    for session in sessions.values():

        full_tag = ""

        if session.is_full():
            full_tag = " [FULL]"

        print(
            f"{session.title}"
        )
        print(
            f"Speaker: {session.speaker}"
        )
        print(
            f"Enrolment: "
            f"{len(session.attendees)}"
            f"/{session.capacity}"
            f"{full_tag}"
        )
        print("-" * 30)

    total_signups = sum(
        len(session.attendees)
        for session in sessions.values()
    )

    vip_count = sum(
        1
        for attendee in attendees.values()
        if attendee.ticket_type.lower() == "vip"
    )

    print(
        f"Total Registered Attendees: "
        f"{len(attendees)}"
    )

    print(
        f"Total Session Signups: "
        f"{total_signups}"
    )

    print(
        f"VIP Attendees: "
        f"{vip_count}"
    )


# =========================
# MAIN PROGRAM
# =========================

attendees = load_attendees()

sessions = {

    "Intro to AI": Session(
        "Intro to AI",
        "Mr . Bello",
        30
    ),

    "Python for Data Science": Session(
        "Python for Data Science",
        "Chioma Okeke",
        25
    ),

    "Cloud Computing": Session(
        "Cloud Computing",
        "Tolu Adeyemi",
        20
    )
}

while True:

    print("\n===== LAGOS TECH WEEK =====")

    print("1. Register Attendee")
    print("2. Sign Up for Session")
    print("3. Search Attendee")
    print("4. Event Summary")
    print("5. Save & Exit")

    try:

        choice = input(
            "Choose an option: "
        ).strip()

        if choice == "1":

            register_attendee(
                attendees
            )

        elif choice == "2":

            sign_up_for_session(
                attendees,
                sessions
            )

        elif choice == "3":

            query = input(
                "Enter name or email: "
            )

            results = search_attendee(
                attendees,
                query
            )

            if results:

                print(
                    "\nMatching Attendees:"
                )

                for attendee in results:

                    print(attendee)

                    registered = (
                        find_attendee_sessions(
                            sessions,
                            attendee.email
                        )
                    )

                    print(
                        "Sessions:",
                        registered
                    )

            else:
                print(
                    "No matching attendees found."
                )

        elif choice == "4":

            event_summary(
                sessions,
                attendees
            )

        elif choice == "5":

            save_attendees(
                attendees
            )

            print(
                "Goodbye!"
            )

            break

        else:

            print(
                "Invalid option."
            )

    except Exception as e:

        print(
            "Something went wrong:",
            e
        )