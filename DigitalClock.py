# Python PyQt5 Digital Clock

import sys                                                                                              # Importing Required Libraries                                     
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLabel, QVBoxLayout                          # Importing Required Libraries
from PyQt5.QtCore import QTimer, QTime, Qt                                                              # Importing Required Libraries

class DigitalClock(QWidget):                                                                            # Creating a Class
    def __init__(self):                                                                                 # Constructor
        super().__init__()                                                                              # Super Class Constructor
        self.time_label = QLabel(self)                                                                  # Creating a Label                                    
        self.timer = QTimer(self)                                                                       # Creating a Timer                                 
        self.initUI()                                                                                   # Calling the initUI Method

    def initUI(self):                                                                                   # initUI Method
        self.setWindowTitle("Digital Clock")                                                            # Setting Window Title                                      
        self.setGeometry(600, 400, 300, 100)                                                            # Setting Window Geometry

        vbox = QVBoxLayout()                                                                            # Creating a Vertical Box Layout
        vbox.addWidget(self.time_label)                                                                 # Adding Time Label to the Layout
        self.setLayout(vbox)                                                                            # Setting Layout to the Window

        self.time_label.setAlignment(Qt.AlignCenter)                                                    # Setting Alignment of the Label

        self.time_label.setStyleSheet("font-size: 150px;"                                               # Setting Style Sheet for the Label
                                      "font-family: Arial;"
                                      "color: hsl(111, 100%, 50%);")

        self.setStyleSheet("background-color: black;")                                                  # Setting Style Sheet for the Window

        self.timer.timeout.connect(self.update_time)                                                    # Connecting Timer to the update_time Method
        self.timer.start(1000)                                                                          # Starting the Timer

        self.update_time()                                                                              # Calling the update_time Method

    def update_time(self):                                                                              # update_time Method
        current_time = QTime.currentTime().toString("hh:mm:ss AP")                                      # Getting Current Time
        self.time_label.setText(current_time)                                                           # Setting Current Time to the Label


if __name__ == '__main__':                                                                              # Main Method
    app = QApplication(sys.argv)                                                                        # Creating an Application
    clock = DigitalClock()                                                                              # Creating an Object of the Class
    clock.show()                                                                                        # Showing the Window
    sys.exit(app.exec_())                                                                               # Executing the Application  