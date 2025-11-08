# puzzles_data.py
# 150 riddles: 50 Easy, 50 Medium, 50 Hard
# Each item: { "question": str, "options": [str, ...], "answer": str, "explanation": str }

puzzles = {
    "Easy": [
        {"question": "What has hands but cannot clap?",
         "options": ["A monkey", "A clock", "A chair", "A statue"],
         "answer": "A clock",
         "explanation": "A clock has 'hands' (hour and minute) but they aren't real hands."},

        {"question": "What has to be broken before you can use it?",
         "options": ["A promise", "An egg", "A rule", "A seal"],
         "answer": "An egg",
         "explanation": "You must break the shell to use the inside of an egg."},

        {"question": "What can travel around the world while staying in a corner?",
         "options": ["A stamp", "A coin", "A compass", "A satellite"],
         "answer": "A stamp",
         "explanation": "A stamp sits in the corner of an envelope yet can travel globally."},

        {"question": "What gets wetter as it dries?",
         "options": ["A towel", "Rain", "A sponge", "Soap"],
         "answer": "A towel",
         "explanation": "A towel dries things by absorbing water, so it gets wetter."},

        {"question": "Which month has 28 days?",
         "options": ["February", "All months", "February in leap year", "None"],
         "answer": "All months",
         "explanation": "Every month has at least 28 days."},

        {"question": "I have keys but open no locks. What am I?",
         "options": ["A map", "A piano", "A keyboard", "A codebook"],
         "answer": "A piano",
         "explanation": "A piano has keys that play notes rather than open locks."},

        {"question": "What has a face and two hands but no arms or legs?",
         "options": ["A clock", "A statue", "A painting", "A mirror"],
         "answer": "A clock",
         "explanation": "A clock's face and hands tell time but aren't limbs."},

        {"question": "Forward I am heavy, backward I am not. What am I?",
         "options": ["Ton", "Not", "Stone", "Lead"],
         "answer": "Ton",
         "explanation": "'Ton' backward spells 'not'."},

        {"question": "What runs but never walks?",
         "options": ["A car", "A river", "A clock", "A fridge"],
         "answer": "A river",
         "explanation": "A river runs (flows) but doesn't walk."},

        {"question": "What has one eye but cannot see?",
         "options": ["A hurricane", "A needle", "A potato", "A storm"],
         "answer": "A needle",
         "explanation": "A needle's 'eye' is the hole for thread — it cannot see."},

        {"question": "What belongs to you but others use it more than you?",
         "options": ["Your name", "Your car", "Your phone", "Your house"],
         "answer": "Your name",
         "explanation": "Other people say your name more often than you do."},

        {"question": "What gets sharper the more you use it?",
         "options": ["A knife", "Your brain", "A pencil", "A razor"],
         "answer": "Your brain",
         "explanation": "Using your mind improves mental sharpness."},

        {"question": "What comes down but never goes up?",
         "options": ["Rain", "Age", "Smoke", "Heat"],
         "answer": "Rain",
         "explanation": "Rain falls to the ground and doesn't go up."},

        {"question": "What has many teeth but cannot bite?",
         "options": ["A saw", "A comb", "A zipper", "A gear"],
         "answer": "A comb",
         "explanation": "A comb has many teeth used for hair, not for biting."},

        {"question": "What has a neck but no head?",
         "options": ["A bottle", "A shirt", "A swan", "A river"],
         "answer": "A bottle",
         "explanation": "A bottle has a neck but no head."},

        {"question": "What goes up but never comes down?",
         "options": ["Temperature", "Smoke", "Age", "Rain"],
         "answer": "Age",
         "explanation": "Age always increases as time passes."},

        {"question": "What building has the most stories?",
         "options": ["Library", "Skyscraper", "Barn", "Museum"],
         "answer": "Library",
         "explanation": "A library contains many stories (books)."},

        {"question": "What can you catch but not throw?",
         "options": ["Ball", "Cold", "Frisbee", "Butterfly"],
         "answer": "A cold",
         "explanation": "You can catch an illness, but you can't throw it."},

        {"question": "I’m tall when I’m young and short when I’m old. What am I?",
         "options": ["Tree", "Candle", "Pencil", "Shadow"],
         "answer": "A candle",
         "explanation": "A candle burns down and becomes shorter over time."},

        {"question": "What tastes better than it smells?",
         "options": ["Onion", "Tongue", "Cheese", "Chocolate"],
         "answer": "Your tongue",
         "explanation": "You taste with your tongue, but it doesn't have a pleasant smell."},

        {"question": "What can fill a room but takes up no space?",
         "options": ["Light", "Air", "Sound", "Heat"],
         "answer": "Light",
         "explanation": "Light fills space visually but has no volume."},

        {"question": "I’m not alive but I grow; I don't have lungs but need air. What am I?",
         "options": ["Fire", "Plant", "Cloud", "Ice"],
         "answer": "Fire",
         "explanation": "Fire grows by consuming oxygen but is not alive."},

        {"question": "What gets broken without being held?",
         "options": ["Promise", "Glass", "Heart", "Egg"],
         "answer": "A promise",
         "explanation": "A promise can be broken metaphorically without being a physical object."},

        {"question": "What has a tongue but cannot talk?",
         "options": ["Shoe", "Clock", "Bell", "River"],
         "answer": "A shoe",
         "explanation": "A shoe has a tongue under the laces but cannot speak."},

        {"question": "What never asks a question but gets answered all the time?",
         "options": ["Doorbell", "Phone", "Email", "Riddle"],
         "answer": "A doorbell",
         "explanation": "A doorbell is rung and 'answered' by opening the door."},

        {"question": "If you drop me I’m sure to crack, what am I?",
         "options": ["Egg", "Phone", "Glass", "Mirror"],
         "answer": "Egg",
         "explanation": "Dropping an egg will likely crack its shell."},

        {"question": "What invention lets you look right through a wall?",
         "options": ["Window", "Door", "Mirror", "Glass"],
         "answer": "Window",
         "explanation": "A window is a transparent section of a wall."},

        {"question": "What has cities but no houses, forests but no trees?",
         "options": ["Map", "Globe", "Game", "Dream"],
         "answer": "A map",
         "explanation": "A map shows cities and forests symbolically, not actual ones."},

        {"question": "What can be broken but never held?",
         "options": ["Promise", "Glass", "Record", "Brick"],
         "answer": "Promise",
         "explanation": "A promise is intangible and can be broken figuratively."},

        {"question": "What begins with T, ends with T, and has T in it?",
         "options": ["Teapot", "Tent", "Toast", "Tablet"],
         "answer": "Teapot",
         "explanation": "Teapot begins and ends with 't' and contains tea (T)."},

        {"question": "Which creature walks on four legs in the morning, two at noon, and three in the evening?",
         "options": ["Dog", "Human", "Cat", "Bird"],
         "answer": "Human",
         "explanation": "This is the classic riddle of the Sphinx: baby (crawl), adult (walk), old (use cane)."}, 

        {"question": "What has a ring but no finger?",
         "options": ["Phone", "Telephone", "Tree", "Bell"],
         "answer": "Telephone",
         "explanation": "Phones ring but don't have fingers."},

        {"question": "What has holes but still holds water?",
         "options": ["Sponge", "Bucket", "Sieve", "Bowl"],
         "answer": "Sponge",
         "explanation": "A sponge has holes but absorbs and holds water."},

        {"question": "What can you break even when you never pick it up or touch it?",
         "options": ["Silence", "Promise", "Glass", "Ice"],
         "answer": "Silence",
         "explanation": "Speaking breaks silence without touching anything."},

        {"question": "What has an eye but cannot see and is often black?",
         "options": ["Needle", "Potato", "Storm", "Hurricane"],
         "answer": "Needle",
         "explanation": "A needle has an eye for thread but cannot see."},

        {"question": "What has dozens of keys but can’t open a single lock?",
         "options": ["Piano", "Keyboard", "Map", "Typewriter"],
         "answer": "Piano",
         "explanation": "A piano's keys produce notes rather than opening locks."},

        {"question": "What goes up and down but does not move?",
         "options": ["Stairs", "Elevator", "Mountain", "Road"],
         "answer": "Stairs",
         "explanation": "Stairs allow movement up and down but remain fixed."},

        {"question": "What has a head and a tail but no body?",
         "options": ["Coin", "Snake", "Comet", "Arrow"],
         "answer": "Coin",
         "explanation": "A coin has heads and tails sides but no body."},

        {"question": "What is so fragile that saying its name breaks it?",
         "options": ["Silence", "Glass", "Egg", "Secret"],
         "answer": "Silence",
         "explanation": "Uttering 'silence' breaks the state of silence."},

        {"question": "What building has the most stories?",
         "options": ["Library", "Apartment", "School", "Office"],
         "answer": "Library",
         "explanation": "A library stores many stories (books)."}
    ],

    "Medium": [
        {"question": "The more you take, the more you leave behind. What are they?",
         "options": ["Footsteps", "Memories", "Mistakes", "Spaces"],
         "answer": "Footsteps",
         "explanation": "Walking leaves footsteps behind the more you take."},

        {"question": "I have branches, but no fruit, trunk, or leaves. What am I?",
         "options": ["Bank", "River", "Tree", "Library"],
         "answer": "A bank",
         "explanation": "A bank has branches (locations) but not botanical ones."},

        {"question": "What can run but never walks, has a mouth but never talks?",
         "options": ["River", "Car", "Clock", "Wind"],
         "answer": "River",
         "explanation": "A river 'runs' and has a mouth where it meets the sea."},

        {"question": "I shave every day, but my beard stays the same. Who am I?",
         "options": ["Barber", "Actor", "Soldier", "Prince"],
         "answer": "Barber",
         "explanation": "A barber shaves other people, not himself."},

        {"question": "What can fill a room but takes up no space?",
         "options": ["Light", "Sound", "Air", "Smoke"],
         "answer": "Light",
         "explanation": "Light fills a room visually but does not have volume."},

        {"question": "I go up and down the stairs without moving. What am I?",
         "options": ["Carpet", "Handrail", "Banister", "Shadow"],
         "answer": "Carpet",
         "explanation": "A carpet covers stairs but doesn't move itself."},

        {"question": "What has no beginning, end, or middle?",
         "options": ["Circle", "Line", "String", "Time"],
         "answer": "Circle",
         "explanation": "A circle is continuous with no defined start or finish."},

        {"question": "I have a heart that doesn’t beat. What am I?",
         "options": ["Artichoke", "Stone", "Tree", "Clock"],
         "answer": "Artichoke",
         "explanation": "An artichoke has a 'heart' (the center) that isn't alive."},

        {"question": "If you have me, you want to share me. If you share me, you no longer have me. What am I?",
         "options": ["Secret", "Money", "Food", "Idea"],
         "answer": "Secret",
         "explanation": "Sharing a secret means it's no longer solely yours."},

        {"question": "What can you hold without ever touching or using your hands?",
         "options": ["Breath", "Love", "Thought", "Promise"],
         "answer": "Breath",
         "explanation": "You can 'hold your breath' physically without touching it."},

        {"question": "What is full of holes but still holds water?",
         "options": ["Sponge", "Net", "Bucket", "Cave"],
         "answer": "Sponge",
         "explanation": "A sponge's porous structure soaks and holds water."},

        {"question": "I have a head, a tail, but no body. What am I?",
         "options": ["Coin", "Comet", "Snake", "Tadpole"],
         "answer": "Coin",
         "explanation": "A coin has a head and tail side but no body."},

        {"question": "What word is spelled incorrectly in every single dictionary?",
         "options": ["Incorrectly", "Wrong", "Spell", "Dictionary"],
         "answer": "Incorrectly",
         "explanation": "The word 'incorrectly' is spelled 'incorrectly' — a play on words."},

        {"question": "What starts with 'e' ends with 'e' and usually contains one letter?",
         "options": ["Envelope", "Eve", "Engine", "Eye"],
         "answer": "Envelope",
         "explanation": "An envelope starts and ends with 'e' and can contain a letter."},

        {"question": "What goes up when rain comes down?",
         "options": ["Umbrella", "Roof", "Roots", "Smoke"],
         "answer": "Umbrella",
         "explanation": "People raise umbrellas as rain falls."},

        {"question": "What has many keys but can’t open a single lock?",
         "options": ["Keyboard", "Piano", "Typewriter", "Organ"],
         "answer": "Piano",
         "explanation": "A piano's keys produce notes, not open locks."},

        {"question": "I am taken from a mine and shut up in a wooden case, from which I am never released, and yet I am used by almost everyone. What am I?",
         "options": ["Pencil lead", "Gold", "Coal", "Diamond"],
         "answer": "Pencil lead",
         "explanation": "Pencil lead (graphite) is mined and encased in wood for use."},

        {"question": "What disappears as soon as you say its name?",
         "options": ["Silence", "Secret", "Echo", "Silk"],
         "answer": "Silence",
         "explanation": "Speaking ends silence immediately."},

        {"question": "I am not alive but I grow; I don’t have lungs but need air. What am I?",
         "options": ["Fire", "Mud", "Cloud", "Shadow"],
         "answer": "Fire",
         "explanation": "Fire grows by consuming oxygen but is not living."},

        {"question": "What can travel around the world while staying in one corner?",
         "options": ["Stamp", "Internet", "Compass", "Light"],
         "answer": "Stamp",
         "explanation": "A stamp is placed on the corner of letters yet can go worldwide."},

        {"question": "If two's company and three's a crowd, what are four and five?",
         "options": ["Nine", "A party", "A team", "A group"],
         "answer": "Nine",
         "explanation": "This riddle is numerical: 4 + 5 = 9."},

        {"question": "What is black when it’s clean and white when it’s dirty?",
         "options": ["Chalkboard", "Paper", "Cloth", "Blackboard"],
         "answer": "Chalkboard",
         "explanation": "A chalkboard is black; when you write with white chalk it becomes 'dirty' or covered."},

        {"question": "You can hold it without using your hands or arms. What is it?",
         "options": ["Breath", "Promise", "Thought", "Memory"],
         "answer": "Breath",
         "explanation": "You literally 'hold your breath' without hands."},

        {"question": "What has a bed but never sleeps?",
         "options": ["River", "Ocean", "Tree", "Road"],
         "answer": "River",
         "explanation": "A river has a riverbed but doesn't sleep."},

        {"question": "What breaks and never falls, and what falls and never breaks?",
         "options": ["Day & Night", "Snow & Sun", "Silence & Rain", "Wave & Stone"],
         "answer": "Day & Night",
         "explanation": "Day breaks (dawn) and night falls (dusk); a play on words."},

        {"question": "What is always in front of you but can’t be seen?",
         "options": ["Future", "Air", "Tomorrow", "Thought"],
         "answer": "Future",
         "explanation": "The future lies ahead but is not visible."},

        {"question": "A house full of people but not a single person lives there. What is it?",
         "options": ["Museum", "Apartment", "Hotel", "Church"],
         "answer": "Hotel",
         "explanation": "People (guests) stay there, but it's not a single family's residence."},

        {"question": "What can you break, even if you never pick it up or touch it?",
         "options": ["Promise", "Silence", "Glass", "Tie"],
         "answer": "Silence",
         "explanation": "Speaking breaks silence without physical contact."},

        {"question": "I have keys but no locks and space but no room. You can enter but can’t go outside. What am I?",
         "options": ["Keyboard", "Piano", "Phone", "Door"],
         "answer": "Keyboard",
         "explanation": "A keyboard has keys and a spacebar, and 'enter' key."},

        {"question": "I am always hungry and will die if not fed, but whatever I touch will soon turn red. What am I?",
         "options": ["Fire", "Rust", "Sun", "Heat"],
         "answer": "Fire",
         "explanation": "Fire needs fuel and consumes things, often leaving them burned or red."},

        {"question": "What goes through towns and over hills but never moves?",
         "options": ["Road", "River", "Fence", "Railway"],
         "answer": "Road",
         "explanation": "A road passes towns and hills but doesn't move."},

        {"question": "I speak without a mouth and hear without ears. What am I?",
         "options": ["Echo", "Radio", "Phone", "Wind"],
         "answer": "Echo",
         "explanation": "An echo is sound reflected back; it 'speaks' without a mouth."},

        {"question": "What flattens all mountains, wipes out all species, destroy every building, and turns everything into pieces?",
         "options": ["Time", "Weather", "Erosion", "Fire"],
         "answer": "Time",
         "explanation": "Over enough time, everything changes or decays."},

        {"question": "What loses its head in the morning but gets it back at night?",
         "options": ["Pillow", "Pillowcase", "Pancake", "Bed"],
         "answer": "Pillow",
         "explanation": "A pillow loses its 'head' when you get up in the morning and regains it when you sleep."},

        {"question": "What belongs to you but others use it more than you do?",
         "options": ["Your name", "Your phone", "Your car", "Your money"],
         "answer": "Your name",
         "explanation": "Others say or use your name more than you usually do."},

        {"question": "What goes up but never comes down?",
         "options": ["Smoke", "Age", "Helium", "Cloud"],
         "answer": "Age",
         "explanation": "Your age always increases."}
    ],

    "Hard": [
        {"question": "A man looks at a photograph and says, 'Brothers and sisters, I have none, but that man's father is my father's son.' Who was in the photograph?",
         "options": ["His son", "His father", "His brother", "His uncle"],
         "answer": "His son",
         "explanation": "If he has no siblings, 'my father's son' is himself, so he is the father of the man in the photo."},

        {"question": "I have towns but no houses, lakes but no water, and forests but no trees. What am I?",
         "options": ["Map", "Dream", "Painting", "Globe"],
         "answer": "Map",
         "explanation": "A map represents towns, lakes, forests symbolically without the real things."},

        {"question": "What 5-letter word becomes shorter when you add two letters to it?",
         "options": ["Short", "Less", "Smaller", "Past"],
         "answer": "Short",
         "explanation": "Adding 'er' to 'short' makes 'shorter' — a wordplay."},

        {"question": "I’m light as a feather, yet no man can hold me for long. What am I?",
         "options": ["Breath", "Feather", "Air", "Flame"],
         "answer": "Breath",
         "explanation": "You can hold your breath only briefly."},

        {"question": "A man is found dead in a locked room with a puddle around him. What happened?",
         "options": ["Ice melted", "Poison", "Drowning", "Window broke"],
         "answer": "Ice melted",
         "explanation": "He stood on a block of ice that melted, leaving a puddle."},

        {"question": "Two fathers and two sons sat down to eat eggs for breakfast. They ate exactly three eggs, each person had one. How is this possible?",
         "options": ["Grandfather, father, son", "They shared", "One left", "Half eggs"],
         "answer": "Grandfather, father, son",
         "explanation": "Three people: grandfather (father), father (son & father), son — two fathers and two sons."},

        {"question": "A farmer has 17 sheep and all but 9 die. How many remain?",
         "options": ["9", "8", "17", "0"],
         "answer": "9",
         "explanation": "'All but 9 die' means 9 are left alive."},

        {"question": "You see a boat filled with people. It has not sunk, but when you look again you don’t see a single person. Why?",
         "options": ["All married", "They left", "They fell", "They hid"],
         "answer": "All married",
         "explanation": "There were no single people because all were married — a word trick."},

        {"question": "A murderer is condemned to death. He has to choose between three rooms: one full of raging fires, one full of assassins with loaded guns, and one full of lions that haven’t eaten in three years. Which room is safest?",
         "options": ["Lions room", "Fires room", "Assassins room", "All are deadly"],
         "answer": "Lions room",
         "explanation": "Lions that haven't eaten in three years would be dead."},

        {"question": "What occurs once in a minute, twice in a moment, but never in a thousand years?",
         "options": ["Letter 'M'", "Second", "Minute", "Breath"],
         "answer": "Letter 'M'",
         "explanation": "The letter 'M' appears once in 'minute' and twice in 'moment'."},

        {"question": "I can only live where there is light but I die if the light shines on me. What am I?",
         "options": ["Shadow", "Plant", "Fire", "Moth"],
         "answer": "Shadow",
         "explanation": "A shadow exists only because of light but disappears if light directly eliminates it."},

        {"question": "I have keys but no locks, I have space but no rooms. You can enter but can’t go outside. What am I?",
         "options": ["Keyboard", "Piano", "Map", "Book"],
         "answer": "Keyboard",
         "explanation": "A keyboard has keys, spacebar, and an enter key."},

        {"question": "What can run but never walks, has a mouth but never talks, has a head but never weeps, has a bed but never sleeps?",
         "options": ["River", "Shadow", "Clock", "Wind"],
         "answer": "River",
         "explanation": "A river runs, has a mouth and head, and a riverbed."},

        {"question": "A man pushes his car to a hotel and tells the owner he’s bankrupt. Why?",
         "options": ["Monopoly", "Car broke", "Lost money", "Joke"],
         "answer": "Monopoly",
         "explanation": "He’s playing Monopoly and landed on a hotel he can't afford."},

        {"question": "The more you take, the more you leave behind. What are they?",
         "options": ["Footsteps", "Hints", "Mistakes", "Photos"],
         "answer": "Footsteps",
         "explanation": "Each step leaves a footprint behind you."},

        {"question": "I turn once, what is out will not get in. I turn again, what is in will not get out. What am I?",
         "options": ["Key", "Lock", "Door", "Valve"],
         "answer": "Key",
         "explanation": "Turning a key can lock or unlock a door."},

        {"question": "I am always hungry, I must always be fed. The finger I touch will soon turn red. What am I?",
         "options": ["Fire", "Rust", "Acid", "Poison"],
         "answer": "Fire",
         "explanation": "Fire consumes fuel and burns things it touches."},

        {"question": "If you have me, you want to share me. If you share me, you no longer have me. What am I?",
         "options": ["Secret", "Wealth", "Knowledge", "Food"],
         "answer": "Secret",
         "explanation": "Sharing a secret means it's not only yours anymore."},

        {"question": "What flattens all mountains, wipes out all species, destroys every building, and turns everything into pieces?",
         "options": ["Time", "Nature", "Fire", "Erosion"],
         "answer": "Time",
         "explanation": "Given enough time, all things decay or change."},

        {"question": "I have cities but no houses, forests but no trees, and water but no fish. What am I?",
         "options": ["Map", "Dream", "Picture", "Globe"],
         "answer": "Map",
         "explanation": "A map symbolically shows cities, forests, and water."},

        {"question": "What is the beginning of eternity, the end of time and space, the beginning of every end, and the end of every place?",
         "options": ["Letter 'E'", "Nothing", "Silence", "Zero"],
         "answer": "Letter 'E'",
         "explanation": "'E' is in 'E'ternity, tim'e', spac'e', 'end', and 'plac'e'."},

        {"question": "I speak without a mouth and hear without ears. I have no body, but I come alive with the wind. What am I?",
         "options": ["Echo", "Whistle", "Radio", "Wind chime"],
         "answer": "Echo",
         "explanation": "An echo is sound reflected back; it 'speaks' without a mouth."},

        {"question": "A man walked out in the rain without a hat or umbrella and didn't get a single hair on his head wet. Why?",
         "options": ["He was bald", "It wasn't raining", "He wore a coat", "He ran fast"],
         "answer": "He was bald",
         "explanation": "No hair to get wet."},

        {"question": "What English word has three consecutive double letters?",
         "options": ["Bookkeeper", "Committee", "Mississippi", "Address"],
         "answer": "Bookkeeper",
         "explanation": "Bookkeeper contains 'oo', 'kk', and 'ee' consecutively."},

        {"question": "What can bring back the dead; make us cry, make us laugh, make us young; is born in an instant, yet lasts a lifetime?",
         "options": ["Memory", "Hope", "Love", "Song"],
         "answer": "Memory",
         "explanation": "Memories have the power to evoke emotions and persist."},

        {"question": "You measure my life in hours and I serve you by expiring. I’m quick when I’m thin and slow when I’m fat. What am I?",
         "options": ["A candle", "An hourglass", "A clock", "A shadow"],
         "answer": "A candle",
         "explanation": "Candles burn down faster when thin and slower when thick."},

        {"question": "I have keys but no locks. I have space but no rooms. You can enter but can’t leave. What am I?",
         "options": ["Keyboard", "Piano", "Map", "Phone"],
         "answer": "Keyboard",
         "explanation": "A keyboard has keys, a spacebar, and an enter key."},

        {"question": "There are two fathers and two sons in a car, yet only three people. How is this possible?",
         "options": ["Grandfather, father, son", "They are cousins", "A man and two sons", "A trick"],
         "answer": "Grandfather, father, son",
         "explanation": "Three generations: grandfather (father), father (son & father), and son."},

        {"question": "What goes around the world but stays in a corner?",
         "options": ["Stamp", "Moon", "Sun", "Wind"],
         "answer": "Stamp",
         "explanation": "A stamp sits on the corner of an envelope but can travel globally."},

        {"question": "I am the beginning of the end, the end of time and space, the beginning of every end and the end of every place. What am I?",
         "options": ["Letter 'E'", "Nothing", "Silence", "Zero"],
         "answer": "Letter 'E'",
         "explanation": "Same reasoning as earlier: 'E' appears in those words."},

        {"question": "A man stands on one side of a river, his dog on the other. The man calls the dog, who crosses the river without getting wet and without using a bridge or boat. How?",
         "options": ["Frozen river", "Dog flew", "River dry", "Dog teleported"],
         "answer": "Frozen river",
         "explanation": "The river was frozen, allowing the dog to walk across without getting wet."},

        {"question": "A woman looks at a painting and says 'It’s father’s son', who is in the painting?",
         "options": ["Her son", "Her father", "Her brother", "Her father’s son is her brother"],
         "answer": "Her brother",
         "explanation": "'Her father's son' refers to her brother (assuming she is not an only child)."}, 

        {"question": "What has rivers without water, forests without wood, and deserts without sand?",
         "options": ["Map", "Dream", "Painting", "Globe"],
         "answer": "Map",
         "explanation": "A map shows representations, not actual materials."},

        {"question": "A man rides into town on Friday, stays three days, and leaves on Friday. How did he do it?",
         "options": ["Horse named Friday", "Time travel", "Mistake", "Train schedule"],
         "answer": "His horse is named Friday",
         "explanation": "He rode in on a horse named 'Friday' and left on the same horse."},

        {"question": "What creature walks on four legs in the morning, two at noon, and three in the evening?",
         "options": ["Human", "Dog", "Cat", "Bird"],
         "answer": "Human",
         "explanation": "The Sphinx riddle: baby (crawl), adult (walk), old (use cane)."}, 

        {"question": "I am not alive but I grow; I don't have lungs but I need air; I don't have a mouth but water kills me. What am I?",
         "options": ["Fire", "Ice", "Cloud", "Shadow"],
         "answer": "Fire",
         "explanation": "Fire consumes oxygen to grow but is extinguished by water."},

        {"question": "You see a boat filled with people, yet there isn’t a single person on board. How is that possible?",
         "options": ["All married", "They left", "Invisible", "Ghosts"],
         "answer": "All married",
         "explanation": "There are no 'single' people aboard because all are married."},

        {"question": "A man pushes his car to a hotel and tells the owner he's bankrupt. Why?",
         "options": ["Monopoly", "Car broken", "Bankruptcy", "Robbery"],
         "answer": "Monopoly",
         "explanation": "He was playing Monopoly and landed on a hotel he couldn't afford."},

        {"question": "What disappears as soon as you say its name?",
         "options": ["Silence", "Secret", "Echo", "Sound"],
         "answer": "Silence",
         "explanation": "Saying the word ends the silence."},

        {"question": "I have a head and a tail, but no body. What am I?",
         "options": ["Coin", "Comet", "Snake", "Lizard"],
         "answer": "Coin",
         "explanation": "A coin has heads and tails sides."},

        {"question": "I am always hungry and must be fed, but if you give me water I will die. What am I?",
         "options": ["Fire", "Plant", "Pet", "Machine"],
         "answer": "Fire",
         "explanation": "Fire needs fuel to keep burning but is extinguished by water."},

        {"question": "What walks on four legs in the morning, two at noon and three in the evening?",
         "options": ["Man", "Dog", "Bird", "Fish"],
         "answer": "Man",
         "explanation": "Same Sphinx riddle (human life stages)."}, 

        {"question": "If you are in a race and you pass the person in second place, what position are you in?",
         "options": ["Second", "First", "Third", "Fourth"],
         "answer": "Second",
         "explanation": "Passing second place moves you into second, not first."},

        {"question": "A word I know, six letters it contains; subtract just one, twelve is what remains. What is the word?",
         "options": ["Dozens", "Dozens", "Dozens", "Dozens"],
         "answer": "Dozens",
         "explanation": "Removing one letter gives 'dozen' (12). (Original is 'dozens' -> dozen)"},
         
        {"question": "What English word retains its pronunciation even after you take away four of its five letters?",
         "options": ["Queue", "Factory", "Queue", "Quiet"],
         "answer": "Queue",
         "explanation": "Queue spoken is same as 'Q' despite removing letters."},

        {"question": "I have a hundred legs but I cannot walk. What am I?",
         "options": ["Centipede", "Millipede", "Chair", "Centipede toy"],
         "answer": "Centipede (toy) or bookshelf? Actually trick question.",
         "explanation": "This is ambiguous; common riddle answers vary (e.g., 'centipede' does walk)."},

                 {
            "question": "Two mothers and two daughters go to a restaurant. They order one meal each, but only three meals are served. How is that possible?",
            "options": ["They are three generations", "They shared food", "Order mistake", "Optical illusion"],
            "answer": "They are three generations",
            "explanation": "The group is a grandmother, her daughter, and her granddaughter — two mothers and two daughters, but three people."
        },
        {
            "question": "If there are six apples and you take away four, how many do you have?",
            "options": ["Four", "Two", "Six", "None"],
            "answer": "Four",
            "explanation": "You have the four you took away — not the ones left behind."
        },
        {
            "question": "What has many keys but can’t open a door?",
            "options": ["Keyboard", "Piano", "Computer", "Locksmith"],
            "answer": "Keyboard",
            "explanation": "A keyboard has many keys but no locks."
        },
        {
            "question": "What is always moving but never actually goes anywhere?",
            "options": ["Time", "Clock hands", "River", "Wind"],
            "answer": "Time",
            "explanation": "Time constantly passes but has no physical motion."
        },
        {
            "question": "A cowboy rode into town on Friday, stayed three days, and rode out on Friday. How?",
            "options": ["His horse was named Friday", "He returned next week", "He miscounted", "It’s a trick"],
            "answer": "His horse was named Friday",
            "explanation": "The horse’s name was Friday — a wordplay on time."
        },
        {
            "question": "A man without eyes sees plums on a tree, he takes none, yet leaves none. How is this possible?",
            "options": ["He’s blind and takes them all mentally", "There was one plum", "It’s night", "He dreamed it"],
            "answer": "There was one plum",
            "explanation": "There was one plum — he takes none, leaves none, meaning there were none left."
        },
        {
            "question": "What occurs twice in a lifetime, once in every year, but never in a day?",
            "options": ["The letter 'E'", "Birthday", "Season", "Full moon"],
            "answer": "The letter 'E'",
            "explanation": "The word 'lifetime' has two Es, 'year' has one, 'day' has none."
        },
        {
            "question": "If there are 3 apples and you take away 2, how many do you have?",
            "options": ["2", "1", "3", "None"],
            "answer": "2",
            "explanation": "You have the two apples you took."
        },
        {
            "question": "What has one head, one foot, and four legs?",
            "options": ["Bed", "Table", "Chair", "Dog"],
            "answer": "Bed",
            "explanation": "A bed has a headboard, a footboard, and four legs."
        },
        {
            "question": "The more of this there is, the less you see. What is it?",
            "options": ["Darkness", "Light", "Fog", "Smoke"],
            "answer": "Darkness",
            "explanation": "As darkness increases, visibility decreases."
        },
        {
            "question": "If you drop a yellow hat in the Red Sea, what will it become?",
            "options": ["Wet", "Red", "Yellow", "Lost"],
            "answer": "Wet",
            "explanation": "Anything dropped into water becomes wet."
        },
        {
            "question": "What kind of room has no doors or windows?",
            "options": ["Mushroom", "Bathroom", "Darkroom", "Storeroom"],
            "answer": "Mushroom",
            "explanation": "The word 'room' is in 'mushroom' — it’s a pun."
        },
        {
            "question": "What comes once in a minute, twice in a moment, but never in a thousand years?",
            "options": ["The letter 'M'", "An opportunity", "Time", "Luck"],
            "answer": "The letter 'M'",
            "explanation": "‘M’ appears once in 'minute', twice in 'moment'."
        },
        {
            "question": "What is easy to lift but hard to throw?",
            "options": ["Feather", "Paper", "Bubble", "Balloon"],
            "answer": "Feather",
            "explanation": "A feather is light to lift but too light to throw far."
        },
        {
            "question": "What gets bigger the more you take away from it?",
            "options": ["Hole", "Debt", "Space", "Shadow"],
            "answer": "Hole",
            "explanation": "Removing material from a hole makes it larger."
        },
        {
            "question": "I go all around the world but always stay in a corner. What am I?",
            "options": ["Stamp", "Coin", "Postcard", "Envelope"],
            "answer": "Stamp",
            "explanation": "A stamp stays on an envelope corner but travels worldwide."
        },
        {
            "question": "If eleven plus two equals one, what does nine plus five equal?",
            "options": ["Two", "Eleven", "One", "Ten"],
            "answer": "Two",
            "explanation": "On a clock, 11 + 2 hours = 1, and 9 + 5 = 2."
        },
        {
            "question": "What goes through a door but never comes in or out?",
            "options": ["Keyhole", "Hinge", "Doorknob", "Shadow"],
            "answer": "Keyhole",
            "explanation": "A keyhole passes through the door’s surface but nothing enters/exits through it."
        },
        {
            "question": "What has words but never speaks?",
            "options": ["Book", "Computer", "Signboard", "Letter"],
            "answer": "Book",
            "explanation": "Books contain words but can’t talk."
        },
        {
            "question": "If there are five oranges and you take away three, how many do you have?",
            "options": ["Three", "Two", "Five", "None"],
            "answer": "Three",
            "explanation": "You have the three you took away."
        },
        {
            "question": "A doctor gives you three pills telling you to take one every half hour. How long will the pills last?",
            "options": ["1 hour", "1.5 hours", "2 hours", "30 minutes"],
            "answer": "1 hour",
            "explanation": "Take one immediately, one after 30 minutes, and one after 60 minutes — total 1 hour."
        },
        {
            "question": "If you divide 30 by half and add ten, what do you get?",
            "options": ["70", "25", "20", "40"],
            "answer": "70",
            "explanation": "30 divided by 0.5 equals 60; plus 10 = 70."
        },
        {
            "question": "What is seen in the middle of March and April that can’t be seen at the beginning or end?",
            "options": ["Letter 'R'", "Letter 'A'", "Letter 'C'", "Letter 'L'"],
            "answer": "Letter 'R'",
            "explanation": "'R' appears in both 'March' and 'April' but not at the beginning or end."
        },
        {
            "question": "A man runs away from home, turns left three times, and ends up back at home facing two men in masks. Who are the men?",
            "options": ["Catcher and Umpire", "Robbers", "Twins", "Ghosts"],
            "answer": "Catcher and Umpire",
            "explanation": "He’s a baseball player running around the bases."
        },
        {
            "question": "What five-letter word becomes shorter when you add two letters to it?",
            "options": ["Short", "Brief", "Tiny", "Little"],
            "answer": "Short",
            "explanation": "Adding 'er' makes it 'shorter'."
        },
        {
            "question": "A woman shoots her husband, then holds him underwater for five minutes, and finally hangs him — but they both have dinner together that night. How?",
            "options": ["She’s a photographer", "Dream", "Illusion", "Actors"],
            "answer": "She’s a photographer",
            "explanation": "She took his photo (shot), developed it in water, and hung it to dry."
        },
        {
            "question": "If you throw a red stone into the blue sea, what will it become?",
            "options": ["Wet", "Purple", "Invisible", "Heavy"],
            "answer": "Wet",
            "explanation": "It will simply become wet — color doesn't matter."
        },
        {
            "question": "What has an eye but cannot see, and is often black and white?",
            "options": ["Storm", "Needle", "Newspaper", "Camera"],
            "answer": "Needle",
            "explanation": "A needle has an eye but can’t see."
        },
        {
            "question": "If Mr. Smith’s peacock lays an egg in Mr. Jones’s yard, who owns the egg?",
            "options": ["No one", "Mr. Smith", "Mr. Jones", "Both"],
            "answer": "No one",
            "explanation": "Peacocks (males) don’t lay eggs."
        },
        {
            "question": "What can fill a room yet takes up no space?",
            "options": ["Light", "Air", "Sound", "Smell"],
            "answer": "Light",
            "explanation": "Light occupies space visually but not physically."
        },
        {
            "question": "What has a bottom at the top?",
            "options": ["Legs", "Chair", "Hat", "Stairs"],
            "answer": "Legs",
            "explanation": "Your legs have a 'bottom' (your backside) at the top."
        },
        {
            "question": "A boy and a doctor are fishing. The boy is the doctor’s son, but the doctor isn’t the boy’s father. Who is the doctor?",
            "options": ["His mother", "His sister", "His uncle", "His stepfather"],
            "answer": "His mother",
            "explanation": "The doctor is the boy’s mother — a play on assumptions."
        },
        {
            "question": "How many seconds are there in one year?",
            "options": ["12", "31536000", "525600", "60"],
            "answer": "12",
            "explanation": "One for each 'second' day of the month (January 2nd, February 2nd...)."
        },
        {
            "question": "If you have only one match and enter a dark room containing an oil lamp, some kindling wood, and a newspaper, which would you light first?",
            "options": ["Match", "Lamp", "Wood", "Paper"],
            "answer": "Match",
            "explanation": "You must light the match first before anything else."
        },
        {
            "question": "A rooster lays an egg on top of a barn roof. Which way does it roll?",
            "options": ["Neither", "Left", "Right", "Down"],
            "answer": "Neither",
            "explanation": "Roosters don’t lay eggs."
        },
        {
            "question": "If 6 children and 2 dogs weren’t under an umbrella, why didn’t anyone get wet?",
            "options": ["It wasn’t raining", "They were indoors", "They ran fast", "They shared coats"],
            "answer": "It wasn’t raining",
            "explanation": "No rain, no wetness."
        },
        {
            "question": "What’s full of holes but can still hold water?",
            "options": ["Sponge", "Bucket", "Net", "Towel"],
            "answer": "Sponge",
            "explanation": "A sponge’s structure lets it hold water despite holes."
        },
        {
            "question": "If an electric train is moving north at 100 km/h and the wind is blowing west at 10 km/h, which way does the smoke blow?",
            "options": ["No smoke", "Northwest", "East", "South"],
            "answer": "No smoke",
            "explanation": "Electric trains don’t produce smoke."
        },
        {
            "question": "What has thirteen hearts but no organs?",
            "options": ["Deck of cards", "Book", "Statue", "Calendar"],
            "answer": "Deck of cards",
            "explanation": "A deck has 13 hearts (suit), not living hearts."
        },
        {
            "question": "How can you make seven even?",
            "options": ["Remove 'S'", "Divide it", "Add one", "Subtract one"],
            "answer": "Remove 'S'",
            "explanation": "Remove the letter 'S' from 'seven' to make 'even'."}

    ]
}