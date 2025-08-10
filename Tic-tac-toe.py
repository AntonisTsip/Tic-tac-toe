import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel, QGridLayout
from PyQt5.QtCore import Qt

class MyGridApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Τρίλιζα")

        layout = QGridLayout()
        self.setLayout(layout)

        
        self.cells = []
        for i in range(3):
            for j in range(3):
                cell = QLineEdit()
                cell.setAlignment(Qt.AlignCenter)
                layout.addWidget(cell, i, j)
                self.cells.append(cell)

        
        self.label = QLabel("Play")
        layout.addWidget(self.label, 0, 3)

        
        self.check_btn = QPushButton("Check")
        self.check_btn.clicked.connect(self.check_game)
        layout.addWidget(self.check_btn, 3, 1)

    def check_game(self):
        
        board = []
        for i in range(0, 9, 3):
            row = []
            for j in range(3):
                text = self.cells[i + j].text().strip().upper()
                if text not in ["X", "O", ""]:
                    self.label.setText("Invalid Input")
                    return
                row.append(text)
            board.append(row)

        
        lines = []

        
        lines.extend(board)
       
        lines.extend([[board[r][c] for r in range(3)] for c in range(3)])
        
        lines.append([board[i][i] for i in range(3)])
        lines.append([board[i][2 - i] for i in range(3)])

       
        for line in lines:
            if line.count("X") == 3:
                self.label.setText("X won")
                return
            if line.count("O") == 3:
                self.label.setText("O won")
                return

        
        self.label.setText("Play")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyGridApp()
    window.show()
    sys.exit(app.exec_())
