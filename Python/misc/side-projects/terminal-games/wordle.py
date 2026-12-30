import random

win = False
lives = 5


def main():
    words = [
        "about", "above", "actor", "acute", "admit", "adopt", "adult", "after", "again", "agent",
        "agree", "ahead", "alarm", "album", "alert", "alike", "alive", "allow", "alone", "along",
        "alter", "among", "anger", "angle", "angry", "apart", "apple", "apply", "arena", "argue",
        "arise", "array", "aside", "asset", "audio", "audit", "avoid", "award", "aware", "badly",
        "baker", "bases", "basic", "basis", "beach", "began", "begin", "begun", "being", "below",
        "bench", "berry", "birth", "black", "blade", "blame", "blank", "blast", "blend", "bless",
        "blind", "block", "blood", "board", "boast", "bonus", "boost", "booth", "bound", "brain",
        "brand", "brave", "bread", "break", "breed", "brief", "bring", "broad", "broke", "brown",
        "brush", "build", "built", "burst", "buyer", "cabin", "cable", "canal", "candy", "carry",
        "catch", "cause", "chain", "chair", "chart", "chase", "cheap", "check", "chest", "chief",
        "child", "china", "chose", "civil", "claim", "class", "clean", "clear", "click", "cliff",
        "climb", "clock", "close", "cloud", "coach", "coast", "color", "couch", "could", "count",
        "court", "cover", "craft", "crash", "crazy", "cream", "crime", "cross", "crowd", "crown",
        "curve", "cycle", "daily", "dance", "dated", "dealt", "death", "debut", "delay", "depth",
        "diary", "dirty", "doubt", "dozen", "draft", "drama", "drawn", "dream", "dress", "drill",
        "drink", "drive", "drove", "eager", "early", "earth", "eight", "elder", "elect", "elite",
        "empty", "enemy", "enjoy", "enter", "entry", "equal", "error", "event", "every", "exact",
        "exist", "extra", "faith", "false", "fancy", "fault", "favor", "feast", "fiber", "field",
        "fifth", "fifty", "fight", "final", "first", "flame", "flash", "fleet", "flesh", "float",
        "flood", "floor", "flour", "focus", "force", "forth", "forum", "found", "frame", "fresh"
    ]

    mystery_word = random.shuffle(words)

    while not win:
        answer = input(f"Try to guess the mysterious 5-letter word. You have {lives} lives left. ")

if __name__ == "__main__":
    main()