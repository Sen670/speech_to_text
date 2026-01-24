from tkinter import *
#from tkinter.ttk import *
import tkinter.font as f
import wavio
import sounddevice as sd
import speech_recognition as sr
from tkinter import messagebox
from tkinter.filedialog import asksaveasfile
import os


root = Tk()
root.geometry("1000x500")
root.title("Speech To Text")
root.config(background="White")

def recordaudio(filename = "audio.wav", duration = 5, sample_rate=44100):
    print("Record your audio now - Now you speak!")
    audio = sd.rec(int(duration * sample_rate), samplerate= sample_rate, channels = 1, dtype= "int16")
    sd.wait()
    print("Recording is complete now!")
    wavio.write(filename, audio, sample_rate, sampwidth= 2)

def translate():
    audiofile = "temporaryaudio.wav"
    recordaudio(audiofile)

    recognizer = sr.Recognizer()

    with sr.AudioFile(audiofile) as source:
        print("Processing Audio...")
        audiodata = recognizer.record(source)

        try:
            text = recognizer.recognize_google(audiodata)
            outputtext.delete(1.0, END)
            outputtext.insert(END, text)

        except sr.UnknownValueError:
            messagebox.showerror("Error", "Sorry, could not understand the audio. Please speak clearly.")

        except sr.RequestError:
            messagebox.showerror("Error", "Internet connection problem.")

def save():
    outputfile = asksaveasfile(defaultextension= ".txt")
    if outputfile:
        outputfile.write(outputtext.get("1.0", END))
        outputfile.close()


label1 = Label(root, text = "Speech to Text! ", font = ("Arial", 35), background = "White", foreground= "black")
label1.place(x=375, y=50)

recordbutton = Button(root, text = "Click me to start recording!", font = ("Arial", 15), width= 20, command = translate)
recordbutton.place(x=60, y=120)

savebutton = Button(root, text = "Save as text", font = ("Arial", 15), width = 20, command = save)
savebutton.place(x=60, y= 180)

outputtext = Text(root, width = 60, height = 20)
outputtext.place(x=400, y=120)

root.mainloop()