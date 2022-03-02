import sys

from qtpy.QtGui import QCloseEvent
from qtpy.QtCore import (qDebug, QObject)
from qtpy.QtWidgets import (QMainWindow, QAction, QTextEdit, QApplication,
                             QMenuBar, QWidget)

try:
    from PySide2Ads import QtAds
except ImportError:
    from PyQt5Ads import QtAds

class MainWindow(QMainWindow):
    dock_manager = None
    
    def closeEvent(self, event: QCloseEvent):
        super().closeEvent(event)
        if self.dock_manager is not None:
            self.dock_manager.deleteLater()
    
    def setDockManager(self, dock_manager: QtAds.CDockManager):
        self.dock_manager = dock_manager
        

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = MainWindow()
    
    QtAds.CDockManager.setConfigFlag(QtAds.CDockManager.FocusHighlighting, True)
    QtAds.CDockManager.setConfigFlag(QtAds.CDockManager.AllTabsHaveCloseButton, True)
    dock_manager = QtAds.CDockManager(w)
    w.setDockManager(dock_manager)
    
    count = 0
    
    def on_focused_dock_widget_changed(old: QtAds.CDockWidget, now: QtAds.CDockWidget):
        global count
        qDebug( "{:d} CDockManager::focusedDockWidgetChanged old: {} now: {} visible: {}".format(
            count,
            old.objectName() if old else "-",
            now.objectName(),
            now.isVisible()))
        count += 1
        now.widget().setFocus()
        
    dock_manager.focusedDockWidgetChanged.connect(on_focused_dock_widget_changed)
    
    action = QAction("New Delete Dock Widget On Close", w)
    w.menuBar().addAction(action)
    
    i = 0
    def on_action_triggered():
        global i
        dw = QtAds.CDockWidget("test doc {:d}".format(i))
        i += 1
        editor = QTextEdit("lorem ipsum...", dw)
        dw.setWidget(editor)
        dw.setFeature(QtAds.CDockWidget.DockWidgetDeleteOnClose, True)
        area = dock_manager.addDockWidgetTab(QtAds.CenterDockWidgetArea, dw)
        qDebug("doc dock widget created! {} {}".format(dw, area))
    action.triggered.connect(on_action_triggered)
    
    dw = QtAds.CDockWidget("test {} [DeleteContentOnClose]".format(i), w)
    i += 1
    editor = QTextEdit("recreated lorem ipsum......", dw)
    dw.setWidget(editor)
    dw.setFeature(QtAds.CDockWidget.DeleteContentOnClose, True)
    times_recreated = 0
    def widget_factory_func(dw: QWidget):
        global times_recreated
        times_recreated += 1
        print("******************** yeah ! ****************")
        return QTextEdit("recreated lorem ipsum... times {}".format(times_recreated), dw)
    dw.setWidgetFactory(widget_factory_func)
    
    area = dock_manager.addDockWidgetTab(QtAds.CenterDockWidgetArea, dw)
    qDebug("DeleteContentOnClose dock widget created! {} {}".format(dw, area))
    
    action = QAction("Toggle [DeleteContentOnClose]", w)
    w.menuBar().addAction(action)
    
    def on_action2_triggered():
        dw.toggleView(dw.isClosed())
        qDebug("dock widget {}! contents widget {}!".format("closed" if dw.isClosed() else "open", "created" if dw.widget() else "deleted"))
    action.triggered.connect(on_action2_triggered)
    
    action = QAction("New", w)
    w.menuBar().addAction(action)
    def on_action3_triggered():
        global i
        dw = QtAds.CDockWidget("test {:d}".format(i))
        i += 1
        editor = QTextEdit("lorem ipsum...", dw)
        dw.setWidget(editor)
        area = dock_manager.addDockWidgetTab(QtAds.CenterDockWidgetArea, dw)
        qDebug("dock widget created! {} {}".format(dw, area))
    action.triggered.connect(on_action2_triggered)
    
    w.show()
    app.exec_()