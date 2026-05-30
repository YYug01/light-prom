import random

word_hints={
"bmw": [
    "This brand is famous for its iconic 'kidney grille' design at the front of its cars.",
    "Its logo features blue and white quadrants representing the Bavarian flag.",
    "It is famous for the slogan 'The Ultimate Driving Machine'.",
    "The company's name stands for Bayerische Motoren Werke."
],
"mercedes": [
    "This brand's high-performance sports division is known as 'AMG'.",
    "Its iconic logo features a famous three-pointed star.",
    "The founder of this company is credited with inventing the very first petrol-powered car.",
    "Its most famous luxury flagship sedan is called the 'S-Class'."
],
"audi": [
    "This brand is famous for its 'Quattro' all-wheel-drive system used in rally racing.",
    "Its iconic logo consists of four interlocking rings.",
    "Its famous slogan 'Vorsprung durch Technik' means 'Advancement through Technology'.",
    "Its luxury sports car model is named the 'R8'."
],
"porsche": [
    "This German brand is famous for its iconic rear-engine 911 sports car.",
    "Its logo features a crest with a rearing black horse and the word 'Stuttgart'.",
    "This brand's engines are traditionally 'flat-six' boxers.",
    "Its luxury SUV is called the Cayenne."
],
"lamborghini": [
    "This Italian brand originally started out as a tractor manufacturing company.",
    "Its logo features a charging golden bull.",
    "It is known for extremely angular, aggressive supercars like the Aventador.",
    "It was founded by a man named Ferruccio to rival Ferrari."
],
"ferrari": [
    "This Italian brand is intrinsically tied to Formula 1 racing and the color red ('Rosso Corsa').",
    "Its logo is the famous 'Prancing Horse' on a yellow shield.",
    "Famous models include the F40, Testarossa, and Enzo.",
    "Fans of this brand are affectionately called the 'Tifosi'."
],
"bugatti": [
    "This brand is known for making some of the fastest and most expensive hypercars in the world.",
    "Famous models include the Veyron and the Chiron.",
    "Their cars famously feature a horseshoe-shaped front grille.",
    "It was originally founded in Molsheim, France by an Italian-born designer."
],
"suzuki": [
    "This Japanese manufacturer is famous for both motorcycles and compact cars.",
    "Its logo is a simple, stylized red letter 'S'.",
    "Well-known models include the Swift and the Jimny.",
    "It had a massive, long-standing partnership with the Indian brand Maruti."
],
"hyundai": [
    "This is the largest South Korean automobile manufacturer.",
    "Its logo looks like a slanted 'H', but actually represents two people shaking hands.",
    "Popular models include the Creta, Tucson, and Verna.",
    "They also own a premium luxury division called Genesis."
],
"honda": [
    "This Japanese brand is highly famous for its VTEC engine technology.",
    "Its logo is a simple, upright silver 'H'.",
    "It is famous for incredibly reliable cars like the Civic and the City.",
    "It is also the largest manufacturer of internal combustion engines in the world, largely due to bikes."
],
"mahindra": [
    "This is an Indian multinational company famous for its rugged SUVs and tractors.",
    "Popular models include the Thar, Scorpio, and XUV700.",
    "Its newest logo resembles a 'Twin Peaks' design forming the letter M.",
    "It is headquartered in Mumbai and was founded in 1945."
],
"toyota": [
    "This is consistently one of the largest automobile manufacturers in the world, based in Japan.",
    "It is famous for pioneering hybrid technology with the Prius.",
    "It is highly respected for reliability, with models like the Corolla, Innova, and Fortuner.",
    "Its logo consists of three overlapping ellipses."
],
"tata": [
    "This massive Indian conglomerate currently owns Jaguar and Land Rover.",
    "It made global headlines for producing the 'Nano', the world's most affordable car.",
    "Popular current models include the Nexon, Harrier, and Safari.",
    "The company is headquartered in Mumbai and was founded by Jamsetji."
],
"range rover": [
    "This is a flagship line of luxury SUVs produced by the British brand Land Rover.",
    "It is known for combining extreme off-road capability with high-end luxury.",
    "The brand is a favorite among the British Royal Family.",
    "Famous models include the Evoque, Velar, and Defender."
],
"pagani": [
    "This is a highly exclusive Italian manufacturer of bespoke hypercars and carbon fiber components.",
    "It was founded by Horacio, an Argentine-Italian engineer.",
    "Famous models include the Zonda and the Huayra.",
    "Their cars are known for exquisite, watch-like interior craftsmanship and AMG V12 engines."
],
"ford": [
    "This American brand revolutionized the industry with the moving assembly line.",
    "Its logo is a famous 'Blue Oval'.",
    "It created the first mass-market automobile, the Model T.",
    "It is famous for the Mustang muscle car and the F-150 pickup truck."
]