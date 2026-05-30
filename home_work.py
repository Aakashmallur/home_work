from tkinter import *

root = Tk()
root.geometry("500x500")
root.config(background="lightblue")
root.title("Weather App")

weather_label = Label(root, text="WEATHER", font=("Brush Script MT", 75), bg="skyblue", fg="white")
weather_label.grid(row=0, column=0)

city_label = Label(root, text="enter city", font=("Arial", 20))
city_label.grid(row=1, column=0)

entry_for_city = Entry(root)
entry_for_city.grid(row=2, column=0, pady=5)

root.mainloop()