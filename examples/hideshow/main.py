import os
import sys

from qtpy import uic
from qtpy.QtCore import Qt
from qtpy.QtWidgets import (QApplication, QPushButton, QStackedLayout,
                            QVBoxLayout, QWidget, QLabel)

try:
    from PySide2Ads import QtAds
except ImportError:
    from PyQtAds import QtAds

UI_FILE = os.path.join(os.path.dirname(__file__), 'MainWindow.ui')
MainWindowUI, MainWindowBase = uic.loadUiType(UI_FILE)


class MainWindow(MainWindowUI, MainWindowBase):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setupUi(self)
 
        self.layout = QStackedLayout()
        self.centralWidget.setLayout(self.layout)
        
        self.welcome_widget = QWidget(self)
        welcome_layout = QVBoxLayout(self.welcome_widget)
        welcome_layout.addStretch()
        open_button = QPushButton("Open project")
        welcome_layout.addWidget(open_button)
        welcome_layout.addStretch()
        
        open_button.clicked.connect(self.open_project)
        
        self.dock_manager = QtAds.CDockManager(self.centralWidget)

        # Create example content label - this can be any application specific
        # widget
        l = QLabel()
        l.setWordWrap(True)
        l.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        l.setText("Lorem ipsum dolor sit amet, consectetuer adipiscing elit. ")

        # Create a dock widget with the title Label 1 and set the created label
        # as the dock widget content
        dock_widget = QtAds.CDockWidget("Label 1")
        dock_widget.setWidget(l)

        # Add the toggleViewAction of the dock widget to the menu to give
        # the user the possibility to show the dock widget if it has been closed
        self.menuView.addAction(dock_widget.toggleViewAction())

        self.actionOpen.triggered.connect(self.open_project)
        self.actionClose.triggered.connect(self.close_project)

        # Add the dock widget to the top dock widget area
        self.dock_manager.addDockWidget(QtAds.TopDockWidgetArea, dock_widget)

        self.centralWidget.layout().addWidget(self.welcome_widget )
        self.centralWidget.layout().addWidget(self.dock_manager )

        self.close_project()
        
    def open_project(self):
        self.actionOpen.setEnabled(False)
        self.actionClose.setEnabled(True)
        self.menuView.setEnabled(True)

        self.layout.setCurrentWidget(self.dock_manager)
    
    def close_project(self):
        self.actionOpen.setEnabled(True)
        self.actionClose.setEnabled(False)
        self.menuView.setEnabled(False)

        self.dock_manager.hideManagerAndFloatingWidgets()
        self.layout.setCurrentWidget(self.welcome_widget)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    w = MainWindow()
    w.show()
    app.exec_()
