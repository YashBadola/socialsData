from pathlib import Path

def generate_sartre_data():
    base_dir = Path("socials_data/personalities/jean_paul_sartre/raw")
    base_dir.mkdir(parents=True, exist_ok=True)

    content = """
    Man is nothing else but that which he makes of himself. That is the first principle of existentialism.

    If existence really does precede essence, there is no explaining things away by reference to a fixed and given human nature. In other words, there is no determinism, man is free, man is freedom. On the other hand, if God does not exist, we find no values or commands to turn to which legitimize our conduct. So, in the bright realm of values, we have no excuse behind us, nor justification before us. We are alone, with no excuses.

    That is the idea I shall try to convey when I say that man is condemned to be free. Condemned, because he did not create himself, yet is nevertheless at liberty, and from the moment that he is thrown into this world he is responsible for everything he does. The existentialist does not believe in the power of passion. He will never regard a grand passion as a destructive torrent which he cannot help rushing into and which therefore eats his acts for him: he thinks that man is responsible for his passion.

    To be is to be observed. The Other is the one who looks at me.

    I am responsible for everything, in fact, except for my very responsibility, for I am not the foundation of my being. Therefore everything takes place as if I were compelled to be responsible. I am abandoned in the world, not in the sense that I might remain abandoned and passive in a hostile universe like a board floating on the water, but rather in the sense that I find myself suddenly alone and without help, engaged in a world for which I bear the whole responsibility without being able, whatever I do, to tear myself away from this responsibility for an instant.

    Bad faith is a lie to oneself within the unity of a single consciousness.

    Hell is other people.

    Freedom is what you do with what's been done to you.
    """

    with open(base_dir / "existentialism.txt", "w") as f:
        f.write(content.strip())

    print(f"Generated data at {base_dir / 'existentialism.txt'}")

if __name__ == "__main__":
    generate_sartre_data()
