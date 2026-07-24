#!/usr/bin/env python3
"""Generate 1000 physics-accurate 8-second ASMR video prompts for Higgsfield,
one folder per video with paste-ready upload info for YouTube Shorts,
Instagram Reels, and Facebook Reels.

Rerunnable and deterministic (fixed seed). Output layout:

    8sec-videos/<category>/<NNNN-video-slug>/prompt.txt
    8sec-videos/<category>/<NNNN-video-slug>/upload-info.md
    8sec-videos/index.csv
"""

import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED = 88
PER_CATEGORY = 100

rng = random.Random(SEED)

# ---------------------------------------------------------------------------
# Shared scene components
# ---------------------------------------------------------------------------

CAMERAS = [
    "Macro close-up",
    "Extreme macro shot",
    "Overhead macro shot",
    "Slow-motion macro close-up",
    "Tight cinematic close-up with shallow depth of field",
]

LIGHTING = [
    "soft studio lighting with gentle reflections",
    "dramatic rim lighting against a dark background",
    "warm golden-hour window light",
    "cool moody lighting with deep shadows",
    "clean bright daylight",
    "single overhead spotlight in a dark room",
    "soft diffused pastel lighting",
]

SURFACES = [
    "on a black slate board",
    "on a white marble counter",
    "on a dark walnut table",
    "on brushed steel",
    "on matte black acrylic",
    "on a light oak cutting board",
    "on smooth pale concrete",
]

LOOP_ENDINGS = [
    "the action completes cleanly within the shot",
    "the final frame nearly matches the first for a seamless loop",
    "the motion fully resolves before the clip ends",
    "framed and timed for a seamless loop",
]

# Variant scene words used only when a category runs out of unique
# subject-action pairs; keeps folder names unique and prompts distinct.
VARIANTS = [
    ("midnight", "set at night with deep black surroundings"),
    ("golden", "bathed in warm golden tones"),
    ("frosted", "in a cold blue-white color palette"),
    ("noir", "in high-contrast black and white with one color accent"),
    ("pastel", "in a soft dreamy pastel color palette"),
]

# ---------------------------------------------------------------------------
# Category definitions
#
# Each category binds its materials to physically correct behavior:
# actions are templates with {subject}; physics/audio pools only contain
# phenomena that material actually exhibits.
# ---------------------------------------------------------------------------

CATEGORIES = {
    "glass-cutting": {
        "label": "Glass Fruit Cutting",
        "subjects": [
            ("a translucent ruby glass strawberry", "glass-strawberry", "glass strawberry"),
            ("a glowing amber glass mango", "glass-mango", "glass mango"),
            ("a transparent glass watermelon with a ruby-red glass core", "glass-watermelon", "glass watermelon"),
            ("a faceted glass pineapple", "glass-pineapple", "glass pineapple"),
            ("a pale-green glass apple", "glass-apple", "glass apple"),
            ("a sunlit orange glass tangerine", "glass-tangerine", "glass tangerine"),
            ("an emerald glass kiwi with visible seed facets", "glass-kiwi", "glass kiwi"),
            ("a blush-pink glass peach", "glass-peach", "glass peach"),
            ("a golden glass banana", "glass-banana", "glass banana"),
            ("a cluster of deep-red glass cherries", "glass-cherries", "glass cherries"),
            ("a bright yellow glass lemon", "glass-lemon", "glass lemon"),
            ("a magenta glass dragon fruit with black glass seeds", "glass-dragonfruit", "glass dragon fruit"),
            ("a two-tone glass avocado with a dark glass pit", "glass-avocado", "glass avocado"),
            ("a cluster of violet glass grapes", "glass-grapes", "glass grapes"),
            ("a honey-toned glass pear", "glass-pear", "glass pear"),
            ("a deep purple glass plum", "glass-plum", "glass plum"),
            ("a glass pomegranate packed with garnet glass seeds", "glass-pomegranate", "glass pomegranate"),
            ("a frosted glass coconut with a white glass interior", "glass-coconut", "glass coconut"),
        ],
        "actions": [
            ("a polished chef's knife slices slowly through {subject}", "knife-slice", "knife slice"),
            ("a heavy cleaver comes down cleanly through {subject}", "cleaver-chop", "cleaver chop"),
            ("a gleaming katana blade glides through {subject}", "katana-cut", "katana cut"),
            ("a serrated knife saws steadily through {subject}", "serrated-saw", "serrated cut"),
            ("a small paring knife carves a precise wedge out of {subject}", "paring-wedge", "paring cut"),
            ("a diamond-edged wire cutter presses down through {subject}", "wire-cut", "wire cut"),
        ],
        "physics": [
            "a clean fracture line races just ahead of the blade before the halves part with faceted inner surfaces",
            "hairline cracks radiate from the cut for an instant before it splits cleanly in two",
            "fine crystalline shards flake from the cut edge and drift down in slow motion",
            "the cut slice tips over and falls with a polished glide, light refracting through it",
            "the two halves separate slowly, inner facets sparkling as they catch the light",
            "the blade meets resistance, then the piece cracks apart along a perfect glassy plane",
        ],
        "audio": [
            "crisp glass-cracking sound with a soft ringing chime",
            "delicate crystal crunch and the tinkle of falling shards",
            "a single resonant glass ring followed by a gentle scrape",
            "sharp clean crack, then quiet glassy clinks as pieces settle",
        ],
        "yt_titles": [
            "Slicing a {subject} 🔪 wait for the crack",
            "Knife vs {subject} — the sound is unreal",
            "Cutting {subject} in macro is SO satisfying",
            "This {subject} cracks perfectly every time 🔪",
            "POV: the cleanest {subject} cut you'll see today",
        ],
        "yt_desc": "A blade glides through {a_subject} in extreme macro — listen for the crack. Pure glass-cutting ASMR in 8 seconds.",
        "ig_hooks": [
            "The crack at the end 🤤🔪",
            "Glass fruit cutting hits different in macro ✨",
            "Sound ON for this one 🔊",
            "Rate this cut 1-10 🔪",
            "I could watch this on loop forever ✨",
        ],
        "fb_captions": [
            "There's something about the sound of a knife going through {a_subject} that I can't stop replaying. Sound on!",
            "8 seconds of the most satisfying {subject} cut you'll see today. Would you watch a whole series of these?",
            "Turn your volume up for this one — the crack at the end is everything.",
        ],
        "tags": ["glasscutting", "glassfruit", "knifeasmr", "crackasmr", "fruitasmr"],
    },
    "kinetic-sand": {
        "label": "Kinetic Sand",
        "subjects": [
            ("a dense cube of turquoise kinetic sand", "turquoise-cube", "turquoise sand cube"),
            ("a rainbow-layered block of kinetic sand", "rainbow-block", "rainbow sand block"),
            ("a smooth sphere of lavender kinetic sand", "lavender-sphere", "lavender sand sphere"),
            ("a sharp pyramid of neon green kinetic sand", "neon-pyramid", "neon sand pyramid"),
            ("a rose-pink brick of kinetic sand", "pink-brick", "pink sand brick"),
            ("a deep blue kinetic sand castle mold", "blue-castle", "blue sand castle"),
            ("a golden shimmering loaf of kinetic sand", "gold-loaf", "gold sand loaf"),
            ("a mint-striped cylinder of kinetic sand", "mint-cylinder", "mint sand cylinder"),
            ("a coral heart molded from kinetic sand", "coral-heart", "coral sand heart"),
            ("a matte charcoal cube of kinetic sand", "charcoal-cube", "charcoal sand cube"),
            ("a sunset-ombre dome of kinetic sand", "ombre-dome", "ombre sand dome"),
            ("a crisp white star molded from kinetic sand", "white-star", "white sand star"),
            ("a two-tone purple and teal block of kinetic sand", "duotone-block", "duotone sand block"),
            ("a glittering silver wedge of kinetic sand", "silver-wedge", "silver sand wedge"),
            ("a stack of pastel kinetic sand discs", "pastel-discs", "pastel sand discs"),
            ("a perfect scarlet cube of kinetic sand", "scarlet-cube", "scarlet sand cube"),
            ("a honey-yellow pyramid of kinetic sand", "honey-pyramid", "honey sand pyramid"),
            ("an ocean-blue sphere of kinetic sand", "ocean-sphere", "ocean sand sphere"),
        ],
        "actions": [
            ("a thin metal spatula slices straight down through {subject}", "spatula-slice", "spatula slice", [0, 4]),
            ("a sharp knife shaves thin sheets off {subject}", "knife-shave", "knife shave", [1]),
            ("a glossy stamp presses deep into {subject} and lifts away", "stamp-press", "stamp press", [3]),
            ("an ice-cream scoop drags a smooth furrow through {subject}", "scoop-drag", "scoop drag", [2, 5]),
            ("a steel cookie cutter presses cleanly through {subject}", "cutter-press", "cutter press", [0, 4]),
            ("a palette knife smooths the surface of {subject}, then slices it open", "smooth-slice", "smooth and slice", [4, 0]),
        ],
        "physics": [
            "the cut face holds a razor-sharp edge for a beat, then crumbles in a layered granular collapse",
            "each slice curls, hesitates, and cascades into soft rubble",
            "grains flow like slow liquid off the cut face while the core keeps its shape",
            "the imprint holds crisp detail as loose grains trickle from the edges",
            "the block yields softly, compressing before it shears apart in clean layers",
            "the shape sags in slow motion, edges rounding as grains sift downward",
        ],
        "audio": [
            "dense soft crunching, like footsteps in fresh snow",
            "a gentle granular sift and crumble",
            "muted rhythmic crunches with a fine sandy hiss",
            "a soft compacting press followed by trickling grains",
        ],
        "yt_titles": [
            "Cutting {a_subject} feels illegal 😮‍💨",
            "The crunch on this {subject} 😤",
            "{subject} + one clean cut = instant calm",
            "This {subject} crumbles PERFECTLY",
            "8 seconds of pure kinetic sand crunch",
        ],
        "yt_desc": "One clean cut through {a_subject} — that layered crumble and soft crunch is pure ASMR. 8 seconds of calm.",
        "ig_hooks": [
            "The crumble is everything 😮‍💨",
            "Kinetic sand crunch, volume UP 🔊",
            "This is your sign to relax for 8 seconds 🤍",
            "The edges before the collapse 😤",
            "Crunchy. Perfect. Loop it. ✨",
        ],
        "fb_captions": [
            "That moment when {a_subject} holds its edge... and then crumbles. So satisfying with sound on.",
            "8 seconds of kinetic sand therapy. Tag someone who needs to hear this crunch.",
            "I did not expect the sound of {a_subject} being cut to be this relaxing.",
        ],
        "tags": ["kineticsand", "sandasmr", "crunchasmr", "sandcutting", "satisfyingsand"],
    },
    "soap": {
        "label": "Soap Cutting",
        "subjects": [
            ("an iridescent pearl soap bar", "pearl-bar", "pearl soap bar"),
            ("a black galaxy soap bar with gold glitter veins", "galaxy-bar", "galaxy soap bar"),
            ("a layered sunset-ombre soap bar", "sunset-bar", "sunset soap bar"),
            ("a translucent honey-amber soap bar", "amber-bar", "amber soap bar"),
            ("a mint-and-white swirled soap bar", "mint-swirl", "mint swirl soap"),
            ("a clear soap bar with a rose embedded inside", "rose-bar", "rose soap bar"),
            ("a lavender-flecked cream soap bar", "lavender-bar", "lavender soap bar"),
            ("a matte charcoal soap block", "charcoal-block", "charcoal soap block"),
            ("a seafoam green soap bar with fine gold leaf", "seafoam-bar", "seafoam soap bar"),
            ("a blush pink marbled soap bar", "blush-bar", "blush soap bar"),
            ("a deep indigo soap bar with silver shimmer", "indigo-bar", "indigo soap bar"),
            ("a striped citrus-orange soap loaf", "citrus-loaf", "citrus soap loaf"),
            ("a milky oat-and-honey soap bar", "oat-bar", "oat soap bar"),
            ("a turquoise ocean-wave soap bar", "ocean-bar", "ocean soap bar"),
            ("a frosted white soap bar with blue crystal chunks", "crystal-bar", "crystal soap bar"),
            ("a red velvet layered soap loaf", "velvet-loaf", "velvet soap loaf"),
            ("a glossy emerald soap block", "emerald-block", "emerald soap block"),
            ("a soft peach gradient soap bar", "peach-bar", "peach soap bar"),
        ],
        "actions": [
            ("a straight razor shaves slow curls off {subject}", "razor-curls", "razor curls", [0]),
            ("a sharp knife cuts {subject} into a neat grid of cubes", "cube-grid", "cube grid cut", [1]),
            ("a vegetable peeler pulls long ribbons from the edge of {subject}", "peeler-ribbons", "peeler ribbons", [5, 0]),
            ("a taut wire cutter slices even slabs off {subject}", "wire-slabs", "wire slab cut", [3]),
            ("a flat blade scrapes fine dry flakes from the surface of {subject}", "flake-scrape", "flake scrape", [2]),
            ("a paring knife carves shallow diagonal notches along {subject}", "notch-carve", "notch carving", [4]),
        ],
        "physics": [
            "paper-thin curls peel away and roll up like ribbon before dropping softly",
            "each cube pops off the grid with a clean waxy snap and tumbles aside",
            "brittle flakes shear off in tiny petals and pile up like confetti",
            "the slab releases with a smooth waxy glide and settles flat",
            "each notch releases a crisp little chip that flicks away",
            "long ribbons stretch, thin out, and curl over themselves as they fall",
        ],
        "audio": [
            "crisp dry scraping with a soft papery rustle",
            "a satisfying waxy snick on every cut",
            "dense flaking crackle, close-mic'd",
            "smooth slicing glide with tiny snaps",
        ],
        "yt_titles": [
            "Soap cutting but it's {subject} ✂️",
            "The SNAP on this {subject} 😮‍💨",
            "Shaving {subject} sounds like rain",
            "This {subject} cuts like butter 🤤",
            "8 seconds of perfect soap curls",
        ],
        "yt_desc": "A blade glides through {a_subject} — curls, snaps, and that crisp dry scrape. Classic soap-cutting ASMR in 8 seconds.",
        "ig_hooks": [
            "The curls tho 😮‍💨✂️",
            "Soap cutting supremacy 🧼",
            "This sound lives in my head rent free 🔊",
            "Crispy. Waxy. Perfect. ✨",
            "POV: instant relaxation in 8 seconds 🤍",
        ],
        "fb_captions": [
            "The sound of {a_subject} being cut is better than white noise. Sound on!",
            "Soap cutting videos are my therapy — this one of {a_subject} is elite.",
            "Who else finds this weirdly calming? 8 seconds of pure soap-cutting satisfaction.",
        ],
        "tags": ["soapcutting", "soapasmr", "soapcurls", "cuttingasmr", "waxysnap"],
    },
    "wax": {
        "label": "Wax Pours & Seals",
        "subjects": [
            ("molten gold wax over a black obsidian sphere", "gold-obsidian", "gold wax on obsidian"),
            ("deep crimson wax over a white rose", "crimson-rose", "crimson wax rose"),
            ("emerald sealing wax onto cream parchment", "emerald-parchment", "emerald wax seal"),
            ("midnight-blue wax over a spiral seashell", "blue-seashell", "blue wax seashell"),
            ("pearl-white wax over a dark orchid", "pearl-orchid", "pearl wax orchid"),
            ("amber wax down the arms of a brass candelabra", "amber-candelabra", "amber wax candelabra"),
            ("violet wax over a clear crystal skull", "violet-skull", "violet wax skull"),
            ("rose-gold wax onto a stack of love letters", "rosegold-letters", "rose-gold wax letters"),
            ("forest-green wax over a pinecone", "green-pinecone", "green wax pinecone"),
            ("jet-black wax over a white chess king", "black-chessking", "black wax chess king"),
            ("copper wax over a vintage key", "copper-key", "copper wax key"),
            ("teal wax onto a ceramic hand sculpture", "teal-hand", "teal wax hand"),
            ("scarlet wax over a glass hourglass", "scarlet-hourglass", "scarlet wax hourglass"),
            ("ivory wax over a dark feather", "ivory-feather", "ivory wax feather"),
        ],
        "actions": [
            ("a thin steady stream of {subject} pours down in slow motion", "slow-pour", "slow pour", [1, 4, 5]),
            ("{subject} falls drop by deliberate drop", "drip-by-drip", "drip by drip", [0]),
            ("a brass stamp presses into a fresh pool of {subject} and slowly peels away", "seal-stamp", "seal stamp", [2]),
            ("two streams of {subject} pour together and marble as they meet", "double-pour", "double pour", [3, 4]),
            ("a ladle drizzles {subject} in slow overlapping circles", "circle-drizzle", "circle drizzle", [3, 0]),
            ("{subject} sheets down one side and creeps around the curve", "side-sheet", "side sheet", [5, 1]),
        ],
        "physics": [
            "each drop spreads in a glossy ripple, then hardens to a satin sheen",
            "the liquid film wrinkles subtly as it cools, freezing mid-flow",
            "the stamp lifts to reveal a crisp embossed crest with clean raised edges",
            "layers build in smooth overlapping tiers, each one setting before the next arrives",
            "the molten surface stays mirror-bright for a moment, then clouds as it sets",
            "rivulets slow, thicken, and stop one by one as the wax cools",
        ],
        "audio": [
            "soft liquid drips and a faint crackle as the wax sets",
            "a quiet pour, then a gentle press-and-peel",
            "delicate dripping with warm, low room tone",
            "slow viscous pouring and the whisper of cooling wax",
        ],
        "audio_by_action": {
            "slow-pour": [3, 0], "drip-by-drip": [0, 2], "seal-stamp": [1],
            "double-pour": [3], "circle-drizzle": [3, 2], "side-sheet": [3, 0],
        },
        "yt_titles": [
            "Pouring {subject} in slow motion 🕯️",
            "Watch {subject} freeze mid-drip 🤯",
            "The most satisfying wax pour: {subject}",
            "{subject} hardening is hypnotic",
            "8 seconds of molten wax perfection",
        ],
        "yt_desc": "Molten wax meets its moment: {subject}, poured and hardening in macro. Watch the ripples freeze in place.",
        "ig_hooks": [
            "Frozen mid-drip 🕯️✨",
            "Wax pour ASMR, sound up 🔊",
            "The way it hardens 😮‍💨",
            "Molten to matte in 8 seconds ✨",
            "This is so calming it should be illegal 🤍",
        ],
        "fb_captions": [
            "Watching {subject} slowly harden might be the most relaxing 8 seconds of your day.",
            "There's something hypnotic about hot wax finding its shape. Sound on for the gentle drips.",
            "Wax pour ASMR: {subject}. I've replayed this way too many times.",
        ],
        "tags": ["waxasmr", "waxpour", "waxseal", "moltenwax", "candleasmr"],
    },
    "honey-pour": {
        "label": "Honey & Viscous Pours",
        "subjects": [
            ("thick amber honey onto a stack of glass pancakes", "honey-pancakes", "honey on glass pancakes"),
            ("golden syrup over a polished marble sphere", "syrup-sphere", "syrup on marble sphere"),
            ("dark buckwheat honey into a white porcelain bowl", "darkhoney-bowl", "dark honey bowl"),
            ("raw honey over a fresh honeycomb slab", "honey-comb", "honey on honeycomb"),
            ("maple syrup over a crystal waffle", "maple-waffle", "maple on crystal waffle"),
            ("molten caramel over a ripe pear", "caramel-pear", "caramel pear"),
            ("glossy chocolate ganache over a dome cake", "ganache-dome", "ganache dome cake"),
            ("condensed milk in a slow spiral onto black sesame toast", "milk-toast", "condensed milk spiral"),
            ("wildflower honey over a stack of butter cubes", "honey-butter", "honey on butter"),
            ("rosewater syrup over a pyramid of Turkish delight", "rose-delight", "rose syrup delight"),
            ("molten toffee over a green apple", "toffee-apple", "toffee apple"),
            ("clover honey down the steps of a sugar-cube staircase", "honey-stairs", "honey staircase"),
            ("blue butterfly-pea syrup over a glass of crushed ice", "blue-ice", "blue syrup on ice"),
            ("golden honey across the teeth of a wooden dipper", "honey-dipper", "honey dipper"),
        ],
        "actions": [
            ("a slow steady stream of {subject} pours from above", "steady-pour", "steady pour", [0, 3]),
            ("{subject} drizzles in thin overlapping ribbons", "ribbon-drizzle", "ribbon drizzle", [1, 4]),
            ("a ladle tips and releases {subject} in one unbroken sheet", "sheet-pour", "sheet pour", [2]),
            ("{subject} spirals down from a rotating spoon", "spiral-pour", "spiral pour", [0, 4]),
            ("a glass pitcher pours {subject} from high up, the stream thinning as it falls", "high-pour", "high pour", [3]),
            ("{subject} oozes over the edge and descends in slow motion", "edge-ooze", "edge ooze", [5]),
        ],
        "physics": [
            "the stream coils on itself in a slow rope-coil spiral before leveling into a mirror-smooth pool",
            "thick ribbons fold like liquid silk, tiny air bubbles rising and settling",
            "the sheet clings to every contour, self-leveling into an even glossy coat",
            "the falling stream thins to a golden thread that wavers but never breaks",
            "each ribbon stacks on the last, holding its shape a moment before melting flat",
            "the flow creeps over the edge, stretching into a slow glossy curtain",
        ],
        "audio": [
            "a gentle viscous pour with soft ambient room tone",
            "the quiet liquid whisper of thick syrup settling",
            "slow honeyed dripping, close-mic'd and warm",
            "a smooth pour and the faint stick-and-release of syrup",
        ],
        "yt_titles": [
            "The honey coil effect on {subject} 🍯",
            "Pouring {subject} in macro is hypnotic",
            "{subject} — wait for the coil 🍯",
            "The slowest, silkiest pour you'll see today",
            "8 seconds of liquid gold",
        ],
        "yt_desc": "Liquid gold in macro: {subject}. Watch the stream coil, fold, and settle into a mirror finish.",
        "ig_hooks": [
            "The coil effect 🍯😮‍💨",
            "Liquid gold, sound on 🔊",
            "Silkiest pour on your feed today ✨",
            "Watch it fold like ribbon 🍯",
            "8 seconds of pure flow 🤍",
        ],
        "fb_captions": [
            "The way {subject} coils and folds... nature's slow TV. Sound on for the gentle pour.",
            "8 seconds of the silkiest pour you'll see all week: {subject}.",
            "Honey physics are undefeated. Watch the stream coil like rope before it melts flat.",
        ],
        "tags": ["honeyasmr", "pourasmr", "liquidgold", "syrupPour", "viscousasmr"],
    },
    "slime": {
        "label": "Slime & Jelly",
        "subjects": [
            ("a mound of translucent blue slime", "blue-slime", "blue slime"),
            ("galaxy slime packed with fine glitter", "galaxy-slime", "galaxy slime"),
            ("a fluffy white cloud slime", "cloud-slime", "cloud slime"),
            ("clear slime loaded with pearl beads", "pearl-slime", "pearl slime"),
            ("a slab of soft yellow butter slime", "butter-slime", "butter slime"),
            ("a trembling orange jelly cube", "jelly-cube", "jelly cube"),
            ("a bowl of rainbow hydrogel orbs", "hydrogel-orbs", "hydrogel orbs"),
            ("a sheet of iridescent holo slime", "holo-slime", "holo slime"),
            ("mint slime studded with crunchy foam beads", "crunch-slime", "crunchy slime"),
            ("a wobbling raspberry jelly dome", "jelly-dome", "jelly dome"),
            ("thick rose-pink glossy slime", "rose-slime", "rose slime"),
            ("a block of firm coffee jelly", "coffee-jelly", "coffee jelly"),
            ("lavender slime with a metallic sheen", "metallic-slime", "metallic slime"),
            ("a giant clear jelly sphere", "jelly-sphere", "jelly sphere"),
        ],
        "actions": [
            ("two hands stretch and fold {subject} in a steady rhythm", "stretch-fold", "stretch and fold", [0]),
            ("a fingertip pokes {subject} in a slow satisfying rhythm", "rhythm-poke", "rhythm pokes", [1]),
            ("a palette knife spreads {subject} across the surface like frosting", "knife-spread", "knife spread", [3]),
            ("a clear acrylic plate presses {subject} perfectly flat", "plate-press", "plate press", [5]),
            ("sharp scissors cut clean strips through {subject}", "scissor-cut", "scissor cut", [4]),
            ("a whisk lifts {subject} and lets it cascade back down", "whisk-lift", "whisk cascade", [2]),
        ],
        "physics": [
            "it stretches into a thin glossy membrane before folding over itself, trapped bubbles popping",
            "each poke sinks in, holds, and rebounds as the surface slowly re-levels",
            "it wobbles in slow overlapping waves before settling perfectly still",
            "it spreads in a smooth even layer, edges creeping outward like lava",
            "each cut strip sags, stretches under its own weight, and slumps softly",
            "it flattens under the plate, bulging at the edges in a slow glossy bloom",
        ],
        "audio": [
            "thick squelches and tiny bubble pops",
            "wet clicks and long stretchy pulls",
            "soft sticky presses with a gentle release",
            "dense bubbly crackles, close-mic'd",
        ],
        "audio_by_action": {
            "stretch-fold": [1, 0], "rhythm-poke": [2, 0], "knife-spread": [0, 3],
            "plate-press": [2, 3], "scissor-cut": [0, 3], "whisk-lift": [1, 0],
        },
        "yt_titles": [
            "The pops in this {subject} 😮‍💨",
            "Stretching {subject} until it sings",
            "{subject} sounds better than it looks 🔊",
            "This {subject} wobble is hypnotic",
            "8 seconds of perfect slime sounds",
        ],
        "yt_desc": "Hands-on with {subject} — stretches, folds, and those thick bubbly pops. Headphones recommended.",
        "ig_hooks": [
            "The pops 🫧🔊",
            "Slime sounds > everything else",
            "Stretchy, glossy, perfect ✨",
            "The wobble at the end 😮‍💨",
            "Instant tingles, sound up 🎧",
        ],
        "fb_captions": [
            "The sound of {subject} being stretched is instant stress relief. Headphones on!",
            "8 seconds of {subject} doing its thing. Why is this so satisfying to watch?",
            "Tag someone who needs these slime sounds in their life right now.",
        ],
        "tags": ["slimeasmr", "slimevideo", "jellyasmr", "squishy", "bubblepops"],
    },
    "ice-melt": {
        "label": "Ice & Melting",
        "subjects": [
            ("a crystal-clear ice sphere on a warm copper plate", "sphere-copper", "ice sphere on copper"),
            ("a red rose frozen inside a melting ice block", "frozen-rose", "frozen rose"),
            ("a tower of stacked ice cubes under a warm lamp", "cube-tower", "ice cube tower"),
            ("a clear ice sphere dropped into a glass of warm amber tea", "sphere-tea", "ice sphere in tea"),
            ("a thin sheet of ice over a stone bowl of warm water", "ice-sheet", "thin ice sheet"),
            ("an ice diamond on a black heated skillet", "diamond-skillet", "ice diamond on skillet"),
            ("a frozen lemon wheel thawing on warm slate", "lemon-wheel", "frozen lemon wheel"),
            ("an intricate ice snowflake on dark warm glass", "snowflake-glass", "ice snowflake"),
            ("a small ice castle melting under golden light", "ice-castle", "melting ice castle"),
            ("blue-tinted glacier ice on a brushed steel plate", "glacier-chunk", "glacier ice chunk"),
            ("a frozen strawberry glazed in clear ice", "frozen-strawberry", "ice-glazed strawberry"),
            ("an ice hourglass thinning at the waist", "ice-hourglass", "ice hourglass"),
            ("a delicate ice leaf backlit on frosted glass", "ice-leaf", "ice leaf"),
            ("an ice cube pyramid on a mirror-polished tray", "cube-pyramid", "ice cube pyramid"),
        ],
        "actions": [
            ("{subject} melts in smooth accelerated timelapse", "timelapse-melt", "timelapse melt", [2, 0, 4]),
            ("warm water trickles gently over {subject}", "warm-trickle", "warm trickle", [0, 3]),
            ("{subject} slowly settles and shifts as its base melts away", "base-melt", "base melt", [5, 3]),
            ("a warm brass sphere is set on top of {subject} and begins sinking in", "brass-sink", "brass sphere sink", [0, 2]),
            ("{subject} cracks softly as the warmth reaches its core", "core-crack", "core crack", [1]),
            ("a heat lamp fades up over {subject}, surface turning glossy", "lamp-glaze", "lamp glaze", [2, 4]),
        ],
        "physics": [
            "meltwater beads and runs off in thin rivulets while faint wisps of steam curl upward",
            "an internal web of fractures spreads with sharp little ticks, refracting the light",
            "the surface turns glassy and wet first, edges rounding as the form softens",
            "drips gather at the lowest point and fall in a steady, patient rhythm",
            "trapped bubbles wobble free and rise as the ice thins around them",
            "the structure leans, releases, and settles as its melting base lets go",
        ],
        "audio": [
            "a gentle sizzle and slow rhythmic drips",
            "sharp crackling ticks as fractures spread",
            "soft trickling water over quiet room tone",
            "delicate melting creaks and a patient drip",
        ],
        "audio_by_action": {
            "timelapse-melt": [0, 3], "warm-trickle": [2, 0], "base-melt": [3, 0],
            "brass-sink": [0], "core-crack": [1], "lamp-glaze": [0, 3],
        },
        "yt_titles": [
            "Watching {subject} melt is pure therapy ❄️",
            "{subject} + warmth = the best 8 seconds today",
            "The cracks in {subject} sound incredible",
            "Melting {subject} in macro ❄️🔥",
            "8 seconds of ice doing its thing",
        ],
        "yt_desc": "{subject}, caught mid-melt in macro. Listen for the cracks and the slow, patient drips.",
        "ig_hooks": [
            "The cracking sound ❄️🔊",
            "Ice melt therapy, 8 seconds ✨",
            "Watch it crack from the inside 😮‍💨",
            "Fire and ice energy 🔥❄️",
            "The drip rhythm is perfect 🤍",
        ],
        "fb_captions": [
            "There's something meditative about watching {a_subject} slowly give in to the warmth. Sound on for the cracks.",
            "8 seconds of ice melting — surprisingly the calmest part of my day.",
            "The internal cracks in {a_subject} sound like tiny fireworks. Volume up!",
        ],
        "tags": ["icemelt", "iceasmr", "meltingice", "frozenasmr", "icecracking"],
    },
    "hydraulic-press": {
        "label": "Hydraulic Press",
        "subjects": [
            ("a transparent glass orange", "glass-orange", "glass orange", "glass"),
            ("a giant rainbow jawbreaker candy", "jawbreaker", "jawbreaker", "brittle"),
            ("a neat stack of wax crayons", "crayon-stack", "crayon stack", "soft"),
            ("a tall tower of layered kinetic sand", "sand-tower", "kinetic sand tower", "granular"),
            ("a dense memory-foam cube", "foam-cube", "memory foam cube", "foam"),
            ("a chocolate orb with a molten caramel core", "choco-orb", "chocolate orb", "shell"),
            ("a giant translucent gummy bear", "gummy-bear", "giant gummy bear", "rubbery"),
            ("a crystal-clear block of ice", "ice-block", "ice block", "brittle"),
            ("a honeycomb toffee brick", "toffee-brick", "toffee brick", "brittle"),
            ("a stack of pastel macarons", "macaron-stack", "macaron stack", "shell"),
            ("a geode chocolate egg", "geode-egg", "geode chocolate egg", "shell"),
            ("a sculpted butter swan", "butter-swan", "butter swan", "soft"),
            ("a coiled rope of soft clay", "clay-coil", "clay coil", "soft"),
            ("a frosted glass rose", "glass-rose", "glass rose", "glass"),
        ],
        "actions": [
            ("a hydraulic press descends slowly onto {subject}", "slow-press", "slow press"),
            ("a hydraulic press with a flat steel plate lowers onto {subject}", "flat-plate", "flat plate press"),
            ("a hydraulic press with a clear acrylic face presses down on {subject}", "clear-press", "clear press"),
            ("a hydraulic press closes on {subject} millimeter by millimeter", "mm-press", "millimeter press"),
            ("a hydraulic press pins {subject} and holds the pressure", "hold-press", "hold press"),
            ("a hydraulic press taps {subject} once, retreats, then commits fully", "tap-press", "tap then press"),
        ],
        # physics keyed by material class so each subject deforms correctly
        "physics_by_class": {
            "glass": "the surface webs with radiating cracks, holds one impossible moment, then bursts into a slow-motion bloom of glittering fragments",
            "brittle": "hairline fractures spider across it before it shatters outward in crisp, clean chunks",
            "soft": "it yields silently, bulging at the edges and spreading into a smooth, flattened disc",
            "granular": "the layers compress, bulge at the sides, and finally shear apart in a soft granular avalanche",
            "foam": "it compresses almost completely flat, holds, then slowly re-inflates back toward its shape",
            "shell": "the outer shell holds, dimples, then gives way with a clean crack as the inside is revealed",
            "rubbery": "it squashes and spreads dramatically, straining at the edges, refusing to break",
        },
        "audio": [
            "a building hydraulic creak, then one deep satisfying crunch",
            "the low hum of the press and a slow, resonant crack",
            "quiet mechanical strain that resolves in a muffled whump",
            "a rising metallic groan and a crisp final snap",
        ],
        # audio keyed by material class: brittle things crack, soft things don't
        "audio_by_class": {
            "glass": [0, 1, 3],
            "brittle": [0, 1, 3],
            "shell": [1, 3],
            "soft": [2],
            "granular": [0, 2],
            "foam": [2],
            "rubbery": [2],
        },
        "yt_titles": [
            "Hydraulic press vs {subject} 😳",
            "{subject} never stood a chance",
            "Watch {subject} meet the press",
            "The press wins again: {subject} edition",
            "8 seconds. One press. {subject}.",
        ],
        "yt_desc": "The hydraulic press meets {a_subject}. Slow pressure, one perfect moment of give — watch to the end.",
        "ig_hooks": [
            "It held on longer than expected 😳",
            "Press vs {subject}. No survivors.",
            "The final crack 🔊",
            "Slow pressure, big payoff 😮‍💨",
            "Don't blink at second 6 👀",
        ],
        "fb_captions": [
            "Everyone's got that one video genre they can't skip. Mine is hydraulic press vs {subject}.",
            "The tension before {a_subject} finally gives way... 8 perfect seconds.",
            "You know exactly how this ends and you'll still watch it twice.",
        ],
        "tags": ["hydraulicpress", "pressvideo", "crushingasmr", "satisfyingcrush", "pressasmr"],
    },
    "crystal-foods": {
        "label": "Crystal & Geode Foods",
        "subjects": [
            ("a loaf of amethyst crystal bread", "amethyst-bread", "amethyst bread"),
            ("a rose quartz layer cake", "rosequartz-cake", "rose quartz cake"),
            ("a citrine crystal cheese wheel", "citrine-cheese", "citrine cheese wheel"),
            ("an emerald crystal cucumber", "emerald-cucumber", "emerald cucumber"),
            ("a sapphire blueberry muffin", "sapphire-muffin", "sapphire muffin"),
            ("an opal crystal sushi roll", "opal-sushi", "opal sushi roll"),
            ("a geode chocolate easter egg", "geode-choc-egg", "geode chocolate egg"),
            ("a jade crystal head of broccoli", "jade-broccoli", "jade broccoli"),
            ("a garnet crystal pomegranate", "garnet-pomegranate", "garnet pomegranate"),
            ("a smoky quartz croissant", "quartz-croissant", "quartz croissant"),
            ("a turquoise crystal birthday cake slice", "turquoise-cake", "turquoise cake slice"),
            ("an obsidian crystal baguette", "obsidian-baguette", "obsidian baguette"),
            ("a pink tourmaline watermelon wedge", "tourmaline-melon", "tourmaline watermelon"),
            ("a golden topaz honey jar, solid crystal", "topaz-jar", "topaz honey jar"),
        ],
        "actions": [
            ("a chef's knife slices cleanly through {subject}", "knife-slice", "knife slice", [0, 1, 2]),
            ("a heavy cleaver splits {subject} down the middle", "cleaver-split", "cleaver split", [3]),
            ("a serrated bread knife saws slowly through {subject}", "bread-saw", "bread knife saw", [4, 1]),
            ("a cake server lifts a perfect wedge out of {subject}", "wedge-lift", "wedge lift", [5]),
            ("a mandoline shaves a thin crystalline sheet off {subject}", "mandoline-shave", "mandoline shave", [1, 2]),
            ("gloved hands crack {subject} open along its seam", "hand-crack", "hand crack", [3]),
        ],
        "physics": [
            "the slice falls away to reveal a glittering geode interior, druzy crystals catching the light",
            "the cut plane is perfectly faceted, refracting rainbow flecks across the table",
            "tiny crystal grains sparkle loose from the cut edge and scatter like sugar",
            "the two halves part to expose concentric bands of color around a hollow crystal heart",
            "each sawing pass releases a fine shimmer of crystal dust",
            "the wedge lifts free with clean faceted walls, glinting as it turns",
        ],
        "audio": [
            "a crunchy crystalline slice with faint chimes",
            "a deep mineral crack and the sparkle of settling grains",
            "a slow gritty saw with tiny glassy tinks",
            "one clean split, then delicate crystal chimes",
        ],
        "audio_by_action": {
            "knife-slice": [0], "cleaver-split": [1, 3], "bread-saw": [2],
            "wedge-lift": [0], "mandoline-shave": [0], "hand-crack": [1, 3],
        },
        "yt_titles": [
            "Cutting {a_subject} 💎 wait for the inside",
            "{a_subject} has a GEODE inside 🤯",
            "Slicing {subject} in macro 💎",
            "The interior of this {subject} is unreal",
            "8 seconds of crystal food perfection",
        ],
        "yt_desc": "The knife goes in, and {a_subject} reveals a glittering geode interior. Crystal-food ASMR in 8 seconds.",
        "ig_hooks": [
            "The inside 💎😮",
            "Geode food supremacy ✨",
            "Wait for the reveal 💎",
            "Nature could never 😮‍💨",
            "Crystal crunch, sound on 🔊",
        ],
        "fb_captions": [
            "What if your food was made of crystal? cutting {a_subject} might be the prettiest thing you see today.",
            "The geode reveal inside {a_subject} is incredible. Watch to the end!",
            "8 seconds of crystal-food magic. Which one should we cut next?",
        ],
        "tags": ["crystalfood", "geodefood", "crystalasmr", "gemfood", "geodereveal"],
    },
    "macro-crunch": {
        "label": "Macro Crunch & Brittle",
        "subjects": [
            ("a frost-covered autumn leaf", "frost-leaf", "frosted leaf", "a fingertip presses down on"),
            ("the caramelized sugar crust of a crème brûlée", "brulee-crust", "crème brûlée crust", "the back of a spoon taps"),
            ("a thin sheet of ice over a shallow puddle", "puddle-ice", "puddle ice", "a boot heel presses slowly onto"),
            ("a dome of spun powdered sugar", "sugar-dome", "sugar dome", "a dessert spoon descends onto"),
            ("a tall swirl of crisp white meringue", "meringue-swirl", "meringue swirl", "a fork presses slowly into"),
            ("a slab of golden honeycomb toffee", "honeycomb-toffee", "honeycomb toffee", "two hands snap"),
            ("a perfectly dried rose", "dried-rose", "dried rose", "fingertips slowly close around"),
            ("a paper-thin chocolate shell dome", "choc-shell", "chocolate shell", "a warm spoon cracks"),
            ("a sheet of salt-crusted caramel glass", "caramel-glass", "caramel glass", "a knife handle taps"),
            ("a crisp taco shell", "taco-shell", "taco shell", "a palm presses gently down on"),
            ("a wafer-thin gingerbread tile", "gingerbread-tile", "gingerbread tile", "two thumbs snap"),
            ("a freeze-dried strawberry", "freezedried-berry", "freeze-dried strawberry", "fingertips squeeze"),
            ("an intricate isomalt sugar sculpture", "sugar-sculpture", "sugar sculpture", "a metal spoon taps"),
            ("a sheet of phyllo pastry stack", "phyllo-stack", "phyllo stack", "a chef's palm compresses"),
        ],
        "actions": [],  # action is baked into each subject for natural grammar
        "physics": [
            "clean break lines race across the surface as fine dust falls in slow motion",
            "it resists for a heartbeat, then gives way all at once in a crisp collapse",
            "shards separate along natural fault lines and settle in a delicate pile",
            "the crust cracks in an expanding web before the pieces tip inward",
            "flakes lift and shear away, catching the light as they drift down",
            "the structure crumples in stages, each layer failing with its own tiny snap",
        ],
        "audio": [
            "a delicate brittle crackle, close-mic'd",
            "one sharp snap followed by soft settling flakes",
            "an airy shattering crunch",
            "crisp fracturing with a fine powdery hiss",
        ],
        "yt_titles": [
            "The CRACK of {subject} 😮‍💨",
            "Breaking {subject} in extreme macro",
            "{subject} shatters perfectly",
            "This crunch will live in your head 🔊",
            "8 seconds of the crispiest sound online",
        ],
        "yt_desc": "Extreme macro on {subject} at the exact moment it gives way. One perfect crack, close-mic'd.",
        "ig_hooks": [
            "THE CRUNCH 🔊😮‍💨",
            "Macro crack compilation starter pack ✨",
            "Wait for the break 👀",
            "Crispy content only 🤌",
            "Headphones. Trust me. 🎧",
        ],
        "fb_captions": [
            "The sound of {subject} cracking in macro is weirdly perfect. Volume up!",
            "8 seconds, one crack, endless replays. Why is this so satisfying?",
            "That first crack of {subject} — you know the feeling.",
        ],
        "tags": ["crunchasmr", "macroasmr", "crackasmr", "brittlecrunch", "crispysounds"],
    },
}

# ---------------------------------------------------------------------------
# Hashtag pools
# ---------------------------------------------------------------------------

BASE_TAGS = [
    "asmr", "satisfying", "oddlysatisfying", "satisfyingvideo", "relaxing",
    "asmrsounds", "asmrvideo", "sleepaid", "tingles", "calm", "stressrelief",
    "aivideo", "aiart", "viral", "fyp", "shorts", "reels",
]


def make_ig_tags(cat_tags):
    tags = list(dict.fromkeys(cat_tags + BASE_TAGS))
    picked = tags[:5] + rng.sample(tags[5:], k=min(12, len(tags) - 5))
    return " ".join(f"#{t.lower()}" for t in picked)


def make_fb_tags(cat_tags):
    picked = cat_tags[:2] + ["asmr", "satisfying"]
    return " ".join(f"#{t.lower()}" for t in picked)


def make_yt_tags(cat_tags):
    return ", ".join(cat_tags + ["asmr", "satisfying", "oddly satisfying", "8 second video", "ai video", "shorts"])


# ---------------------------------------------------------------------------
# Prompt assembly
# ---------------------------------------------------------------------------

def with_article(s):
    return ("an " if s[0].lower() in "aeiou" else "a ") + s


def cap_first(s):
    return s[0].upper() + s[1:] if s else s


def build_prompt(camera, action_sentence, physics, lighting, surface, audio, loop, variant_clause=None):
    parts = [camera, action_sentence, physics]
    if variant_clause:
        parts.append(variant_clause)
    parts += [lighting, surface, audio, "no music, no voice", loop]
    return ", ".join(parts)


def titleize(slug):
    return " ".join(w.capitalize() for w in slug.split("-"))


def gen_category(cat_key, cat, start_id):
    """Yield PER_CATEGORY video dicts for one category."""
    subjects = cat["subjects"]
    actions = cat["actions"]

    if actions:
        pairs = [(s, a) for s in subjects for a in actions]
    else:
        # macro-crunch: opener verb phrase is baked into the subject tuple
        pairs = [(s, None) for s in subjects]

    rng.shuffle(pairs)

    videos = []
    variant_cycle = 0
    i = 0
    while len(videos) < PER_CATEGORY:
        if i < len(pairs):
            subject, action = pairs[i]
            variant = None
        else:
            subject, action = pairs[i % len(pairs)]
            variant = VARIANTS[variant_cycle % len(VARIANTS)]
            if i % len(pairs) == len(pairs) - 1:
                variant_cycle += 1
        i += 1

        subj_phrase, subj_slug, subj_display = subject[0], subject[1], subject[2]

        if action:
            action_sentence = action[0].format(subject=subj_phrase)
            act_slug = action[1]
        else:
            # baked-in opener, e.g. "a fingertip presses down on" + subject
            opener = subject[3]
            action_sentence = f"{opener} {subj_phrase}"
            act_slug = "macro-break"

        if "physics_by_class" in cat:
            physics = cat["physics_by_class"][subject[3]]
        elif action and len(action) > 3:
            # physics lines compatible with this specific action
            physics = rng.choice([cat["physics"][i] for i in action[3]])
        else:
            physics = rng.choice(cat["physics"])

        if "audio_by_class" in cat:
            audio = rng.choice([cat["audio"][i] for i in cat["audio_by_class"][subject[3]]])
        elif "audio_by_action" in cat and act_slug in cat["audio_by_action"]:
            audio = rng.choice([cat["audio"][i] for i in cat["audio_by_action"][act_slug]])
        else:
            audio = rng.choice(cat["audio"])

        slug = f"{subj_slug}-{act_slug}"
        variant_clause = None
        if variant:
            slug = f"{slug}-{variant[0]}"
            variant_clause = variant[1]

        prompt = build_prompt(
            camera=rng.choice(CAMERAS),
            action_sentence=action_sentence,
            physics=physics,
            lighting=rng.choice(LIGHTING),
            surface=rng.choice(SURFACES),
            audio=audio,
            loop=rng.choice(LOOP_ENDINGS),
            variant_clause=variant_clause,
        )

        vid = start_id + len(videos)
        fmt = {"subject": subj_display, "a_subject": with_article(subj_display)}
        yt_title = cap_first(rng.choice(cat["yt_titles"]).format(**fmt))
        if len(yt_title) > 90:
            yt_title = yt_title[:87] + "..."

        videos.append({
            "id": vid,
            "category": cat_key,
            "category_label": cat["label"],
            "slug": f"{vid:04d}-{slug}",
            "name": titleize(slug),
            "subject_display": subj_display,
            "prompt": prompt,
            "yt_title": yt_title,
            "yt_desc": cap_first(cat["yt_desc"].format(**fmt)),
            "ig_hook": rng.choice(cat["ig_hooks"]),
            "fb_caption": cap_first(rng.choice(cat["fb_captions"]).format(**fmt)),
            "cat_tags": cat["tags"],
        })
    return videos


def write_video(v):
    folder = ROOT / v["category"] / v["slug"]
    folder.mkdir(parents=True, exist_ok=True)

    (folder / "prompt.txt").write_text(v["prompt"] + "\n", encoding="utf-8")

    ig_tags = make_ig_tags(v["cat_tags"])
    fb_tags = make_fb_tags(v["cat_tags"])
    yt_tags = make_yt_tags(v["cat_tags"])

    upload = f"""# {v['name']}

**Category:** {v['category_label']} · **Video #{v['id']:04d}** · 8 sec · vertical 9:16

## Higgsfield Prompt

```
{v['prompt']}
```

---

## YouTube Shorts

**Title:**
{v['yt_title']} #Shorts

**Description:**
{v['yt_desc']}
Subscribe for a new 8-second satisfying video every day.
#Shorts #ASMR #Satisfying #{v['cat_tags'][0]}

**Tags:**
{yt_tags}

---

## Instagram Reels

**Caption:**
{v['ig_hook']}
{v['subject_display'].capitalize()} — 8 seconds of pure satisfaction. Follow for daily ASMR ✨
.
.
.
{ig_tags}

---

## Facebook Reels

**Caption:**
{v['fb_caption']}
{fb_tags}
"""
    (folder / "upload-info.md").write_text(upload, encoding="utf-8")


def main():
    all_videos = []
    next_id = 1
    for cat_key, cat in CATEGORIES.items():
        vids = gen_category(cat_key, cat, next_id)
        all_videos.extend(vids)
        next_id += len(vids)

    # hard guarantees: unique prompts, unique folder slugs
    prompts = [v["prompt"] for v in all_videos]
    slugs = [f"{v['category']}/{v['slug']}" for v in all_videos]
    assert len(all_videos) == PER_CATEGORY * len(CATEGORIES), len(all_videos)
    assert len(set(prompts)) == len(prompts), "duplicate prompt detected"
    assert len(set(slugs)) == len(slugs), "duplicate folder detected"

    for v in all_videos:
        write_video(v)

    with (ROOT / "index.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "video_name", "category", "folder", "youtube_title"])
        for v in all_videos:
            w.writerow([f"{v['id']:04d}", v["name"], v["category_label"],
                        f"{v['category']}/{v['slug']}", v["yt_title"]])

    print(f"Generated {len(all_videos)} videos across {len(CATEGORIES)} categories.")


if __name__ == "__main__":
    main()
