from tkinter import *
import requests

# function to get profile data
def get_profile():
    profile_name = entry.get().strip()
    if not profile_name:
        info_label.config(text="Please enter a username!", fg="red")
        return

    url = f"https://api.github.com/users/{profile_name}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        name = data.get("name", "N/A")
        bio = data.get("bio", "No bio available.")
        repos = data.get("public_repos", 0)
        followers = data.get("followers", 0)
        following = data.get("following", 0)

        info_label.config(
            text=f"Name: {name}\n\n Repos: {repos}\n\n Followers: {followers}\n\n Following: {following}\n\n Bio: {bio}",
            fg="#333333",
            justify="center",
            anchor="center"
        )
    else:
        info_label.config(text="❌ User not found. Try again.", fg="red")


# ------------------- UI setup -------------------- #
screen = Tk()
screen.geometry("500x600")
screen.title("GitHub Profile Viewer")
screen.config(bg="#eaf4fc")
# heading
title = Label(text="🔍 GitHub Profile Viewer",font=("Comic Sans MS", 18, "bold"), bg="#eaf4fc", fg="#222")
title.pack(pady=20)
# entry field
entry = Entry(font=("Arial", 14), width=25)
entry.pack(pady=10)
entry.insert(0, "octocat") 
# search button
search_btn = Button(
    text="Get Profile",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    activebackground="#45a049",
    command=get_profile
)
search_btn.pack(pady=10)
# info
info_label = Label(text="", wraplength=400, font=("Arial", 12), bg="#eaf4fc", justify="center",anchor="center")
info_label.pack(pady=20)


screen.mainloop()

