"""Fast liste af fiktive opskrifter. Ingen database, ingen eksternt API —
bare rådata som RecipeService matcher brugerens ingredienser imod."""

RECIPE_CATALOG = [
    {
        "title": "Æggekage",
        "ingredients": ["æg", "mel", "mælk", "salt"],
        "instructions": ["Pisk æg, mel og mælk sammen", "Steg på panden ved svag varme", "Krydr med salt"],
    },
    {
        "title": "Pandekager",
        "ingredients": ["mel", "mælk", "æg", "sukker"],
        "instructions": ["Bland mel, mælk, æg og sukker til en jævn dej", "Steg pandekager på panden", "Server med syltetøj"],
    },
    {
        "title": "Tomatsuppe",
        "ingredients": ["tomat", "løg", "hvidløg", "bouillon"],
        "instructions": ["Svits løg og hvidløg", "Tilsæt tomat og bouillon", "Lad simre i 15 minutter og blend"],
    },
    {
        "title": "Pasta med tomatsauce",
        "ingredients": ["pasta", "tomat", "hvidløg", "olivenolie"],
        "instructions": ["Kog pastaen", "Svits hvidløg i olivenolie", "Tilsæt tomat og lad simre", "Vend pasta i saucen"],
    },
    {
        "title": "Grøntsagssuppe",
        "ingredients": ["gulerod", "kartoffel", "løg", "bouillon"],
        "instructions": ["Skær grøntsagerne i tern", "Kog dem møre i bouillon", "Smag til med salt og peber"],
    },
    {
        "title": "Omelet med ost",
        "ingredients": ["æg", "ost", "smør"],
        "instructions": ["Pisk æggene", "Smelt smør på panden", "Hæld æg på, drys med ost og fold sammen"],
    },
    {
        "title": "Ristet brød med avocado",
        "ingredients": ["brød", "avocado", "salt", "citron"],
        "instructions": ["Rist brødet", "Mos avocado med citron og salt", "Smør på brødet"],
    },
    {
        "title": "Kartoffelmos",
        "ingredients": ["kartoffel", "mælk", "smør", "salt"],
        "instructions": ["Kog kartoflerne møre", "Mos med mælk og smør", "Smag til med salt"],
    },
    {
        "title": "Kylling i karry",
        "ingredients": ["kylling", "karry", "kokosmælk", "ris"],
        "instructions": ["Brun kyllingen", "Tilsæt karry og kokosmælk, lad simre", "Server med kogt ris"],
    },
    {
        "title": "Chili con carne",
        "ingredients": ["hakket kød", "bønner", "tomat", "løg"],
        "instructions": ["Brun det hakkede kød med løg", "Tilsæt tomat og bønner", "Lad simre i 20 minutter"],
    },
    {
        "title": "Æblekage",
        "ingredients": ["æble", "mel", "smør", "sukker"],
        "instructions": ["Skær æblerne i både og svits dem i smør", "Bland mel og sukker til et drys", "Bag i ovnen til gyldent"],
    },
    {
        "title": "Frugtsalat",
        "ingredients": ["æble", "banan", "appelsin", "citron"],
        "instructions": ["Skær alt frugten i mundrette stykker", "Vend med lidt citronsaft", "Server kold"],
    },
]
