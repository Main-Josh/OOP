class Anime:
    def __init__(self, title, genre, episodes):
        self.title = title
        self.genre = genre
        self.episodes = episodes

    def watch(self):
        print(f"Watching {self.title}... Enjoy the {self.genre} vibes!")

    def info(self):
        print(f"Title: {self.title}\nGenre: {self.genre}\nEpisodes: {self.episodes}")

class ShonenAnime(Anime):
    def __init__(self, title, episodes, main_character):
        super().__init__(title, "Shonen", episodes)
        self.main_character = main_character

    def special_move(self):
        print(f"{self.main_character} uses their ultimate special move!")

    def watch(self):
        print(f"Get ready for action-packed episodes of {self.title} starring {self.main_character}!")

class SliceOfLifeAnime(Anime):
    def __init__(self, title, episodes, setting):
        super().__init__(title, "Slice of Life", episodes)
        self.setting = setting

    def describe_setting(self):
        print(f"{self.title} is set in {self.setting}, showcasing everyday life moments.")

    def watch(self):
        print(f"Relax and enjoy the peaceful moments in {self.title}.")

usage
a1 = ShonenAnime("Naruto", 220, "Naruto Uzumaki")
a2 = SliceOfLifeAnime("Barakamon", 12, "a small Japanese village")

a1.info()
a1.watch()
a1.special_move()

a2.info()
a2.watch()
a2.describe_setting()
