from customtkinter import *
from .qr_creator import *
from PIL import Image


class Window(CTk):
    def __init__(self):
        super().__init__()

        self.title("QR-App")
        self.geometry("400x700")
        self.resizable(False, False)
        self.attributes('-topmost', True)

        self.input_link_for_qr = CTkEntry(self, placeholder_text='Enter a link for the QR code.', width=400, font=("San Francisco", 16, 'bold'), corner_radius=0)
        self.input_link_for_qr.pack(side='top', pady=30)

        self.button_for_create_link = CTkButton(self, text='Create', font=("San Francisco", 16, 'bold'), command=self.create)
        self.button_for_create_link.pack(side='top')

        self.label_info = CTkLabel(self, text='', font=('San Francisco', 16, 'bold'))
        self.label_info.pack(side='top', pady=10)

    def create(self):
        url = self.input_link_for_qr.get()
        if url != '':
            if create_qrcode(url) == True:
                self.my_image = CTkImage(light_image=Image.open("my_qrcode.png"), size=(400, 400))
                self.image_label = CTkLabel(self, image=self.my_image, text="")
                self.image_label.pack(side='bottom', pady=20)
                self.label_info.configure(text='')
            else:
                self.label_info.configure(text='Error with your QR code.', text_color='red')
        else:
            self.label_info.configure(text='The link input field is empty.', text_color='red')