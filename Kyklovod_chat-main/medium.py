from connect import conn
import os
import getpass
import time
import pyautogui
import random
import ctypes
import PIL
import struct

Vindus_control_bot = conn.Vindus_control_bot
get_user = getpass.getuser()


class medium_cl:

    def mouse(message):
        # Настройка параметров "троллинга"
        duration = 5  # Продолжительность работы скрипта в секундах
        speed_range = (10, 5)  # Диапазон скоростей движения курсора (в пикселях в секунду)
        amplitude = 50  # Амплитуда случайных колебаний
        pause_range = (0.05, 0.5)  # Диапазон пауз между перемещениями

        try:
            start_time = time.time()
            while time.time() - start_time < duration:
                # Случайное перемещение курсора
                x_offset = random.randint(-amplitude, amplitude)
                y_offset = random.randint(-amplitude, amplitude)
                speed = random.uniform(*speed_range)  # Случайная скорость
                pyautogui.moveRel(x_offset, y_offset, duration=1/speed)

                # Пауза
                time.sleep(random.uniform(*pause_range))

            

        except KeyboardInterrupt:
            Vindus_control_bot.send_message(message.from_user.id, "остановлен пользователем")
        except pyautogui.FailSafeException:
            Vindus_control_bot.send_message(message.from_user.id, "граница!")
        Vindus_control_bot.send_message(message.chat.id, "выполнено")

    @Vindus_control_bot.message_handler(func=lambda message: message.chat.id in waiting_for_wallpaper_image_reply, content_types=['photo'])
    def walpaper(message):

            print("ok")
            waiting_for_wallpaper_image_reply.add(message.chat.id)
            print("pizda")
            if (message!='walpaper🌆'):
            
                id = -1
                photo = message.photo[id]
                file_info = Vindus_control_bot.get_file(photo.file_id)
                downloaded_file = Vindus_control_bot.download_file(file_info.file_path)
                save_path = fr'C:\Users\{get_user}\image\image.jpg'
                with open(save_path, 'wb') as new_file:
                    new_file.write(downloaded_file)
                SPI_SETDESKWALLPAPER = 20
                ctypes.windll.user32.SystemParametersInfoW(SPI_SETDESKWALLPAPER, 0, save_path, 3)
                print("fff")
                
            
                print("fake")
            waiting_for_wallpaper_image_reply.remove(message.chat.id)

    def screenshot(message):
        screen = pyautogui.screenshot(fr"C:\Users\{get_user}\image\image.png")
        Vindus_control_bot.send_photo(message.chat.id, screen)
            
                
        
waiting_for_wallpaper_image_reply = set()


