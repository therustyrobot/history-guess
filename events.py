# History Guess daily event library
# Each entry: id, era, clue_prompt (vignette scene BEFORE/AFTER the event, no faces, no text),
# reveal_prompt (the actual moment, still no recognizable faces), vignette (1-para clue),
# answer (event name), reveal_text (short explanation).
# The cron picks the next unused id (state in state.json, key used_ids, in the same dir).

EVENTS = [
{
 "id": "apollo8_earthrise",
 "hint": "A cramped capsule on the far side of the Moon. Three men crane toward a small round window. Beyond the glass, a gray horizon glows with a thin blue arc that no human eye has ever seen from this vantage.",
 "answer": "Apollo 8's Earthrise, December 24, 1968 — Frank Borman, Jim Lovell, and William Anders saw Earth rise over the lunar horizon for the first time in human history while orbiting the Moon.",
 "clue_prompt": "Risograph print in deep navy and bright orange, two astronauts in bulky white suits seen from behind inside a small spacecraft, one pointing at a round window, through the window a thin glowing blue arc of light over a gray moonscape horizon, grainy halftone dots, vintage print texture, no faces visible, no text",
 "reveal_prompt": "Risograph print in deep navy and bright orange, view from the window of a spacecraft in lunar orbit, planet Earth rising above the gray lunar horizon, half of Earth in shadow, mainly blue marble against black space, grainy halftone dots, vintage risograph texture, no text"
},
{
 "id": "berlin_wall",
 "hint": "A gray concrete wall divides a city. On one side, a crowd stands silent, holding small tools. On the other side, floodlights search the top of the wall, and guards pace. Someone in the crowd shakes a hammer nervously.",
 "answer": "The fall of the Berlin Wall, November 9, 1989 — after the East German government announced an easing of travel, crowds gathered and began chipping at the wall with hammers, while border guards looked on unsure whether to stop them.",
 "clue_prompt": "Risograph print, halftone dots, muted red and cream, a long concrete wall stretching across the image, a crowd of people seen from behind holding hammers, floodlights beaming from behind the wall, tense mood, grainy vintage print texture, no faces, no text",
 "reveal_prompt": "Risograph print, halftone dots, muted red and cream, young people climbing and standing on top of a section of graffiti-covered concrete wall, hands raised, a gap torn in the wall below, joyful celebration at night under floodlights, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "tutankhamun",
 "hint": "In a deep shaft beneath the desert, a robed man holds a candle to a sealed door. His colleagues watch from behind, hardly breathing. Through a small hole they have just broken, a glint of gold catches the flame.",
 "answer": "Howard Carter opening the tomb of Tutankhamun, November 26, 1922 — when Carter peered through the hole and saw gold 'everywhere the glint of gold', the most famous archaeological discovery of the century began.",
 "clue_prompt": "Risograph print in gold and deep brown, halftone dots, a man in early-1900s explorer clothing viewed from behind holding a candle up to a small hole in a decorated stone wall, others watching in the shadows behind, warm glow from the hole, antique Egyptian carvings visible, no faces, no text",
 "reveal_prompt": "Risograph print in gold and deep brown, halftone dots, a chamber filled with stacked treasures, golden shrines, a gilded throne and chariot wheels, a golden mask softly lit in the center, dust in beams of light, grainy vintage texture, no people, no text"
},
{
 "id": "first_transcontinental_railroad",
 "hint": "Two gangs of workers stand at opposite ends of a single missing rail. Each crew has laid track from a different side of a continent. A brass spike waits on a tie. Thousands have gathered in a dusty plain, and the whole country watches through a wire.",
 "answer": "The driving of the Golden Spike, Promontory Summit, May 10, 1869, completing the first transcontinental railroad, when the Central Pacific and Union Pacific rails met and a telegrapher sent the word 'DONE' to a waiting nation.",
 "clue_prompt": "Risograph print in ochre and dark green, halftone dots, two steam locomotives facing each other with a single gap of missing track between them, crowds in period clothing on both sides, a ceremonial spike lying on a wooden tie in the foreground, dusty plains, no faces in close-up, no text",
 "reveal_prompt": "Risograph print in ochre and dark green, halftone dots, two steam locomotives nose to nose, a crowd gathered around the meeting point where the rails join, a man raising a sledgehammer over a golden spike, period telegraph equipment in the foreground, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "vesuvius",
 "hint": "A busy market town on a warm summer morning. Down the street, vendors argue over a cart of fish. Over one shoulder, a tall pine-shaped cloud begins to rise from the mountain that everyone had long forgotten was a volcano.",
 "answer": "The eruption of Mount Vesuvius, August 24, 79 AD — Pliny the Younger described the pine-shaped column of ash, and Pompeii and Herculaneum were buried in hours, preserved for nearly 1,700 years.",
 "clue_prompt": "Risograph print in terracotta, charcoal and faded gold, halftone dots, an ancient Roman market street with columns and a marble fountain, vendors and shoppers not yet aware, in the far background a tall umbrella-pine shaped column of smoke rising from a mountain, ominous sky, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in terracotta, charcoal and faded gold, halftone dots, an abandoned Roman street under a raining column of ash and falling pumice, layered ash burying a wheel cart, a single dog tethered to a post, the mountain erupting in the background, dramatic, no people in focus, no text"
},
{
 "id": "moon_landing",
 "hint": "A room of men in short-sleeved shirts stares at a glass screen. Numbers crawl upward. A voice counts down the last seconds of a descent. One man grips his headphones and says the craft is kicking up dust, 30 feet, four feet… silence.",
 "answer": "The Apollo 11 Moon landing, July 20, 1969 — mission control in Houston watched the Eagle descend to the Sea of Tranquility as Neil Armstrong reported 'the Eagle has landed', and the world held its breath.",
 "clue_prompt": "Risograph print in blue-grey and orange, halftone dots, a control room full of men in 1960s short-sleeve shirts and ties seen from behind, all facing a wall of glowing screens and a large map, tension in posture, grainy vintage texture, no faces visible, no text",
 "reveal_prompt": "Risograph print in blue-grey and orange, halftone dots, a lone bootprint in fine gray lunar dust, a spindly landing craft leg and a ladder in the corner of frame, black starry sky above a curved gray horizon, grainy vintage texture, no people, no text"
},
{
 "id": "titanic",
 "hint": "A liner the size of a small city glides through a flat black ocean. Lookouts squint into the dark. Two decks down, a band tunes instruments. In the crow's nest, a bell rings once: ice, dead ahead.",
 "answer": "The sinking of the Titanic, April 15, 1912 — on its maiden voyage, the 'unsinkable' ship struck an iceberg and went down in under three hours, taking more than 1,500 lives and reshaping maritime law forever.",
 "clue_prompt": "Risograph print in icy blue and crimson, halftone dots, a great ocean liner seen from a low angle at night with glowing portholes, a thin black iceberg barely visible in the dark water ahead, a lookout platform silhouetted at the top of a mast, ominous calm, no faces, no text",
 "reveal_prompt": "Risograph print in icy blue and crimson, halftone dots, a lone wooden lifeboat crowded with figures in blankets on a dark ocean, the great liner tilted and half-swallowed by the sea in the far background, its lights still burning, flares in the sky above, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "first_flight_kitty_hawk",
 "hint": "A windswept dune in December. Four men drag a fragile machine of wood and cloth up the slope for the third time that day. One lies flat on its wing, gripping a control stick. A cold headwind blows sand against a bicycle shop they all know back home.",
 "answer": "The Wright brothers' first powered flight, December 17, 1903 — Orville Wright flew 120 feet in 12 seconds at Kitty Hawk, the first time a heavier-than-air machine carried a man in controlled powered flight.",
 "clue_prompt": "Risograph print in sepia and sky blue, halftone dots, a fragile biplane made of wooden struts and muslin on a wide sandy beach dune, four men in long coats and flat caps standing around it, wind-blown sand, wide empty sky, no faces close up, no text",
 "reveal_prompt": "Risograph print in sepia and sky blue, halftone dots, a fragile biplane lifting off a sandy dune barely above the ground, a man lying on the lower wing, two witnesses running beside it, a tall dune and wide sky, grainy vintage texture, no text"
},
{
 "id": "suez_canal_1956",
 "hint": "A desert channel connects two seas. On the bank, an old British officer watches a line of ships pass under a new flag. He has run this canal for years; today the last of his country's ships has lowered its ensign, and the water belongs to someone else.",
 "answer": "The nationalization of the Suez Canal, July 26, 1956 — Egyptian President Gamal Abdel Nasser seized the canal from British and French control, triggering the Suez Crisis and marking the end of an era of European empire in the Middle East.",
 "clue_prompt": "Risograph print in sand, river-blue and Prussian, halftone dots, a wide canal in desert with a line of steamships moving through, on the bank a figure in a tropical khaki uniform seen from behind observing, date palms and a control tower, a flag being lowered on a distant mast, mid-century atmosphere, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in sand, river-blue and Prussian, halftone dots, a grand canal cutting through desert with a tall ceremonial gate, crowds waving small flags along the bank, a large ship passing under a newly raised flag of green white and black, celebration and tension in the air, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "printing_press_martin_luther",
 "hint": "A cloistered room in a German town. A hooded monk bends over a sheet, scratching at the paper with a quill. On the desk, a second copy of the same sheet lies already inked. He is about to nail one of them to a heavy oak door.",
 "answer": "Martin Luther posting his 95 Theses, October 31, 1517 — the challenge to indulgences nailed to the Wittenberg church door set off the Protestant Reformation, amplified by a printing press that could spread his words across Europe in weeks.",
 "clue_prompt": "Risograph print in oxblood and parchment, halftone dots, a 16th century room with a heavy wooden desk, an open Bible, a quill and ink pot, a figure in a monk's robe seen from behind holding a document, candlelight, lead type letters scattered on the desk, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in oxblood and parchment, halftone dots, a heavy medieval wooden door with iron hinges and a single sheet of paper nailed near the top, a small crowd gathered before it reading, Gothic architecture and a church tower beyond, late autumn light, no recognizable faces, no text"
},
{
 "id": "first_marathon_pheidippides",
 "hint": "A runner in a dust-caked tunic crests a hill and sees the sea and the city gate below. He has run for two days. Soldiers on the walls spot him and shout. He picks up his pace toward the gate, legs burning, mouth open.",
 "answer": "The legend of Pheidippides and the first Marathon, 490 BC — after the Athenian victory at Marathon, a messenger is said to have run 26 miles to Athens, cried 'We have won!', and collapsed. The modern marathon is run in his memory.",
 "clue_prompt": "Risograph print in olive, terracotta and cream, halftone dots, a lone runner in ancient Greek tunic and sandals seen from behind running along a dusty coastal road, a walled city with columns on the low hill ahead, cypress trees, late afternoon sun, style of ancient Greek vase painting, no faces, no text",
 "reveal_prompt": "Risograph print in olive, terracotta and cream, halftone dots, a stone city gate crowded with figures in chitons reaching out as a runner in a dusty tunic collapses at the threshold, arms extended, amphorae and columns framing the gate, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "edison_lights",
 "hint": "A scattered crowd gathers on a muddy street. Workers on ladders are stringing wire between poles. A thin filament hangs inside a glass bulb on a post. As dusk falls, the crowd goes quiet, waiting for a switch to be thrown in a laboratory a few blocks away.",
 "answer": "The first public demonstration of the incandescent light bulb, Menlo Park, December 31, 1879 — Edison lit his laboratory and 'the whole country' marveled, though the famous mass lighting of lower Manhattan's streets came in 1882.",
 "clue_prompt": "Risograph print in lamp-gold and indigo, halftone dots, a late-1800s muddy street at dusk, a crowd of figures in coats and top hats seen from behind looking up at a bare bulb hanging from a wooden pole, workers on ladders with wire, long shadows, gas lamps not yet lit, no faces, no text",
 "reveal_prompt": "Risograph print in lamp-gold and indigo, halftone dots, a row of glowing glass bulbs blazing bright along a street at night, silhouetted crowd marveling beneath a wash of warm light, horses and carriages in shadow behind fence of poles, grainy vintage texture, no text"
},
{
 "id": "gold_rush_sutter",
 "hint": "A sawmill on an American river. A man bends over the tailrace, peering at a glint among the gravel where the water has been diverted. He scoops something the size of a pea into his palm, weighs it, bites it. Behind him, a crew keeps sawing, oblivious.",
 "answer": "The discovery of gold at Sutter's Mill, January 24, 1848 — James Marshall's find in the American River set off the California Gold Rush, drawing some 300,000 people west within a few years.",
 "clue_prompt": "Risograph print in river-green, gold and ochre, halftone dots, a wooden waterwheel sawmill in a river valley, a man in work clothes bent over a millrace, panning gravel in his hands, water rushing, pine trees and hills, a faint glint of gold at the center of the composition, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in river-green, gold and ochre, halftone dots, a broad riverbank crowded with tents and crude wooden sluices, figures hunched over pans and rockers, a covered wagon and pack mules in the middle distance, gold pans catching the light, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "glorious_first_footsteps_south_pole",
 "hint": "Five men in fur parkas trudge across an endless white plain, heads down against a freezing wind. One checks a pocket compass. They pass a black flag planted in the snow; it wasn't theirs. Their shoulders drop, and they keep walking south.",
 "answer": "Roald Amundsen reaching the South Pole, December 14, 1911 — the Norwegian expedition beat Robert Scott to the pole; Scott's team found Amundsen's tent and flag on January 17, 1912, and perished on the return journey.",
 "clue_prompt": "Risograph print in ice-white and cold blue, halftone dots, five figures in early-1900s expedition parkas and goggles seen from behind pulling sledges across an endless white plain, a single black flag on a bamboo pole stuck in the snow ahead, biting wind lines, grainy vintage texture, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in ice-white and cold blue, halftone dots, a small dark tent and a flag on a pole standing alone at the bottom of the world, one figure planting the flag while four others stand at a distance, the faint shadow of the planet's axis pole marker, vast white plain in every direction, no recognizable faces, no text"
},
{
 "id": "salk_vaccine",
 "hint": "A school gymnasium converted for a week into a clinic. Children line up in rows holding permission slips. A nurse in white fills a tray of syringes. Outside, a door poster reads today's date. Parents watch from the bleachers, relieved and anxious at once.",
 "answer": "The 1954 field trials of Jonas Salk's polio vaccine — one million children, the 'Polio Pioneers,' received the shot in the largest medical experiment ever; on April 12, 1955, it was declared safe and effective.",
 "clue_prompt": "Risograph print in hospital green, cream and crimson, halftone dots, a 1950s school gymnasium with bleachers, rows of children in line holding paper cards, a nurse in white uniform and cap preparing a tray of glass syringes, a wooden door with a paper sign, mid-century atmosphere, no faces, no text",
 "reveal_prompt": "Risograph print in hospital green, cream and crimson, halftone dots, a nurse in white uniform and cap holding a glass syringe, a young child's arm extended, a row of children behind with rolled sleeves and brave little fist poses, a banner and bunting across the gym, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "gramsci_notebooks",
 "hint": "A prison cell with a single window high up. On a small table, a man in a shabby coat writes steadily in a lined notebook, surrounded by stacks of identical notebooks. The warden has forbidden ink, so he writes in lemon juice, and in code. Letters are his only contact with the world.",
 "answer": "Antonio Gramsci writing his Prison Notebooks, 1929-1935 — the Italian communist leader, imprisoned by Mussolini, produced over 2,000 pages of political philosophy that influenced the 20th century's debates on culture, power and hegemony.",
 "clue_prompt": "Risograph print in grime-grey and ink-blue, halftone dots, a narrow prison cell with a high barred window, a man in a shabby coat seen from behind hunched over a small wooden table writing in a lined notebook, stacks of leather cardboard notebooks and a tin cup, shaft of light from the window, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in grime-grey and ink-blue, halftone dots, a close composition of a cold prison cell table covered edge to edge in stacks of handwritten notebooks and small papers, a pen and ink pot, the rim of a window casting a slanted ray of light on the notebooks, no people, no readable text"
},
{
 "id": "first_open_heart_machine",
 "hint": "An operating theater in 1953. The patient's chest is open, but the heart is still. Across the room, a machine the size of a wardrobe hums, its steel drums slowly turning, tubes running to the patient. The surgeon checks his watch. The patient's blood is not in the patient.",
 "answer": "The first successful open-heart surgery using a heart-lung machine, May 6, 1953 — John Gibbon's machine took over circulation for 45 minutes while a heart defect was repaired, launching the era of open-heart surgery.",
 "clue_prompt": "Risograph print in surgical teal and steel grey, halftone dots, an early-1950s operating room seen from above, a patient draped on a table, a large steel heart-lung machine with rotating drums and tubes connected to the patient, masked surgeons in gowns gathered around, cold overhead lights, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in surgical teal and steel grey, halftone dots, a close view of a large stainless steel heart-lung machine with glass cylinders and slowly turning drums, rubber tubes leading out of frame toward an operating table, surgical instruments in the foreground, a clock on the wall behind, no people, no text"
},
{
 "id": "radioactive_hourglass",
 "hint": "A laboratory bench in a Paris garden shed. The room smells of wet earth and chemistry. On the bench, a woman's hand sets down a small glass tube that glows faint blue-green in the dimness, though no lamp is lit. She notes the time in a ledger, year after year, through pain in her fingers.",
 "answer": "Marie Curie isolating radium, 1898-1902 — working in a converted shed with her husband Pierre, she processed tons of pitchblende to isolate radium, twice winning the Nobel Prize and opening the nuclear age.",
 "clue_prompt": "Risograph print in acid-green and violet-black, halftone dots, a humble laboratory shed with a wooden bench crowded with glass beakers and a distillation apparatus, a faint glowing glass vial at the center glowing blue-green, a ledger book and pencil, a woman's forearm seen from behind reaching toward the vial, no face, no text",
 "reveal_prompt": "Risograph print in acid-green and violet-black, halftone dots, a close view of a pair of hands in a dim shed holding up a small glass tube that radiates a soft eerie green light onto the surrounding bench, beakers and notebooks in shadow, the glow casting light on dust in the air, no face, no text"
},
{
 "id": "stock_market_crash",
 "hint": "A row of men in suits stand shoulder to shoulder at a long counter. One shouts into a phone. Paper tape curls from machines in long grey streams. Faces are the same color as the tape. Outside, a crowd watches the building where fortunes have, in the last hours, quietly left the world.",
 "answer": "The Wall Street Crash of October 29, 1929, 'Black Tuesday' — panic selling wiped out billions in a day and launched the Great Depression, the deepest and longest economic downturn of the 20th century.",
 "clue_prompt": "Risograph print in newsprint grey and melancholy green, halftone dots, a 1920s stock exchange floor seen from above, a dense row of men in dark suits and hats around a long counter, overflowing paper tape from ticker machines, a clock on the wall near an open window, frantic postures, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in newsprint grey and melancholy green, halftone dots, a broad stone building with columns, a crowd pressing against its facade below a portico, a scattering of ticker tape on the pavement, a newspaper stand with papers in bundles, an overcast sky, grainy vintage texture, no recognizable faces, no readable headlines"
},
{
 "id": "horseshoe_crab_insulin",
 "hint": "A clinic room in Toronto in a January so cold the pond outside is solid. A young physician in a white coat holds a syringe of murky brown liquid he has prepared himself. Across the room, a boy lies on a cot. The doctor hesitates, then steps forward. It is the first time this will ever be tried.",
 "answer": "The first injection of insulin, January 11, 1922 — Frederick Banting, Charles Best and colleagues treated 14-year-old Leonard Thompson, whose diabetes had left him near death; the injection saved him and began the insulin era.",
 "clue_prompt": "Risograph print in clinical white, amber and slate blue, halftone dots, a 1920s hospital ward with high windows and a coal stove, a young physician in white coat seen from behind holding up a glass syringe filled with brown liquid, a boy lying on a metal cot in the foreground, a doorway with frosted glass, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in clinical white, amber and slate blue, halftone dots, a close view of a hand holding a glass hypodermic syringe against a child's arm, a metal hospital cot and starched sheets around, a bedside tray with a small bottle and cotton, warm lamplight, no face shown, no text"
},
{
 "id": "sputnik",
 "hint": "A desert launch pad at night in October. Technicians in long coats hurry around a silver sphere no bigger than a beach ball, perched on the nose of a rocket. A man with a clipboard checks a radio mast. In a few hours, that little sphere will beep from space, and the world will never feel the same size again.",
 "answer": "The launch of Sputnik, October 4, 1957 — the first artificial satellite, a 23-inch polished sphere that beeped from orbit, stunned the world and opened the Space Age and the space race.",
 "clue_prompt": "Risograph print in silver-grey, midnight and imperial red, halftone dots, a night desert launch pad flooded with floodlights, a tall rocket with a small polished metal sphere with little antennas sitting on its nose cone, technicians in coats with clipboards milling at the base, night sky, no faces, no text",
 "reveal_prompt": "Risograph print in silver-grey, midnight and imperial red, halftone dots, a tiny silver sphere trailing thin antennas crossing a black starry sky above a curved horizon, a faint trail of its booster below, the globe of Earth small at the bottom of frame, grainy vintage texture, no text"
},
{
 "id": "volta_battery",
 "hint": "A professor's table in a lakeside villa. A neat tower of alternating silver and zinc discs soaked in saltwater, tall as a loaf of bread. The professor, in a powdered wig, reaches out to touch two wires joined to the top and bottom of the tower. His hand jerks back. The tower has just done something no machine has ever done.",
 "answer": "Alessandro Volta demonstrating the first electric battery, 1800 — the voltaic pile, a stack of copper and zinc discs in saltwater, produced the first steady electric current and made the age of electricity possible.",
 "clue_prompt": "Risograph print in copper, zinc-silver and teal, halftone dots, a late-1700s villa room with a marble table, a tall stack of alternating metal discs with wet cloth between them, two wires connected at top and bottom, a man in a powdered wig and period coat seen from behind reaching toward the wires, candlelight, no text",
 "reveal_prompt": "Risograph print in copper, zinc-silver and teal, halftone dots, a close view of a tall column-like pile of alternating bright and dark metal discs with wet cloth discs between, two brass wires leading from top and bottom to a small glass dish where tiny bubbles form at two submerged wire ends, a curled parchment diagram beside it, no people, no text"
},
{
 "id": "napoleon_retreat",
 "hint": "A frozen road in a white waste, littered with abandoned cannons and coatless men. A column of soldiers wrapped in rags shuffles west, away from the city they'd entered in flames months before. One officer on a sled looks north and does not look back. Snow begins again.",
 "answer": "Napoleon's retreat from Moscow, late 1812 — the Grande Armée entered Moscow in September, found it burning, and retreated through a Russian winter that destroyed the army, a turning point that doomed Napoleon's empire.",
 "clue_prompt": "Risograph print in snow-grey, ice-blue and ember-orange, halftone dots, a column of ragged soldiers and horses dragging themselves along a snow-covered road, abandoned cannons half-buried in drifts, a distant glow of a burning city on the horizon behind them, a rider on a sled in the foreground, falling snow, no faces, no text",
 "reveal_prompt": "Risograph print in snow-grey, ice-blue and ember-orange, halftone dots, a frozen river crossing at dusk, pack horses and carts straining through waist-deep snow, blown off-course and foundering, shattered gun carriages and dark shapes churned into the ice, a low orange sun, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "marie_antoinette_bread",
 "hint": "A grim autumn in a capital city. Bread lines stretch around corners. In a palace across the river, a young queen is told the people have no bread, and she replies with a careless phrase that will follow her to the scaffold. Outside her window the crowds grow louder.",
 "answer": "The October March on Versailles and the bread crisis of 1789 — 'Let them eat cake' (whether or not she said it) became the symbol of a disconnected monarchy as the French Revolution came for the palace.",
 "clue_prompt": "Risograph print in slate, blood-red and gold, halftone dots, a long bread line of figures in ragged 18th-century clothes wrapping around a Paris corner, beyond a river a great palace glowing in the distance, a woman in a tall powdered hairstyle seen from far away at a tall window above, autumn chill, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in slate, blood-red and gold, halftone dots, a great palace courtyard gate with a crowd pressing in armed with pikes and pitchforks, smoke rising from the city behind, a procession of women carrying a cannon on a cart, baroque palace windows above, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "concorde_first_landing",
 "hint": "An airfield in the summer of 1969, two weeks after a certain moon landing. A needle-nosed white aircraft drops from a blue sky, nose drooping like a bird. Crowds on a fence shield their eyes. It touches down with a roar, the fastest passenger plane the world has ever seen, and most people on the field don't yet know they are watching the future fail.",
 "answer": "The first flight of Concorde, March 2, 1969 — the supersonic airliner flew at twice the speed of sound, crossing the Atlantic in under three hours; it was retired in 2003, a beautiful dream economics couldn't keep.",
 "clue_prompt": "Risograph print in sky-white, silver and flag-red, halftone dots, a 1960s airfield with a chain-link fence, a delta-wing aircraft with a long needle nose and drooping nose cone low over the runway, a handful of spectators shielding their eyes, a control tower in the distance, bright sky, no faces, no text",
 "reveal_prompt": "Risograph print in sky-white, silver and flag-red, halftone dots, a sleek white delta-wing aircraft with drooping nose on a wet runway at golden hour, its nose wheel just kissing the tarmac, trails of smoke from the wheels, a crowd behind a fence in the distance, grainy vintage texture, no text"
},
{
 "id": "first_telephone_call",
 "hint": "A cluttered attic lab. A man in his thirties, shirt sleeves rolled, presses a crude mouthpiece to his lips. Across the room, and across three floors of wires strung between them, an assistant waits at a matching contraption. The man speaks the first sentence that will ever travel by wire: asking his assistant to come over.",
 "answer": "Alexander Graham Bell's first telephone call, March 10, 1876 — 'Mr. Watson, come here, I want to see you,' the first intelligible speech transmitted electrically.",
 "clue_prompt": "Risograph print in sepia, lacquer-black and copper, halftone dots, a cluttered 1870s attic laboratory with jars, coils and wire, a man with rolled sleeves seen from behind holding a cone-shaped mouthpiece to his mouth, thick wires running across the room and out a window, a second figure at the far end near a wall box, no faces, no text",
 "reveal_prompt": "Risograph print in sepia, lacquer-black and copper, halftone dots, a close view of a wooden box device with a cone-shaped mouthpiece and a crank, on a workbench with coils and a brass key, thin wires stretching out of frame, a sheet of handwritten notes pinned to the wall with no readable words, no people, no text"
},
{
 "id": "first_computer_bug",
 "hint": "A cavernous room of grey cabinets humming behind glass walls. A female officer in an early-1950s uniform holds up a pair of tweezers with something small and dead between the prongs, and tapes it into a logbook. The machine has been misbehaving; the remark she writes will be quoted forever.",
 "answer": "The first computer 'bug,' September 9, 1947 — Grace Hopper's team found an actual moth stuck in the Harvard Mark II relay and taped it into the logbook, bequeathing the word 'debugging' to computing.",
 "clue_prompt": "Risograph print in cabinet-grey, phosphor-green and ivory, halftone dots, a 1940s computer room of tall grey metal cabinets and racks of relays, a woman in a naval-style uniform seen from behind at a worktable with a magnifying lamp, her hand holding a pair of tweezers high, an open logbook, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in cabinet-grey, phosphor-green and ivory, halftone dots, a close view of an open clothbound logbook page with a handwritten entry and a real moth taped to the page beside a pencil, a metal relay cabinet blurred behind, warm work lamp light, the handwriting illegible, no people, no text"
},
{
 "id": "eiffel_apartment",
 "hint": "High above all the roofs of a capital city, a tiny iron cabin sways slightly in the wind. Inside, a man with a magnificent moustache and a waxed beard sets a small table for two. He is the only resident for miles in any direction, and he has the best view in the world. He is preparing dinner for Thomas Edison.",
 "answer": "Gustave Eiffel's secret apartment at the top of the Eiffel Tower, 1889 — Eiffel kept a private apartment in the tower for receiving guests like Thomas Edison; it is still preserved, complete with original furniture.",
 "clue_prompt": "Risograph print in iron-grey, champagne and sky-teal, halftone dots, a small snug room high in the sky with curved iron lattice visible through the window, a round table set for two with wine and a candle, a man with a grand moustache in period dress seen from behind adjusting a chair, Paris rooftops and a river far below the window, no text",
 "reveal_prompt": "Risograph print in iron-grey, champagne and sky-teal, halftone dots, the top platform of a great iron lattice tower with a small round cabin perched above a flag, two figures in 1880s dress standing at the railing seen from behind overlooking a vast city grid with a river, balloons drifting, grainy vintage texture, no recognizable faces, no text"
},
{
 "id": "horseless_carriage_benz",
 "hint": "A cobbled street in Mannheim, 1886. A strange three-wheeled machine sputters down the road, its driver steering with a tiller, a small child perched beside him. Pedestrians stop and point. A horse-drawn carriage passes, and its horse flinches. The driver grips the tiller tighter, grinning.",
 "answer": "Karl Benz taking his Patent-Motorwagen for its first public test drive, July 3, 1886 — the three-wheeled, one-cylinder automobile was the first true car, and his wife Bertha later made the first long-distance road trip without telling him.",
 "clue_prompt": "Risograph print in cream, oxblood and steel, halftone dots, a cobbled 1880s European street, a three-wheeled open carriage with a bicycle-chain tiller and no roof rolling down the road, a man in period coat and bowler hat gripping a tiller, a horse-drawn carriage in the background, a small crowd of pedestrians turning to stare, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in cream, oxblood and steel, halftone dots, a close view of a three-wheeled carriage with spoked wheels, a tiller and a single cylinder engine exposed beneath the seat, on a country road with trees, a woman in a long dress with a hat standing beside it holding a small child's hand, grainy vintage texture, no readable faces, no text"
},
{
 "id": "polaroid_first_photo",
 "hint": "A chemist's daughter poses in a garden. Her father, who invented a secret film, hands her a boxy camera. He presses the shutter. There is a click and a whirr, and a white sheet slides out of the front. The daughter waits. Her father lifts the sheet, waves it in the air, and the two of them peer at an image that has just drawn itself.",
 "answer": "Edwin Land demonstrating the first instant camera, 1947 — at a meeting of the Optical Society of America, Land took a picture and produced a finished photograph in about 60 seconds, founding Polaroid and instant photography.",
 "clue_prompt": "Risograph print in late-40s pastel, chocolate and cream, halftone dots, a 1940s garden with a young woman in a summer dress and curls, a man in a suit seen from behind handing her a big boxy camera, a white square of film protruding from the camera's front, mid-century sunshine, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in late-40s pastel, chocolate and cream, halftone dots, two pairs of hands holding up a white-bordered instant photograph as it develops on a garden table, the emulsion slowly darkening with an image, scattered blank white print sheets around, coffee cups and a camera at the edge, no faces, no text"
},
{
 "id": "nautilus_suez_1869",
 "hint": "At the opening of a great canal, a slim dark vessel slips through the water, its pointed prow and rounded deck streaming water from a recent dive. Crowds and steamers line the banks, but this ship flew no flag anyone could recognize, and it has come a long way under its own power, diving under hulls the whole voyage.",
 "answer": "Jules Verne's inspiration: the Nautilus and the 1869 opening of the Suez Canal — Verne researched the canal for 'Twenty Thousand Leagues Under the Sea,' and some believe he wove in rumors of a secret diving vessel he met while sailing the Mediterranean in 1867.",
 "clue_prompt": "Risograph print in sea-green, brass and dusk-blue, halftone dots, a grand canal opening ceremony with decorated steamers and bunting, in the foreground a sleek cigar-shaped submarine vessel with a rounded deck and portholes slipping silently through the water, distinct from the decorated ships around it, a desert bank with a pavilion, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in sea-green, brass and dusk-blue, halftone dots, a close view of a brass-rimmed circular porthole on the curved hull of a dark submarine, sea life glowing faintly outside the glass, two gloved hands gripping the rim from inside, deep blue water, grainy vintage texture, no text"
},
{
 "id": "first_circumnavigation_magellan",
 "hint": "A small fleet of five ships waits in a Spanish harbor at dawn. Their captain, a stubby man with a limp, studies a map of a passage he believes winds around the bottom of the world. Priests bless the sails. Of the crew that watches from the rail, fewer than a fifth will ever see this harbor again, and the captain will not be among them.",
 "answer": "Magellan's departure from Seville, September 20, 1519 — his 60,000-mile voyage became the first circumnavigation of the globe; Magellan himself died in the Philippines, and Juan Sebastián Elcano brought the Victoria home with 18 survivors in 1522.",
 "clue_prompt": "Risograph print in sail-white, sea-blue and old-map amber, halftone dots, a dawn harbor with five square-rigged ships with sails furled, a stocky man in a black doublet with a slight limp walking a gangplank, priests in robes blessing the ships on the quay, crates and barrels, gulls, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in sail-white, sea-blue and old-map amber, halftone dots, a single battered ship with torn sails rounding a rocky headland at the bottom of a map-like sea, a small boat in front signaling back, a faint line of wake curving around the world implied in the wave pattern, setting sun, no readable text, no faces"
},
{
 "id": "penicillin_mold",
 "hint": "A cluttered bench in a small laboratory above a hospital. A Scottish doctor, back from holidays, examines a stack of petri dishes he forgot to clean. One dish glows with a strange green fuzz of mold, and around that fuzz, a clear ring of nothing — where the bacteria he was growing have all died. He stares for a long moment and mutters to himself.",
 "answer": "Alexander Fleming's discovery of penicillin, September 28, 1928 — returning from vacation, he noticed a mold, Penicillium notatum, had killed the staphylococci around it, the accident that became the first antibiotic.",
 "clue_prompt": "Risograph print in dish-glass blue, mold-green and cream, halftone dots, a 1920s laboratory bench crowded with glass petri dishes, flasks and a microscope, a hand in a white coat lifting one dish up to the light, the dish showing a patch of fuzzy green mold surrounded by a clear ring, window light, no face, no text",
 "reveal_prompt": "Risograph print in dish-glass blue, mold-green and cream, halftone dots, a dramatic close view held up to a window: a glass petri dish with a circle of green-gray mold in the center and a clear halo of killed bacteria around it, tiny colonies at the edges, dust motes in a shaft of sunlight, no people, no text"
},
{
 "id": "first_diesel_engine",
 "hint": "A workshop in Augsburg, 1897. A heavy iron machine with a massive flywheel is bolted to the floor. A bearded engineer in worker's clothes, watched by a small group of financiers, turns a valve. The machine coughs, then begins a slow, heavy, perfectly regular thunder: no spark, no flame, compression alone. The financiers look at each other. Every engine till now has had a spark.",
 "answer": "Rudolf Diesel's first successful compression-ignition engine, February 17, 1897 — he had spent years and a fortune; a rival engineer had just died in a fuel explosion, and Diesel's engine ran at an unheard-of 26% efficiency versus the 10% of steam engines.",
 "clue_prompt": "Risograph print in iron-grey, coal-black and ember-orange, halftone dots, a late-1800s industrial workshop, a massive cast-iron engine with a huge flywheel bolted to the floor, a bearded engineer in cap and waistcoat seen from behind at a valve wheel, a small group of men in suits with top hats in the background observing, oil lamps, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in iron-grey, coal-black and ember-orange, halftone dots, a close view of a heavy iron engine block with a massive spoked flywheel, pipes and a pressure gauge, a wisp of dark exhaust curling up toward factory rafters, an engineer's hand on a valve, no face, no text"
},
{
 "id": "cricket_ashes",
 "hint": "A cricket ground in the summer of 1882. The home team's supporters watch their side collapse at the Oval, all out for 77 chasing 85. A newspaperman back at his desk writes a mock obituary of English cricket, promising that the ashes will be taken to Australia and the body cremated. The urn isn't real; the verb is.",
 "answer": "The birth of the Ashes, August 29, 1882 — after Australia beat England on English soil for the first time, The Sporting Times printed a mock obituary of English cricket 'whose body will be cremated and the ashes taken to Australia,' starting the oldest rivalry in sport.",
 "clue_prompt": "Risograph print in grass-green, cream and red, halftone dots, a 1880s cricket ground with a white picket fence, one side of a crowd frozen in gloom, a scoreboard with numbers but no readable words, a bowler walking back to his mark in the foreground, late summer light over a Victorian pavilion, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in grass-green, cream and red, halftone dots, a close view of a small terracotta urn with a gold band sitting on a wooden mantelpiece, a cricket ball and a faded portrait beside it, a folded newspaper with unreadable headline text at the edge of frame, warm nostalgic light, no people, no legible text"
},
{
 "id": "first_heart_transplant",
 "hint": "Two adjoining operating theaters in Cape Town, December 1967. In one, a young woman lies with her brain already beyond help. In the other, a middle-aged man lies dying of heart disease. The surgeon walks between the theaters, once, twice, with a radio in his hand. It is 1 a.m., and history is about to be cut open.",
 "answer": "Christiaan Barnard's first human heart transplant, December 3, 1967 — Louis Washkansky received the heart of Denise Darvall; he lived 18 days, and the operation transfixed and divided the world.",
 "clue_prompt": "Risograph print in operating-teal, scarlet and steel, halftone dots, two operating rooms seen from a doorway, in the near room a team around a table with a donor patient under a sheet, in the far room another team leaning over a patient, a surgeon in gown and mask seen from behind standing between the rooms holding a small radio, cold lights, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in operating-teal, scarlet and steel, halftone dots, a close view of a gloved surgical team's hands over an open chest, forceps and a sternal spreader, an oxygenator machine and tubing in the foreground, a wall clock at an unusual hour, no faces, no text"
},
{
 "id": "first_camera_niépce",
 "hint": "An upstairs room in the French countryside, light falling through a window onto a table. A retired inventor, too poor to buy plates for his hobby, has painted a layer of bitumen on a pewter plate and propped it in a wooden box with a lens, facing the courtyard. For eight hours, the sun slowly draws the view onto the plate. He is about to watch the first photograph develop.",
 "answer": "Nicéphore Niépce's 'View from the Window at Le Gras,' 1826 — the earliest surviving photograph, an eight-hour exposure on a pewter plate coated with bitumen, taken from his window in Saint-Loup-de-Varennes.",
 "clue_prompt": "Risograph print in pewter, ash-blue and umber, halftone dots, an early-1800s attic room with a small wooden box camera on a table facing a window, a pewter plate propped inside, long shadows of a window frame falling across the floor, dust in a beam of light, no people, no text",
 "reveal_prompt": "Risograph print in pewter, ash-blue and umber, halftone dots, a grainy, ghostly view of rooftops and a pear tree over a courtyard wall, sepia and silver, rendered like the world's oldest photograph, a single bird in the sky, horizon soft as memory, no text"
},
{
 "id": "gps_first_clock",
 "hint": "A satellite the size of a beach ball, wrapped in gold foil, is hoisted atop a missile in 1978. Ground technicians check an atomic clock inside it, accurate to a billionth of a second. None of them quite believes that twenty years later, everyone on the planet will carry its signal in their pockets and never think about it.",
 "answer": "The launch of the first Block I GPS satellite, February 22, 1978 — the system's atomic clocks made global satellite navigation possible, and by the 2000s it was running the world's logistics, phones and networks.",
 "clue_prompt": "Risograph print in foil-gold, space-blue and titanium, halftone dots, a desert missile range in the late 1970s, a cylindrical satellite wrapped in gold foil with solar panels folded, mounted on the nose of a missile, technicians with clipboards at a safe distance, wide sky, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in foil-gold, space-blue and titanium, halftone dots, a close view of a boxy navigation satellite with gold foil and a cluster of antennas drifting above Earth, the blue curve of the planet below, a thin ring of atmosphere glowing at the horizon, no text"
},
{
 "id": "first_swiss_watch_mountain",
 "hint": "A day in 1927 on a windswept alpine ledge. A strapping pilot in a leather jacket straps a small silver watch to his wrist, checks his altimeter, and dives off the edge of a mountain, arms out, falling for a hundred and fifty feet before opening a parachute. When he lands and looks at his wrist, the watch is still ticking. A watch company has sent him here to prove it.",
 "answer": "The Rolex Oyster's publicity dive, 1927 — Mercedes Gleitze wore the first waterproof wristwatch while swimming the Channel, but it was Charles A. Lindbergh-era aviator and stuntman whose name is on the ad: the watch came out ticking, launching the watchmaking race for durability.",
 "clue_prompt": "Risograph print in alpine-white, khaki and nickel, halftone dots, a rocky alpine ledge above a vast valley, a figure in 1920s leather flying gear seen from behind with one arm raised checking a wristwatch, snow-capped peaks beyond, a parachute pack strapped on, dramatic altitude, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in alpine-white, khaki and nickel, halftone dots, a close view of a steel wristwatch with a simple white dial on a worn leather strap held up against a bright alpine sky, snow dust blowing past, fingers of the gloved hand visible at the frame edge, no text"
},
{
 "id": "autobahn_1932",
 "hint": "A ribbon of concrete laid across the German countryside, the first road ever built with one rule: nothing crosses it, no traffic lights, no crossroads, only sweeping curves. On opening day, a convoy of cars and trucks rolls the full length between two cities, and a motorcycle policeman weaves ahead. The world has never seen a road like this.",
 "answer": "The opening of the first autobahn segment between Cologne and Bonn, 1932 — the world's first limited-access highway, ancestor of every motorway; in 1935 the Reichsautobahn program built the network under Hitler, but the 1932 Cologne-Bonn road is the true first.",
 "clue_prompt": "Risograph print in concrete-grey, forest-green and signal-red, halftone dots, a pristine straight concrete ribbon road vanishing between trees toward low hills, a convoy of 1930s cars and a truck driving in formation, a motorcycle policeman weaving ahead, a small ceremonial arch with flags at the start, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in concrete-grey, forest-green and signal-red, halftone dots, a wide view from above of two sweeping concrete lanes curving through green countryside with no intersections for miles, a single black car in the distance, morning mist between trees, grainy vintage texture, no text"
},
{
 "id": "first_fax_1865",
 "hint": "In 1865, a telegraph line is about to prove that a picture can travel along a wire. In Lyon, a portrait drawn in shellac on a metal sheet is wrapped around a cylinder, and a stylus begins to trace it line by line, while two hundred miles away in Paris, another stylus draws the same lines on a matching sheet. The first fax machine is at work.",
 "answer": "Giovanni Caselli's pantelegraph, 1865 — the first practical fax machine, which transmitted the signature of Napoleon III and drawings between Lyon and Paris over telegraph lines, decades before the telephone.",
 "clue_prompt": "Risograph print in wire-grey, sepia and brass, halftone dots, a mid-1800s telegraph office with a large brass cylinder-and-stylus machine on a heavy table, a sheet of dark shellac-coated metal wrapped around the cylinder, a telegraph operator in period dress seen from behind adjusting a stylus, coils of wire and batteries, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in wire-grey, sepia and brass, halftone dots, a close view of two matching brass drum machines with paper sheets being traced by fine styli, a coil of telegraph wire between them, a handwritten signed document with illegible script on the drum, deep shadows, no people, no legible text"
},
{
 "id": "first_radio_broadcast_wireless",
 "hint": "A Christmas Eve in 1906, on the Atlantic off the Massachusetts coast. Wireless operators aboard ships tune in to hear, instead of Morse code, something impossible: a human voice and a violin, crackling through the hiss, followed by a reading about a star. Ships' officers rush to the radio room. Voices in the air: the age of broadcasting has begun.",
 "answer": "Reginald Fessenden's first voice-and-music radio broadcast, December 24, 1906 — from Brant Rock, Massachusetts, he transmitted 'O Holy Night' on violin and a reading to ships at sea, the first entertainment broadcast on air.",
 "clue_prompt": "Risograph print in wireless-green, brass and night-blue, halftone dots, a 1906 coastal transmission shack with a tall mast outside the window, a man in a heavy coat and cap seen from behind at a table of brass coils and a carbon microphone, waves crashing on a dark shore beyond, a stack of antenna wires, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in wireless-green, brass and night-blue, halftone dots, a close view inside a dark radio shack: a tall brass spark transmitter and a horn-shaped loudspeaker, a violin resting on a stool beside a music stand, a phonograph horn, moonlight through a window and the sea beyond, no people, no text"
},
{
 "id": "first_mail_plane_1911",
 "hint": "An airfield in 1911 where planes are still mostly a curiosity. A rickety biplane taxis forward loaded with sacks that have been carried by train all the way to this field to be handed to the sky. A clerk stamps a great bundle twice, once for the post office and once for history. Nobody at the field is sure the plane will make it the 21 miles.",
 "answer": "The first official airmail flight, February 18, 1911 — Henri Pequet flew 6,500 letters from Allahabad to Naini, India, over a distance of about 13 miles, the world's first official mail-carrying flight.",
 "clue_prompt": "Risograph print in mail-blue, canvas and dust, halftone dots, a small 1911 biplane with open cockpit and wire wheels on a makeshift dirt airfield, men in linen suits and flat caps loading cloth mail sacks into the passenger seat, a clerk with a large stamp and inkpad at a folding table, a crowd of curious spectators at a rope line, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in mail-blue, canvas and dust, halftone dots, a small biplane with a canvas mail sack strapped in the passenger seat lifting off a dirt field with dust streaming, a man in a long coat running alongside holding his cap, a low river and trees in the morning haze, no readable text, no faces"
},
{
 "id": "horses_first_moon",
 "hint": "At 7:45 a.m. on a city street one morning, a crowd has already gathered. In the middle of the street, a black horse is lying down, and around it, men in city uniforms argue. A great heavy carriage with brass lamps has stopped behind it. The horse will not get up. In all the history of this city's trams, the horses always got up.",
 "answer": "The last horse-drawn tram on a major city line, and the first of the electric trams, 1900s — the moment when the horse made way for the trolley marked the end of an era of urban transport that had lasted a century.",
 "clue_prompt": "Risograph print in tram-cream, lamp-copper and cobble-grey, halftone dots, a turn-of-the-century city street with overhead electric wires strung along poles, a horse-drawn tram carriage stopped in the middle of the street, the horse down on its knees, uniformed conductors gathered around it, a brand-new electric trolley car waiting behind, crowds watching from the sidewalks, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in tram-cream, lamp-copper and cobble-grey, halftone dots, a long cream electric trolley car with brass fittings and a pole arm riding the overhead wire, gliding down tracks past a lamppost, a man in uniform standing on the rear platform holding a lever, an empty horse-drawn tram shell being towed behind, grainy vintage texture, no text"
},
{
 "id": "first_sound_film",
 "hint": "A theater in New York, October 1927. The film has already started; the audience has already seen a silent picture. Then, at the moment a man speaks on screen, there is a voice, and not a piano's. Patrons in the balcony turn to look at the projection booth, then back at the screen, uncertain whether the sound is coming from the machine or the actors.",
 "answer": "Premiere of 'The Jazz Singer,' October 6, 1927 — the first feature film with synchronized dialogue, which ended the silent era and made Al Jolson's ad-libbed line 'You ain't heard nothin' yet' the most famous sentence in cinema history.",
 "clue_prompt": "Risograph print in theater-velvet, gold and nitrate-brown, halftone dots, a 1920s movie palace interior with a balcony and a glowing screen showing a distant figure, heads of the audience silhouetted, the beam of the projector cutting through haze from a booth at the back, plush seats and a curtain, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in theater-velvet, gold and nitrate-brown, halftone dots, a close view of a horn speaker cabinet beside a silver screen, a reel of film and a projector lens in silhouette, the glow of the screen lighting the haze, a single ticket stub on the floor in focus, no people, no readable text"
},
{
 "id": "volcano_iceland_1963",
 "hint": "In November 1963, fishermen off the coast of Iceland smell brimstone and see black smoke rising from the sea where no land was the day before. By dawn, an island is there, still steaming, still growing, a newborn piece of the earth. The crew of a trawler approach it and go ashore, naming it after a fire giant.",
 "answer": "The eruption that created the island of Surtsey, November 14, 1963 — an undersea volcano off Iceland broke the surface and built a new island in weeks; it has been protected ever since, letting scientists watch an ecosystem assemble from nothing.",
 "clue_prompt": "Risograph print in smoke-grey, sea-steel and ember, halftone dots, a cold Nordic sea with a fishing trawler in the foreground, beyond it a column of black smoke rising from a roiling patch of water with steam and cinders, no land visible yet at the horizon, spray and waves, no text",
 "reveal_prompt": "Risograph print in smoke-grey, sea-steel and ember, halftone dots, a close view of a raw new island of black volcanic ash and steaming cones just above the waves, the sea frothing and boiling around its shore, gulls wheeling above, a single figure in a yellow slicker standing at the water's edge for scale, no text"
},
{
 "id": "first_lunar_rover",
 "hint": "A folded buggy the size of a lawn chair is being unpacked from the side of a lunar landing craft. Two men in white suits, knee-deep in gray dust, pull, unfold and lock its wheels into place, patting it like a favorite horse. On a world where no wheel has ever turned, they are about to take the first drive.",
 "answer": "Apollo 15's lunar rover, July 31, 1971 — Dave Scott and Jim Irwin unfolded the first car on the Moon and drove it across the Hadley Plain, logging 17 miles and turning astronauts into lunar motorists.",
 "clue_prompt": "Risograph print in moon-grey, suit-white and gold-foil, halftone dots, a folded aluminum buggy with wire wheels and mesh seats being pulled from a panel on a lunar module, two suited figures seen from behind in the dust, one holding a wrench, a stark gray plain and black sky, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in moon-grey, suit-white and gold-foil, halftone dots, a small four-wheeled rover with mesh seats and a radio dish driving across gray regolith leaving wheel tracks behind it, a figure in a white suit standing on the plain beside it, mountains on the horizon, no text"
},
{
 "id": "first_petroleum_well",
 "hint": "A creek valley in western Pennsylvania, 1859. A retired railroad conductor lowers a hand-turned rod down a wooden derrick day after day, past the depth where everyone says oil does not exist. His financial backer runs low on money and writes asking him to stop. That night, in the lamplight, the pump rises, and something dark and thick runs down the rod. He sends the sample instead of the reply.",
 "answer": "Edwin Drake's first oil well, August 27, 1859 — drilling 69 feet with a steam engine and a hand drill, Drake struck oil at Titusville, Pennsylvania, founding the petroleum industry that would power the next century.",
 "clue_prompt": "Risograph print in derrick-brown, oil-black and creek-green, halftone dots, a small wooden derrick beside a creek in forest, an oilfield worker in 1850s clothes seen from behind cranking a long rod into the ground, a barrel and a steam engine boiler beside the derrick, dusk light, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in derrick-brown, oil-black and creek-green, halftone dots, a close view of a hand pump and a wooden trough of dark crude oil glinting under lantern light, a barrel being filled, a wick of smoke from a lamp, hands in canvas gloves and a tin cup, no faces, no text"
},
{
 "id": "first_nobel_prizes",
 "hint": "Two years after a Swedish chemist died, having invented explosives that were also dynamite, his will surfaced with a clause that astonished his family: he had left his entire fortune to reward, every year, the people who had most benefited humankind, in the name of this dead inventor of destruction, in a ceremony to be held every year on the date of his death, December 10. The first prizes are about to be handed out in 1901.",
 "answer": "The first Nobel Prizes, December 10, 1901 — five years after Alfred Nobel's death, the first awards were given in Stockholm and Kristiania (Oslo), fulfilling a will that turned a fortune made in explosives into the world's most prestigious prizes.",
 "clue_prompt": "Risograph print in candle-gold, night-blue and laurel-green, halftone dots, a grand hall in 1901 with a podium and a portrait of a stern bearded man in a high collar, guests in tailcoats and gowns, an old king in uniform seated on a dais, a velvet cushion with small golden medals and diplomas on a table, no recognizable faces, no text",
 "reveal_prompt": "Risograph print in candle-gold, night-blue and laurel-green, halftone dots, a close view of a small gold medal with a bearded profile on one side and an unreadable inscription on the other, lying on green leather in a presentation box, a red ribbon and the corner of a diploma, warm museum light, no legible text"
}
]