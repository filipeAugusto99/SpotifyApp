import requests
from bs4 import BeautifulSoup


URL = "https://www.letras.mus.br/playlists/311107/"

response = requests.get(URL)
website_html = response.text

soup = BeautifulSoup(website_html, "html.parser")
music_titles = soup.find_all(name="div", class_="songList-table-songName font --base --size16")

musics_name = [music.get_text(strip=True) for music in music_titles]

print(musics_name)

# date_to_travel = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD:")
#
#
# header ={
# "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
# }
#
