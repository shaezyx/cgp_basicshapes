import tkinter as tk

# Create main window
window = tk.Tk()
window.title("CGP Assignment - Canvas Drawing")
window.geometry("500x500")

# Create canvas
canvas = tk.Canvas(window, width=500, height=500, bg="white")
canvas.pack()

# Draw rectangle
canvas.create_rectangle(50, 50, 200, 150, fill="yellow") 

# Draw circle (oval)
canvas.create_oval(250, 50, 400, 150, fill="pink") 

# Draw line
canvas.create_line(50, 200, 400, 300, fill="black", width=3)

# Add your name at the bottom
canvas.create_text(250, 450, text="Shaina Tutor", font=("Arial", 14)) 

# Run the window
window.mainloop()