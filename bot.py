# import asyncio
# import logging
# from aiogram import Bot, Dispatcher
# from aiogram.methods import DeleteWebhook
# from aiogram import types, F, Router
# from aiogram.types import Message
# from aiogram.filters import Command
# from aiogram.utils.keyboard import InlineKeyboardBuilder
# import pyautogui
# import subprocess
# import pygetwindow as gw
# import time
#
# logging.basicConfig(level=logging.INFO)
# bot = Bot(token='7990529621:AAEFOXtabqRqyTnWXTdTX7-t00HErJ7N1rk')
# dp = Dispatcher()
# router = Router()
# dp.include_router(router)
#
#
# async def send_menu(chat_id):
#     builder = InlineKeyboardBuilder()
#     button1 = types.InlineKeyboardButton(text='🌐 VPN', callback_data='vpn')
#     button2 = types.InlineKeyboardButton(text='🎮 Steam', callback_data='steam')
#     button3 = types.InlineKeyboardButton(text='🌏 Rdr', callback_data='rdr')
#     button4 = types.InlineKeyboardButton(text='🔃 Reboot', callback_data='reboot')
#     button5 = types.InlineKeyboardButton(text='📴 Shutdown', callback_data='shutdown')
#     button6 = types.InlineKeyboardButton(text='🔵 Vk.Play', callback_data='vk.play')
#     button7 = types.InlineKeyboardButton(text='🛜 Firefox', callback_data='firefox')
#     button8 = types.InlineKeyboardButton(text='🛜 Chrome', callback_data='chrome')
#     button9 = types.InlineKeyboardButton(text='🖱️ Logitech', callback_data='logitech')
#     button10 = types.InlineKeyboardButton(text='⏯️ Media', callback_data='media')
#     button11 = types.InlineKeyboardButton(text='⏯️ Media-Next', callback_data='media-next')
#     button12 = types.InlineKeyboardButton(text='🔊 Volume Up', callback_data='volume up')
#     button13 = types.InlineKeyboardButton(text='🔉 Volume Down', callback_data='volume down')
#     button14 = types.InlineKeyboardButton(text='🔇 Volume Mute', callback_data='volume mute')
#     button15 = types.InlineKeyboardButton(text='🗃️ Yandex Telemost', callback_data='yandex telemost')
#     button16 = types.InlineKeyboardButton(text='🎮 Warface', callback_data='warface')
#     builder.row(button1, button2, button3, button4)
#     builder.row(button5, button6, button7, button8)
#     builder.row(button9, button10, button11, button12)
#     builder.row(button13, button14, button15, button16)
#     await bot.send_message(chat_id, "Выберите действие:", reply_markup=builder.as_markup())
#
#
# async def menu_button(text, chat_id):
#     builder = InlineKeyboardBuilder()
#     button1 = types.InlineKeyboardButton(text='Menu', callback_data='menu')
#     builder.row(button1)
#     await bot.send_message(chat_id, text, reply_markup=builder.as_markup())
#
#
# @dp.message(Command('start'))
# async def cmd_start(message: types.Message):
#     chat_id = message.chat.id
#     await send_menu(chat_id)
#
#
# @dp.callback_query(F.data == 'vpn')
# async def cmd_vpn(callback: types.CallbackQuery):
#     subprocess.call(['D:\\впн\\VPNka\\client.exe'])
#     chat_id = callback.from_user.id
#     text = 'VPN запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'steam')
# async def cmd_steam(callback: types.CallbackQuery):
#     subprocess.call(['D:\\steam\\Steam.exe'])
#     chat_id = callback.from_user.id
#     text = 'Steam запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'rdr')
# async def cmd_rdr(callback: types.CallbackQuery):
#     subprocess.call(['E:\\rdr2\\Red Dead Redemption 2\\Launcher.exe'])
#     chat_id = callback.from_user.id
#     text = 'Rdr запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'menu')
# async def cmd_menu(callback: types.CallbackQuery):
#     chat_id = callback.from_user.id
#     await send_menu(chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == "reboot")
# async def cmd_restart(callback: types.CallbackQuery):
#     subprocess.call("shutdown /r /t 0", shell=True)
#     await callback.answer("ПК перезагружается ✅")
#
#
# @dp.callback_query(F.data == "shutdown")
# async def cmd_shutdown(callback: types.CallbackQuery):
#     subprocess.call("shutdown /s /t 0", shell=True)
#     await callback.answer("ПК выключается ✅")
#
#
# @dp.callback_query(F.data == 'vk.play')
# async def cmd_play(callback: types.CallbackQuery):
#     subprocess.call(['C:\\Users\\User\\AppData\\Local\\GameCenter\\GameCenter.exe'])
#     chat_id = callback.from_user.id
#     text = 'Vk.Play запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'firefox')
# async def cmd_firefox(callback: types.CallbackQuery):
#     subprocess.call(['C:\\Program Files\\Mozilla Firefox\\firefox.exe'])
#     chat_id = callback.from_user.id
#     text = 'Firefox запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'chrome')
# async def cmd_chrome(callback: types.CallbackQuery):
#     subprocess.call(['C:\Program Files\Google\Chrome\Application\chrome.exe'])
#     chat_id = callback.from_user.id
#     text = 'Chrome запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'logitech')
# async def cmd_logitech(callback: types.CallbackQuery):
#     subprocess.call(['C:\\Program Files\\LGHUB\\system_tray\\lghub_system_tray.exe'])
#     chat_id = callback.from_user.id
#     text = 'Logitech gpt запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'media')
# async def cmd_media_play(callback: types.CallbackQuery):
#     pyautogui.press('playpause')
#     await callback.answer("⏯️ Медиа")
#
#
# @dp.callback_query(F.data == 'media-next')
# async def cmd_media_next(callback: types.CallbackQuery):
#     pyautogui.press('nexttrack')
#     await callback.answer("⏭️ Следующий трек")
#
#
# @dp.callback_query(F.data == 'volume up')
# async def cmd_volume_up(callback: types.CallbackQuery):
#     chat_id = callback.from_user.id
#     pyautogui.press('volumeup')
#     text = 'Громкость увеличена 🔊'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'volume down')
# async def cmd_volume_down(callback: types.CallbackQuery):
#     chat_id = callback.from_user.id
#     pyautogui.press('volumedown')
#     text = 'Громкость уменьшена 🔉'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'volume mute')
# async def cmd_volume_mute(callback: types.CallbackQuery):
#     chat_id = callback.from_user.id
#     pyautogui.press('volumemute')
#     text = 'Звук отключен 🔇'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'yandex telemost')
# async def cmd_yandex(callback: types.CallbackQuery):
#     subprocess.call(['C:\\Users\\User\\AppData\\Local\\Programs\\Yandex\\YandexTelemost\\YandexTelemost.exe'])
#     chat_id = callback.from_user.id
#     text = 'Yandex Telemost запущен ✅'
#     await menu_button(text, chat_id)
#     await callback.answer()
#
#
# @dp.callback_query(F.data == 'warface')
# async def cmd_warface(callback: types.CallbackQuery):
#     subprocess.Popen(
#         r"C:\Users\User\AppData\Local\GameCenter\GameCenter.exe"
#     )
#
#     time.sleep(3)
#
#     for window in gw.getWindowsWithTitle('Warface'):
#         window.activate()
#         break
#
#     time.sleep(2)
#
#     x, y = 1381, 392
#     m, w = 2125, 210
#     pyautogui.click(x, y - 80)
#     pyautogui.click(m, w)
#
#     await callback.answer("Warface запускается ✅")
#
#     await menu_button()
#     await callback.answer()
#
#
# async def main():
#     await bot(DeleteWebhook(drop_pending_updates=True))
#     await dp.start_polling(bot)
#
#
# if __name__ == '__main__':
#     asyncio.run(main())
