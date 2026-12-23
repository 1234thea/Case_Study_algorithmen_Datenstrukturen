# Case Study

- See instructions in the lecture notes

## Installation and Setup
- Create a virtual environment with `python -m venv .venv`
- Activate the virtual environment with `source .venv/bin/activate`	
- Install packages `pip install -r requirements.txt`

## Usage
- Run the program with `python -m streamlit run main.py`
- Updated in the code base take effect immediately as soon the change in the script is saved, no need to restart the server
- The user interface is available at http://localhost:8501
- Problems and print statements are shown in the terminal

## Architekturentscheidungen

### MaintenancePlan als eigene Klasse
Wartungsdaten liegen in einer eigenen Klasse mit eigener Tabelle. So bleibt `Device` schlank, und Änderungen an der Wartung betreffen die Geräteklasse kaum. Dafür brauchen wir zwar eine zusätzliche Tabelle und Abfrage, was bei unserer Datenmenge kaum auffällt, da die relativ gering ist. 

### IDs statt Objektreferenzen
Eine Reservierung speichert nur `device_id` und `user_id`, nicht die ganzen
Objekte. IDs lassen sich direkt in TinyDB speichern, und Änderungen an einem
Gerät müssen nicht in jeder Reservierung nachgezogen werden. Dafür müssen
wir zum Beispiel den Gerätenamen extra nachschlagen.

### Service-Klassen
Die Konfliktprüfung steht in `ReservationService`, die Berechnung von
Terminen und Kosten in `MaintenanceService`. So bleibt die Oberfläche frei
von Fachlogik, und wir können die Logik unabhängig von Streamlit testen.
Dafür haben wir mehr Dateien.

Allgemein haben wir uns entschieden lieber mehr seperate Klassen und Dateien zu erstellen. Auch wenn dies natürlich ein paar Nachteile hat, aber so war es für uns auch viel übescihtlicher. Vor allem aber für den anderen Partner etwas einfacher zu verstehen, auch wenn man zwischen den Dateien immer hin und her springen muss ist dies übersichtlicher als ewig langen code auf einmal zu verstehen.