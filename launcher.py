import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QProgressBar,
    QFrame,
    QSizePolicy
)


class Launcher(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pulse Launcher")
        self.setFixedSize(1000, 620)
        self.setStyleSheet("""
        QWidget{
            background:#101114;
            color:white;
            font-family:Segoe UI;
        }

        #panel{
            background:#17191f;
            border-radius:18px;
        }

        QLineEdit,QComboBox{
            background:#23262d;
            border:none;
            border-radius:10px;
            padding:8px;
            color:white;
            font-size:14px;
        }

        QPushButton{
            background:#5865F2;
            border:none;
            border-radius:12px;
            color:white;
            font-size:16px;
            font-weight:bold;
            padding:12px;
        }

        QPushButton:hover{
            background:#6d78ff;
        }

        QProgressBar{
            background:#20242b;
            border:none;
            border-radius:8px;
            text-align:center;
        }

        QProgressBar::chunk{
            background:#5865F2;
            border-radius:8px;
        }
        """)

        self.build_ui()

    def build_ui(self):

        root = QHBoxLayout(self)

        ########################
        # LEFT MENU
        ########################

        left = QFrame()
        left.setObjectName("panel")
        left.setFixedWidth(220)

        leftLayout = QVBoxLayout(left)

        title = QLabel("PULSE")
        title.setFont(QFont("Segoe UI",20,QFont.Weight.Bold))

        home = QPushButton("🏠 Home")
        mods = QPushButton("📦 Mods")
        settings = QPushButton("⚙ Settings")
        logs = QPushButton("📜 Logs")

        leftLayout.addWidget(title)
        leftLayout.addSpacing(30)

        leftLayout.addWidget(home)
        leftLayout.addWidget(mods)
        leftLayout.addWidget(settings)
        leftLayout.addWidget(logs)

        leftLayout.addStretch()

        ########################
        # RIGHT
        ########################

        right = QFrame()
        right.setObjectName("panel")

        rightLayout = QVBoxLayout(right)

        logo = QLabel("Minecraft Launcher")
        logo.setFont(QFont("Segoe UI",22,QFont.Weight.Bold))

        nickname = QLabel("Nickname")
        self.nick = QLineEdit()
        self.nick.setPlaceholderText("Player")

        version = QLabel("Version")
        self.versionBox = QComboBox()
        self.versionBox.addItems([
            "Fabric 1.21.5",
            "Vanilla 1.21.5",
            "Forge 1.21.5"
        ])

        ram = QLabel("RAM")

        self.ramBox = QComboBox()
        self.ramBox.addItems([
            "2048 MB",
            "4096 MB",
            "6144 MB",
            "8192 MB"
        ])

        self.play = QPushButton("▶ PLAY")
        self.play.setFixedHeight(55)

        self.progress = QProgressBar()
        self.progress.setValue(0)

        rightLayout.addWidget(logo)
        rightLayout.addSpacing(15)

        rightLayout.addWidget(nickname)
        rightLayout.addWidget(self.nick)

        rightLayout.addSpacing(10)

        rightLayout.addWidget(version)
        rightLayout.addWidget(self.versionBox)

        rightLayout.addSpacing(10)

        rightLayout.addWidget(ram)
        rightLayout.addWidget(self.ramBox)

        rightLayout.addSpacing(30)

        rightLayout.addWidget(self.play)

        rightLayout.addSpacing(15)

        rightLayout.addWidget(self.progress)

        rightLayout.addStretch()

        root.addWidget(left)
        root.addWidget(right)


app = QApplication(sys.argv)

window = Launcher()
window.show()

sys.exit(app.exec())
