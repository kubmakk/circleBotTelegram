import os
import ffmpeg
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "TOKEN_KEY" 
OVERLAY_IMAGE_PATH = "overlay.png"

TARGET_SIZE = 480
TARGET_VBITRATE = '1000k'
TARGET_ABITRATE = '128k'


async def process_video_with_ffmpeg(input_path: str, output_path: str, overlay_path: str):
    """

    """
    try:
        probe = ffmpeg.probe(input_path)
        video_info = next((stream for stream in probe['streams'] if stream['codec_type'] == 'video'), None)
        if not video_info:
            print("Не удалось найти видеопоток в файле.")
            return False
        duration = float(video_info.get('duration', 0)) 

        main_video = ffmpeg.input(input_path)
        
        
        processed_video = (
            main_video.video
            .filter('crop', 'min(iw,ih)', 'min(iw,ih)')
            .filter('scale', TARGET_SIZE, TARGET_SIZE)
        )
        
        rotating_overlay = (
            ffmpeg.input(overlay_path, loop=1, t=duration)
            .filter('scale', TARGET_SIZE, TARGET_SIZE)
            .filter('rotate', angle='t*2*PI/10', fillcolor='none') 
        )
        
        final_video = ffmpeg.overlay(processed_video, rotating_overlay)

        stream = ffmpeg.output(
            final_video,
            main_video.audio,
            output_path,
            vcodec='libx264',
            acodec='aac',
            video_bitrate=TARGET_VBITRATE,
            audio_bitrate=TARGET_ABITRATE,
            pix_fmt='yuv420p',
        )

        ffmpeg.run(stream, overwrite_output=True, quiet=True)
        return True

    except Exception as e:
        print(f"Ошибка при обработке FFmpeg: {e}")
        if isinstance(e, ffmpeg.Error) and e.stderr:
             print(f"Детали ошибки FFmpeg: {e.stderr.decode('utf-8', errors='ignore')}")
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        'Привет! 👋\n'
        'Отправь мне любое видео или запиши кружок, и я добавлю вращающийся логотип.'
    )

async def handle_video_or_note(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.message
    media_object = None
    
    if message.video:
        media_object = message.video
    elif message.video_note:
        media_object = message.video_note

    if not media_object:
        return

    video_file_id = media_object.file_id
    file = await context.bot.get_file(video_file_id)

    input_filename = f"input_{video_file_id}.mp4"
    output_filename = f"processed_{video_file_id}.mp4"

    await message.reply_text('⏳ Начинаю обработку... Это может занять некоторое время.')

    try:
        await file.download_to_drive(input_filename)
        processing_successful = await process_video_with_ffmpeg(input_filename, output_filename, OVERLAY_IMAGE_PATH)

        if processing_successful:
            await message.reply_video_note(video_note=open(output_filename, 'rb'))
        else:
            await message.reply_text('❌ Не удалось обработать видео. Проверьте логи сервера.')

    except Exception as e:
        print(f"Произошла ошибка в общем обработчике: {e}")
        await message.reply_text('❌ Произошла неизвестная ошибка при обработке вашего видео.')
    finally:
        if os.path.exists(input_filename):
            os.remove(input_filename)
        if os.path.exists(output_filename):
            os.remove(output_filename)

def main() -> None:
    print("Запускаю бота...")
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    
    application.add_handler(MessageHandler(filters.VIDEO | filters.VIDEO_NOTE, handle_video_or_note))
    
    print("Бот запущен и готов к работе!")
    application.run_polling()

if __name__ == '__main__':
    main()