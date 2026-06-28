from dataclasses import dataclass


@dataclass
class Artista:
    ArtistId: int
    Name: str
    popol: int = 0

    def __hash__(self):
        return hash(self.ArtistId)

    def __eq__(self, other):
        return self.ArtistId == other.ArtistId