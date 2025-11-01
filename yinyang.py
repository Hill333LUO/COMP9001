import tkinter as tk
from tkinter import messagebox
from zhdate import ZhDate
from datetime import datetime
from PIL import Image, ImageTk 

result_list = ["Great Peace", "Lingering", "Quick luck", "Red Mouth", "Little luck", "Emptiness"]
interpret_map = {
    "Great Peace": "Tranquility and stability — everything goes smoothly and safely.\n"
                "Lucky Numbers: 1, 5, 7\n"
                "Keywords: Stillness, fortune, stability, keep it slow.\n"
                "Lucky Direction: Southwest & south\n"
                "Lucky colour: cyan",
                

    "Lingering": "Delays and entanglement — things may move slowly or get stuck.\n"
                "Lucky Numbers: 2, 8, 10\n"
                "Keywords: Patience, reflection, slow progress.\n"
                "Lucky Direction: North"
                "Lucky colour: Black",

    "Quick luck": "Swift fortune — joy or good news arrives quickly.\n"
                "Lucky Numbers: 3, 6, 9\n"
                "Keywords: Happiness, movement, good news.\n"
                "Lucky Direction: Southwest & South"
                "Lucky colour: Red",

    "Red Mouth": "Conflict and tension — avoid arguments and harsh words.\n"
                "Lucky Numbers: 4, 7, 10\n"
                "Keywords: Dispute, trouble, caution, words matter.\n"
                "Lucky Direction: East"
                "Lucky colour: White",
                
    "Little luck": "Small fortune — progress comes with help from others.\n"
                "Lucky Numbers: 1, 5, 7\n"
                "Keywords: Assistance, steady luck, small success.\n"
                "Lucky Direction: Southwest",

    "Emptiness": "Emptiness and illusion — outcomes may fade or fail to materialize.\n"
                "Lucky Numbers: 3, 6, 9\n"
                "Keywords: Letting go, detachment, impermanence.\n"
                "Lucky Direction: Yellow"
                "Lucky Direction: Middle",
}



hour_map = {
    23: 1, 0: 1,
    1: 2, 2: 2,
    3: 3, 4: 3,
    5: 4, 6: 4,
    7: 5, 8: 5,
    9: 6, 10: 6,
    11: 7, 12: 7,
    13: 8, 14: 8,
    15: 9, 16: 9,
    17: 10, 18: 10,
    19: 11, 20: 11,
    21: 12, 22: 12
}

one_stroke_upper = ['C','G','L','O','S','V','W','Z']
one_stroke_lower = ['a','b','c','d','e','g','h','k','l','m','n','o','q','r','s','u','v','w','y','z']

two_stroke_upper = ['B','D','K','M','P','Q','R','T','U','X','Y']
two_stroke_lower = ['f','i','j','p','t','x']

three_stroke_upper = ['A','E','F','H','I','N']

def calculate_word_by_list(word):
    total = 0
    for char in word:
        if char in one_stroke_upper or char in one_stroke_lower:
            total += 1
        elif char in two_stroke_upper or char in two_stroke_lower:
            total += 2
        elif char in three_stroke_upper:
            total += 3
        else: 
            raise ValueError(f"Invalid character detected: {char}")
    return total

def calculate(num):
    index = (num - 1) % 6
    result = result_list[index]
    return index, result

def by_days():
    try:
        year = int(year_var.get())
        month = int(month_var.get())
        day = int(day_var.get())
        hour = int(hour_var.get())
        lunar = ZhDate.from_datetime(datetime(year, month, day))
        lunar_month = lunar.lunar_month
        lunar_day   = lunar.lunar_day
        
        month_index, _ = calculate(lunar_month)
        day_index, _   = calculate(month_index)
        hour_index, result = calculate(hour_map[hour]+day_index-1)
        
        messagebox.showinfo("Xiao Liu Ren result",
            f"Your result：{result}\nMeaning:{interpret_map[result]}"
        )
        
    except Exception as e:
        messagebox.showerror("error", f"Invalid input. Please provide a valid date. Error details:{e}")
        
    
def calculate_word(word):
    try:
        total = calculate_word_by_list(word)
        _, result = calculate(total)
        messagebox.showinfo("Xiao Liu Ren result",
            f"Your result：{result}\nMeaning:{interpret_map[result]}")
    except Exception as e:
        messagebox.showerror("error", f"Invalid input. Please provide a valid word. Error details:{e}")      

def calculate_manual(num_str):
    try:
        num = int(num_str)
        _, result = calculate(num)
        messagebox.showinfo("Divination result",
            f"Your result：{result}\nMeaning:{interpret_map[result]}")
    except Exception as e:
        messagebox.showerror("error", f"Invalid input. Please provide a valid number. Error details:{e}")
        
        

root = tk.Tk()
root.title("Xiao Liu Ren Divination")
window_w, window_h = 400, 600
root.geometry(f"{window_w}x{window_h}")

bg_img = Image.open("D:/google/sydney/9001/abc.png").convert("RGBA")
bg_img = bg_img.resize((400, 700), Image.Resampling.LANCZOS)
bg = ImageTk.PhotoImage(bg_img)

canvas = tk.Canvas(root, width=window_w, height=window_h)
canvas.pack(fill="both", expand=True)
canvas.create_image(0, 0, image=bg, anchor="nw")

mode_var = tk.StringVar(value="normal")
year_var = tk.StringVar()
month_var = tk.StringVar()
day_var = tk.StringVar()
hour_var = tk.StringVar()
input_var = tk.StringVar()

def switch_mode():
    
    canvas.delete("inputs")
    if mode_var.get() == "normal":
        canvas.create_text(40, 400, text="Year：", anchor="w", font=("Arial", 11, "bold italic"), fill="black", tags="inputs")
        canvas.create_text(40, 440, text="Month：", anchor="w", font=("Arial", 11, "bold italic"), fill="black", tags="inputs")
        canvas.create_text(40, 480, text="Day：", anchor="w", font=("Arial", 11, "bold italic"), fill="black", tags="inputs")
        canvas.create_text(40, 520, text="Time (0-23)：", anchor="w", font=("Arial", 11, "bold italic"), fill="black", tags="inputs")

        canvas.create_window(130, 393, anchor="nw", window=tk.Entry(root, textvariable=year_var, width=10, bg="white", bd=0, highlightthickness=1), tags="inputs")
        canvas.create_window(130, 433, anchor="nw", window=tk.Entry(root, textvariable=month_var, width=10, bg="white", bd=0, highlightthickness=1), tags="inputs")
        canvas.create_window(130, 473, anchor="nw", window=tk.Entry(root, textvariable=day_var, width=10, bg="white", bd=0, highlightthickness=1), tags="inputs")
        canvas.create_window(130, 513, anchor="nw", window=tk.Entry(root, textvariable=hour_var, width=10, bg="white", bd=0, highlightthickness=1), tags="inputs")

    else:
        canvas.create_text(30, 480, text="Num/Word：", anchor="w", font=("Arial", 11, "bold italic"), fill="black", tags="inputs")
        canvas.create_window(130, 470, anchor="nw", window=tk.Entry(root, textvariable=input_var, width=20, bg="white", bd=0, highlightthickness=1), tags="inputs")

canvas.create_window(20, 130, anchor="nw",
                    window=tk.Radiobutton(root, text="Date type", variable=mode_var, value="normal",
                                        bg=None, activebackground=None, highlightthickness=0, bd=0,
                                        command=switch_mode))
canvas.create_window(20, 160, anchor="nw",
                    window=tk.Radiobutton(root, text="Whatever type", variable=mode_var, value="whatever",
                                        bg=None, activebackground=None, highlightthickness=0, bd=0,
                                        command=switch_mode))

canvas.create_text(
    40, 20, 
    text="Speak the question you want to divine in your mind,.\n"
        "Then choose your preferred model and input sincerely.\n"
        "And remember: Believe in science!",
    anchor="nw",
    font=("Arial", 11, "bold italic"),
    fill="#444444",
    width=300,
    tags="guide_text"
)

result_text_id = canvas.create_text(20, 500, text="", anchor="nw", font=("微软雅黑", 12), fill="black")


def start_divination():
    if mode_var.get() == "normal":
        by_days() 
    else:
        value = input_var.get().strip()
        if value.isdigit():
            calculate_manual(value) 
        else:
            calculate_word(value)

canvas.create_window(220, 500, anchor="nw",
                    window=tk.Button(root, text="Start", command=start_divination, width=10, bd=0, bg="#BDB761"))

switch_mode()
root.mainloop()
