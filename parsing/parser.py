import aiohttp
import bs4
import asyncio
from aiogram import Bot
from config import config

URL = "https://habr.com/ru/articles/"
id_posts = []

async def parsing_site(bot: Bot):
    while True:
        async with aiohttp.ClientSession() as session:
            async with session.get(URL) as response:
                html = await response.text()  # текстовый формат кода

        soup = bs4.BeautifulSoup(html, "html.parser")

        post = soup.find("article", class_="tm-articles-list__item") # код всего поста
        post_id = post["id"] # id поста
        title = post.find("a", class_="tm-title__link").text.strip() # заголовок поста
        description_div = post.find("div", class_=lambda x: x and "article-formatted-body" in str(x)) # взял все div с классом article-formatted-body

        description = ""
        if description_div: # если description_div не пустой
            # Находим первый параграф <p> внутри
            p_tag = description_div.find("p")
            if p_tag:
                description = p_tag.text.strip()
            else:
                # Если нет <p>, берем весь текст
                description = description_div.text.strip()[:200] + "..."

        url = "https://habr.com"+str(post.find("a", class_="tm-title__link")["href"].strip()) # ссылка на сам пост
        if post_id not in id_posts:
            for chanel in config.id_chanel:
                await bot.send_message(
                    chat_id=chanel,
                    text=(
                        "🔥 *НОВОСТЬ ДНЯ!*\n\n"
                        f"📰 *{title}*\n\n"
                        f"📝 {description}\n\n"
                        "──────────────\n"
                        f"🔗 [Читать полную статью]({url})"
                    ),
                    parse_mode="Markdown",
                    disable_web_page_preview=False
                )
                id_posts.append(post_id)
            print("Ожидаю следующего поста!")
        else:
            print("Новостей нет!")
        await asyncio.sleep(300) # 5 min