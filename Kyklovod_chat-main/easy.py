from connect import conn
import tkinter
import webbrowser
import PIL
import pyautogui
import getpass
import os

Vindus_control_bot = conn.Vindus_control_bot
get_user = getpass.getuser()

class easy_cl:
    @Vindus_control_bot.message_handler(func=lambda message: message.chat.id in waiting_for_password_length_reply, content_types=['text'])
    def vvod(message):
    
        Vindus_control_bot.send_message(message.chat.id, "хачара")
        error=None
        error = message.text
        waiting_for_password_length_reply.add(message.chat.id)
        if (error!='Сообщение💌'):

            root = tkinter.Tk()
            root.wm_attributes("-topmost", 1)
            root.withdraw()

            tkinter.messagebox.showerror('НЕ ДУРИ',error, parent=root)
            Vindus_control_bot.send_message(message.chat.id, "Вывод выполнен")
            waiting_for_password_length_reply.remove(message.chat.id)
            Vindus_control_bot.send_message(message.chat.id, "сообщение закрыто")

    @Vindus_control_bot.message_handler(func=lambda message: message.chat.id in waiting_for_site_reply, content_types=['text'])
    def site(message):

        waiting_for_site_reply.add(message.chat.id)
        error=None
        error = message.text
        if (error!='Сайт🌐'):
            url = message.text
            webbrowser.open(url, new=0, autoraise=True)
            Vindus_control_bot.send_message(message.chat.id, "ссылка открыта")
            waiting_for_site_reply.remove(message.chat.id)

    @Vindus_control_bot.message_handler(func=lambda message: message.chat.id in waiting_for_show_image_reply, content_types=['photo'])
    def image_show(message):
        try:
            waiting_for_show_image_reply.add(message.chat.id)
            photo = message.photo[-1]
            file_info = Vindus_control_bot.get_file(photo.file_id)
            downloaded_file = Vindus_control_bot.download_file(file_info.file_path)
            save_path = fr'C:\Users\{get_user}\image\image2.jpg'
            
            if (photo!='Фото🖼️'):
                with open(save_path, 'wb') as new_file:
                    new_file.write(downloaded_file)
                    image = PIL.Image.open(fr'C:\Users\{get_user}\image\image2.jpg')
                    image.show()
                waiting_for_show_image_reply.remove(message.chat.id)
        except:
            print("hui")

    



waiting_for_show_image_reply = set()
waiting_for_site_reply = set()
waiting_for_password_length_reply = set()