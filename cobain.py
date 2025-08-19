import tkinter as tk
from tkinter import messagebox
import speech_recognition as sr

class VoiceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Voice Controlled App")
        self.geometry("360x640")
        self.configure(bg='#001f3f')
        self.recognized_text = tk.StringVar()
        self.create_main_page()

    def create_main_page(self):
        self.clear_frame()
        self.main_frame = tk.Frame(self, bg='#001f3f')
        self.main_frame.pack(expand=True, fill='both')

        # Tap to Speech
        tap_frame = tk.Frame(self.main_frame, bg='#001f3f')
        tap_frame.pack(pady=40)

        tap_button = tk.Button(
            tap_frame,
            text="Tap To Speech",
            command=self.recognize_speech,
            font=('Arial', 16),
            bg='#0074D9',
            fg='white',
            height=4,
            width=10
        )
        tap_button.pack(pady=20)

    def create_result_page(self):
        self.clear_frame()
        self.result_frame = tk.Frame(self, bg='#001f3f')
        self.result_frame.pack(expand=True, fill='both')

        result_label = tk.Label(
            self.result_frame,
            textvariable=self.recognized_text,
            font=('Arial', 16),
            bg='#001f3f',
            fg='white'
        )
        result_label.pack(pady=20)

        manage_button = tk.Button(
            self.result_frame,
            text="Manage",
            command=self.manage,
            font=('Arial', 16),
            bg='#0074D9',
            fg='white'
        )
        manage_button.pack(pady=20)

        back_button = tk.Button(
            self.result_frame,
            text="Back",
            command=self.create_main_page,
            font=('Arial', 16),
            bg='#FF4136',
            fg='white'
        )
        back_button.pack(pady=20)

    def recognize_speech(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            self.recognized_text.set("Listening...")
            self.update()
            audio = recognizer.listen(source)
            try:
                text = recognizer.recognize_google(audio, language='id-ID')
                self.recognized_text.set(text)
                self.create_result_page()
            except sr.UnknownValueError:
                messagebox.showerror("Error", "Could not understand the audio")
            except sr.RequestError:
                messagebox.showerror("Error", "Could not request results; check your network connection")

    def manage(self):
        messagebox.showinfo("Manage", "This feature is not implemented yet.")

    def clear_frame(self):
        for widget in self.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    app = VoiceApp()
    app.mainloop()
