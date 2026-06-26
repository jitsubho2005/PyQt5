import sys                                                                  # Import the sys module
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel,
                            QWidget, QVBoxLayout, QHBoxLayout, 
                            QGridLayout, QPushButton, QCheckBox,
                            QRadioButton, QButtonGroup, QLineEdit)          # Import QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QPushButton, QCheckBox, QRadioButton, QButtonGroup, QLineEdit classes from the PyQt5.QtWidgets module

from PyQt5.QtGui import QIcon                                               # Import QIcon class from PyQt5.QtGui module
from PyQt5.QtGui import QFont                                               # Import QFont class from PyQt5.QtGui module
from PyQt5.QtCore import Qt                                                 # Import Qt class from PyQt5.QtCore module  
from PyQt5.QtGui import QPixmap                                             # Import QPixmap class from PyQt5.QtGui module

class MainWindow(QMainWindow):                                              # Create a class called MainWindow that inherits from QMainWindow
    def __init__(self):                                                     # Define a method called __init__ that takes self as an argument
        super().__init__()                                                  # Call the __init__ method of the superclass                         # Set the window title to "Hello World"
        self.setWindowTitle("My first GUI")                                 # Create a label widget with the text "Hello World"
        self.setGeometry(700, 300, 500, 500)                                # Set the dimensions of the window
        self.setWindowIcon(QIcon("profilePic.png"))                         # Set the window icon to a file called icon.png
        # self.label()                                                      # Call the label method
        # self.widget()                                                     # Call the widget method
        # self.button()                                                     # Call the buttonClicked method
        self.checkbox()                                                     # Call the checkbox method
        self.radioButton()                                                  # Call the radioButton method
        self.lineEdit()                                                     # Call the lineEdit method



    def label(self):                                                        # Define a method called label that takes self as an argument
        label1 = QLabel("Hello World", self)                                # Create a label widget with the text "Hello World"
        label1.setFont(QFont("Arial", 30))                                  # Set the font of the label to Arial with a size of 30
        label1.setGeometry(0, 0, 500, 100)                                  # Set the dimensions of the label
        label1.setStyleSheet("color: blue;"                                 # Set the style of the label using CSS
                            "background-color: yellow;"             
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline;")            
        label1.setAlignment(Qt.AlignCenter)                                 # Align the text of the label to the center


        label2 = QLabel(self)                                               # Create a label widget
        label2.setGeometry(0, 150, 500, 300)                                # Set the dimensions of the label
        pixmap = QPixmap("PyQt5/profilePic.png")                            # Create a QPixmap object with the image file icon.png
        label2.setPixmap(pixmap)                                            # Set the pixmap of the label to the QPixmap object
        label2.setScaledContents(True)                                      # Scale the contents of the label to fit its dimensions



    def widget(self):                                                       # Define a method called initUI that takes self as an argument    
        central_widget = QWidget()                                          # Create a central widget
        self.setCentralWidget(central_widget)                               # Set the central widget of the window

        label1 = QLabel("#1", self)                                         # Create a label widget with the text "#1"
        label2 = QLabel("#2", self)                                         # Create a label widget with the text "#2"
        label3 = QLabel("#3", self)                                         # Create a label widget with the text "#3"
        label4 = QLabel("#4", self)                                         # Create a label widget with the text "#4"
        label5 = QLabel("#5", self)                                         # Create a label widget with the text "#5"
        label6 = QLabel("#6", self)                                         # Create a label widget with the text "#6"

        label1.setStyleSheet("background-color: red;")                      # Set the style of the label using CSS
        label2.setStyleSheet("background-color: green;")                    # Set the style of the label using CSS
        label3.setStyleSheet("background-color: blue;")                     # Set the style of the label using CSS
        label4.setStyleSheet("background-color: yellow;")                   # Set the style of the label using CSS
        label5.setStyleSheet("background-color: orange;")                   # Set the style of the label using CSS
        label6.setStyleSheet("background-color: purple;")                   # Set the style of the label using CSS

        # vbox = QVBoxLayout()                                              # Create a QVBoxLayout

        # vbox.addWidget(label1)                                            # Add label1 to the layout
        # vbox.addWidget(label2)                                            # Add label2 to the layout
        # vbox.addWidget(label3)                                            # Add label3 to the layout
        # vbox.addWidget(label4)                                            # Add label4 to the layout
        # vbox.addWidget(label5)                                            # Add label5 to the layout
        # vbox.addWidget(label6)                                            # Add label6 to the layout

        # central_widget.setLayout(vbox)                                    # Set the layout of the central widget to the QVBoxLayout

        # hbox = QHBoxLayout()                                              # Create a QHBoxLayout

        # hbox.addWidget(label1)                                            # Add label1 to the layout
        # hbox.addWidget(label2)                                            # Add label2 to the layout
        # hbox.addWidget(label3)                                            # Add label3 to the layout
        # hbox.addWidget(label4)                                            # Add label4 to the layout
        # hbox.addWidget(label5)                                            # Add label5 to the layout
        # hbox.addWidget(label6)                                            # Add label6 to the layout

        # central_widget.setLayout(hbox)                                    # Set the layout of the central widget to the QHBoxLayout

        grid = QGridLayout()                                                # Create a QGridLayout

        grid.addWidget(label1, 0, 0)                                        # Add label1 to the layout at row 0, column 0
        grid.addWidget(label2, 0, 1)                                        # Add label2 to the layout at row 0, column 1
        grid.addWidget(label3, 1, 0)                                        # Add label3 to the layout at row 1, column 0
        grid.addWidget(label4, 1, 1)                                        # Add label4 to the layout at row 1, column 1
        grid.addWidget(label5, 2, 0)                                        # Add label5 to the layout at row 2, column 0
        grid.addWidget(label6, 2, 1)                                        # Add label6 to the layout at row 2, column 1

        central_widget.setLayout(grid)                                      # Set the layout of the central widget to the QGridLayout



    def button(self):                                                       # Define a method called buttonClicked that takes self as an argument
       self.button = QPushButton("Click Me", self)                          # Create a push button widget with the text "Click Me" 
       self.button.setGeometry(150, 200, 200, 100)                          # Set the dimensions of the button
       self.button.setStyleSheet("background-color: red;"
                            "font-size: 30px")                              # Set the style of the button using CSS

       self.button.clicked.connect(self.on_click)                           # Connect the clicked signal of the button to the on_click method

    def on_click(self):                                                     # Define a method called on_click that takes self as an argument
        print("Button clicked")                                             # Print a message to the console
        self.button.setText("Clicked")                                      # Change the text of the button to "Clicked"
        self.button.setDisabled(True)                                       # Disable the button




    def checkbox(self): 
        self.checkbox = QCheckBox("Do you like food?", self)                # Create a check box widget with the text "Check Me"                                             
        self.checkbox.setGeometry(10, 0, 500, 100)                          # Set the dimensions of the check box
        self.checkbox.setStyleSheet("font-size: 30px;"
                                    "font-family: Arial;")                  # Set the style of the check box using CSS
        self.checkbox.setChecked(False)

        self.checkbox.stateChanged.connect(self.on_check)                   # Connect the stateChanged signal of the check box to the on_check method

    def on_check(self, state):                                              # Define a method called on_check that takes self as an argument
        if state == Qt.Checked:                                             
            print("You like food")                                          
        else:
            print("You Do Not like food")




    def radioButton(self):                                                        
        self.radio1 = QRadioButton("Visa", self)                            # Create a radio button widget 
        self.radio2 = QRadioButton("Mastercard", self)                        
        self.radio3 = QRadioButton("Gift-Card", self)                       
        self.radio4 = QRadioButton("In-Store", self)
        self.radio5 = QRadioButton("Online", self)
 

        self.radio1.setGeometry(10, 100, 500, 100)                          # Set the dimensions of the radio button
        self.radio2.setGeometry(10, 150, 500, 100)                          
        self.radio3.setGeometry(10, 200, 500, 100)                          
        self.radio4.setGeometry(10, 250, 500, 100)
        self.radio5.setGeometry(10, 300, 500, 100)

        self.setStyleSheet("QRadioButton{"                                  # Set the style of the radio button using CSS
                            "font-size: 40px;"
                            "font-family: Arial;"
                            "padding: 10px;"
                            "}")
        

        self.button_group1 = QButtonGroup(self)                             # Create a button group
        self.button_group2 = QButtonGroup(self)                                                     

        self.button_group1.addButton(self.radio1)                           # Add the radio button to the button group
        self.button_group1.addButton(self.radio2)
        self.button_group1.addButton(self.radio3)
        
        self.button_group2.addButton(self.radio4)
        self.button_group2.addButton(self.radio5)


        self.radio1.toggled.connect(self.radio_button_clicked)              # Connect the toggled signal of the radio button to the radio_button_clicked method
        self.radio2.toggled.connect(self.radio_button_clicked)          
        self.radio3.toggled.connect(self.radio_button_clicked)          
        self.radio4.toggled.connect(self.radio_button_clicked)         
        self.radio5.toggled.connect(self.radio_button_clicked)         



    def radio_button_clicked(self):
        radio_button = self.sender()                                        # Get the radio button that was clicked
        if radio_button.isChecked():                                        # Check if the radio button is checked
            print(f"{radio_button.text()} is selected")                     # Print the text of the radio button

    
    def lineEdit(self):                                                     # Define a method called lineEdit that takes self as an argument
        self.line_edit = QLineEdit(self)                                    # Create a line edit widget
        self.line_edit.setGeometry(10, 400, 300, 50)                        # Set the dimensions of the line edit
        self.line_edit.setStyleSheet("font-size: 30px;"
                                     "font-family: Arial;")                 # Set the style of the line edit using CSS
        self.line_edit.setPlaceholderText("Enter your name")                # Set the placeholder text of the line edit

        self.button = QPushButton("Submit", self)                           # Create a push button widget with the text "Submit"
        self.button.setGeometry(320, 400, 100, 50)                          # Set the dimensions of the button
        self.button.setStyleSheet("font-size: 30px;"
                                  "font-family: Arial;")                    # Set the style of the button using CSS
        self.button.clicked.connect(self.submit)                            # Connect the clicked signal of the button to the submit method

    def submit(self):
        text = self.line_edit.text()                                        # Get the text from the line edit
        print(f"Hello {text}")                                              # Print the text to the console









        

def main():                                                                 # Define a function called main
    app = QApplication(sys.argv)                                            # Create an instance of QApplication
    window = MainWindow()                                                   # Create an instance of MainWindow
    window.show()                                                           # Show the window
    sys.exit(app.exec_())                                                   # Enter the main event loop and wait until the window is closed

if __name__ == '__main__':                                                  # If the script is being run directly
    main()                                                                  # Call the main function    





 















































































