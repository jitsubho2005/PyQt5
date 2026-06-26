# Python PyQt5 Stopwatch

import sys                                                                                                      # Importing the sys module
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout                # Importing the QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QHBoxLayout classes

from PyQt5.QtCore import QTimer, QTime, Qt                                                                      # Importing the QTimer, QTime, Qt classes

class Stopwatch(QWidget):                                                                                       # Creating a class called Stopwatch that inherits from the QWidget class
    def __init__(self):                                                                                         # Constructor
        super().__init__()                              
        self.time = QTime(0, 0, 0, 0)                                                                           # Creating a QTime object with the time set to 0
        self.time_label = QLabel("00:00:00.00", self)                                                           # Creating a QLabel object with the text set to "00:00:00.00"
        self.start_button = QPushButton("Start", self)                                                          # Creating a QPushButton object with the text set to "Start"
        self.stop_button = QPushButton("Stop", self)                                                            # Creating a QPushButton object with the text set to "Stop"
        self.reset_button = QPushButton("Reset", self)                                                          # Creating a QPushButton object with the text set to "Reset"
        self.timer = QTimer(self)                                                                               # Creating a QTimer object
        self.initUI()                                                                                           # Calling the initUI method

    def initUI(self):                                                                                           # Creating a method called initUI
        self.setWindowTitle("Stopwatch")                                                                        # Setting the window title to "Stopwatch"

        vbox = QVBoxLayout()                                                                                    # Creating a QVBoxLayout object
        vbox.addWidget(self.time_label)                                                                         # Adding the time_label to the layout
        vbox.addWidget(self.start_button)                                                                       # Adding the start_button to the layout 
        vbox.addWidget(self.stop_button)                                                                        # Adding the stop_button to the layout
        vbox.addWidget(self.reset_button)                                                                       # Adding the reset_button to the layout

        self.setLayout(vbox)                                                                                    # Setting the layout of the window to the vbox layout

        self.time_label.setAlignment(Qt.AlignCenter)                                                            # Aligning the time_label to the center
        
        hbox = QHBoxLayout()                                                                                    # Creating a QHBoxLayout object 
        hbox.addWidget(self.start_button)                                                                       # Adding the start_button to the layout
        hbox.addWidget(self.stop_button)                                                                        # Adding the stop_button to the layout
        hbox.addWidget(self.reset_button)                                                                       # Adding the reset_button to the layout

        vbox.addLayout(hbox)                                                                                    # Adding the hbox layout to the vbox layout

        self.setStyleSheet("""                                                                                  
            QPushButton, QLabel{
                padding: 20px;
                font-weight: bold;
                font-family: calibri;
            }
            QPushButton{
                font-size: 50px;
            }
            QLabel{
                font-size: 120px;
                background-color: hsl(200, 100%, 85%);
                border-radius: 20px;
            }
        """)                                                                                                    # Setting the style sheet of the window

        self.start_button.clicked.connect(self.start)                                                           # Connecting the start_button to the start method
        self.stop_button.clicked.connect(self.stop)                                                             # Connecting the stop_button to the stop method
        self.reset_button.clicked.connect(self.reset)                                                           # Connecting the reset_button to the reset method

        self.timer.timeout.connect(self.update_time)                                                            # Connecting the timer to the update_time method


        

    def start(self):                                                                                            # Creating a method called start
        self.timer.start(10)                                                                                    # Starting the timer with an interval of 10 milliseconds

    def stop(self):                                                                                             # Creating a method called stop
        self.timer.stop()                                                                                       # Stopping the timer

    def reset(self):                                                                                            # Creating a method called reset
        self.timer.stop()                                                                                       # Stopping the timer
        self.time = QTime(0, 0, 0, 0)                                                                           # Resetting the time to 0
        self.time_label.setText("00:00:00.00")                                                                  # Setting the text of the time_label to "00:00:00.00"

    def format_time(self, time):                                                                                # Creating a method called format_time that takes a time object as a parameter
        hours = time.hour()                                                                                     # Getting the hours from the time object
        minutes = time.minute()                                                                                 # Getting the minutes from the time object
        seconds = time.second()                                                                                 # Getting the seconds from the time object
        milliseconds = time.msec() // 10                                                                        # Getting the milliseconds from the time object

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:02d}"                                    # Returning the formatted time as a string

    def update_time(self):                                                                                      # Creating a method called update_time
        self.time = self.time.addMSecs(10)                                                                      # Adding 10 milliseconds to the time
        self.time_label.setText(self.format_time(self.time))                                                    # Setting the text of the time_label to the formatted time
        



if __name__ == '__main__':                                                                                      # If the script is run directly
    app = QApplication(sys.argv)                                                                                # Creating a QApplication object
    stopwatch = Stopwatch()                                                                                     # Creating a Stopwatch object
    stopwatch.show()                                                                                            # Showing the window
    sys.exit(app.exec_())                                                                                       # Exiting the application when the window is closed