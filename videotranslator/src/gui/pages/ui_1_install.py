import sys
from PySide6.QtWidgets import ( QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QCheckBox, QScrollArea )
from PySide6.QtCore import Qt

TEXTE= """ CONDITIONS D'UTILISATION

1. Objet du logiciel
Ce logiciel traduit la voix d'une vidéo d'une langue vers une autre, en
essayant de conserver le timbre de la voix d'origine. Tous les traitements
sont effectués sur votre ordinateur.

2. Voix et consentement
Vous ne pouvez cloner et traduire que votre propre voix, ou celle d'une
personne qui vous a donné son accord. Il est interdit d'utiliser le logiciel
pour imiter une personne sans son consentement, la faire passer pour quelqu'un
d'autre, tromper ou nuire à autrui.

3. Contenu des vidéos
Vous êtes responsable des vidéos que vous traitez. Vous confirmez avoir le
droit de les utiliser et de les modifier.

4. Qualité des résultats
Les traductions et les voix sont générées automatiquement. Elles peuvent
contenir des erreurs de transcription, de traduction ou de prononciation, et
la voix peut ne pas être identique à l'originale. Relisez les résultats avant
de les diffuser.

5. Usage non commercial
Certains modèles utilisés (XTTS-v2, NLLB-200) sont soumis à des licences qui
interdisent l'usage commercial. Ce logiciel est destiné à un usage personnel,
éducatif ou de recherche.

6. Données personnelles
Aucune donnée n'est envoyée sur Internet lors des traductions. Une connexion
n'est nécessaire que pour télécharger les modèles lors de l'installation.

7. Absence de garantie
Le logiciel est fourni « tel quel », sans garantie. L'auteur n'est pas
responsable des dommages liés à son utilisation.

8. Licences des composants
Ce logiciel utilise des composants open source (Whisper, NLLB, XTTS-v2,
ffmpeg, PySide6, etc.), chacun sous sa propre licence.

"""

class Fenetre_Primordiale(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TRANS EDIT-licencement ")            
        self.resize(520,420)

        # ici pour le widget du condition 
        contenu=QWidget()
        Lay_contenu=QVBoxLayout(contenu)

        self.condition=QLabel(TEXTE)
        self.condition.setWordWrap(True)

        self.case1=QCheckBox("accepter les termes et condition d' utlisation \n ainsi les avec les buts non commercial")
        self.buton=QPushButton("continuer")
        self.buton.hide()
        self.resultat=QLabel("")
        
        Lay_contenu.addWidget(self.condition)
        Lay_contenu.addWidget(self.case1)
        
        # zone scrollable qui contient le widget contenu
        zone=QScrollArea()
        zone.setWidgetResizable(True)
        zone.setWidget(contenu)
        
        principale=QVBoxLayout()
        
        self.case1.toggled.connect(self.afficher_continuer)
        
        secondaire=QHBoxLayout()
        principale.addWidget(zone)
        secondaire.addWidget(self.buton,alignment=Qt.AlignRight | Qt.AlignVCenter)
        principale.addWidget(self.resultat)

        principale.addLayout(secondaire)
        self.buton.clicked.connect(self.resultat_continuer)
        self.setLayout(principale)
        
    def resultat_continuer(self):
        self.resultat.setText("les condition sont accepter\n")

    def afficher_continuer(self,cochee):
        self.buton.setVisible(cochee)

#lancement des moteurs 
app=QApplication(sys.argv)
fenetre=Fenetre_Primordiale()
fenetre.show()
sys.exit(app.exec())

# fin du premier interface 

