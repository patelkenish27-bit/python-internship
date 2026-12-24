class MusicPlayer:
    def play(self):
        print("Playing music")
class Spotify(MusicPlayer):
    def play(self):
        print("Playing music on Spotify")

s1 = Spotify()
s1.play()
