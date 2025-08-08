# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QFrame, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1000, 700)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.topBarLayout = QHBoxLayout()
        self.topBarLayout.setObjectName(u"topBarLayout")
        self.btnDiscover = QPushButton(self.centralwidget)
        self.btnDiscover.setObjectName(u"btnDiscover")

        self.topBarLayout.addWidget(self.btnDiscover)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.topBarLayout.addItem(self.horizontalSpacer)

        self.btnConnect = QPushButton(self.centralwidget)
        self.btnConnect.setObjectName(u"btnConnect")

        self.topBarLayout.addWidget(self.btnConnect)


        self.verticalLayout.addLayout(self.topBarLayout)

        self.mainLayout = QHBoxLayout()
        self.mainLayout.setObjectName(u"mainLayout")
        self.cameraListFrame = QFrame(self.centralwidget)
        self.cameraListFrame.setObjectName(u"cameraListFrame")
        self.cameraListFrame.setFrameShape(QFrame.StyledPanel)
        self.cameraListFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.cameraListFrame)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label = QLabel(self.cameraListFrame)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout_2.addWidget(self.label)

        self.cameraList = QListWidget(self.cameraListFrame)
        self.cameraList.setObjectName(u"cameraList")

        self.verticalLayout_2.addWidget(self.cameraList)


        self.mainLayout.addWidget(self.cameraListFrame)

        self.cameraViewFrame = QFrame(self.centralwidget)
        self.cameraViewFrame.setObjectName(u"cameraViewFrame")
        self.cameraViewFrame.setFrameShape(QFrame.StyledPanel)
        self.cameraViewFrame.setFrameShadow(QFrame.Raised)
        self.cameraLayout = QVBoxLayout(self.cameraViewFrame)
        self.cameraLayout.setObjectName(u"cameraLayout")

        self.mainLayout.addWidget(self.cameraViewFrame)


        self.verticalLayout.addLayout(self.mainLayout)

        self.manualGroupBox = QGroupBox(self.centralwidget)
        self.manualGroupBox.setObjectName(u"manualGroupBox")
        self.formLayout = QFormLayout(self.manualGroupBox)
        self.formLayout.setObjectName(u"formLayout")
        self.labelIP = QLabel(self.manualGroupBox)
        self.labelIP.setObjectName(u"labelIP")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.labelIP)

        self.txtIP = QLineEdit(self.manualGroupBox)
        self.txtIP.setObjectName(u"txtIP")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txtIP)

        self.labelPort = QLabel(self.manualGroupBox)
        self.labelPort.setObjectName(u"labelPort")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.labelPort)

        self.txtPort = QLineEdit(self.manualGroupBox)
        self.txtPort.setObjectName(u"txtPort")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.txtPort)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.btnManualConnect = QPushButton(self.manualGroupBox)
        self.btnManualConnect.setObjectName(u"btnManualConnect")

        self.horizontalLayout_2.addWidget(self.btnManualConnect)


        self.formLayout.setLayout(2, QFormLayout.ItemRole.SpanningRole, self.horizontalLayout_2)


        self.verticalLayout.addWidget(self.manualGroupBox)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"CameraVision", None))
        self.btnDiscover.setText(QCoreApplication.translate("MainWindow", u"Discover Cameras", None))
        self.btnConnect.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Discovered Cameras", None))
        self.manualGroupBox.setTitle(QCoreApplication.translate("MainWindow", u"Manual Connection", None))
        self.labelIP.setText(QCoreApplication.translate("MainWindow", u"IP Address:", None))
        self.labelPort.setText(QCoreApplication.translate("MainWindow", u"Port:", None))
        self.txtPort.setText(QCoreApplication.translate("MainWindow", u"80", None))
        self.btnManualConnect.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
    # retranslateUi

