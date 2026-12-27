from dataclasses import dataclass

from Options import Toggle, Choice, FreeText, Range, PerGameCommonOptions, DeathLink, NamedRange, OptionGroup

class StartingPosition(Choice):
    """ 
Vanilla [DEFAULT] #A new file starts where the Odyssey drops Mario off, as normal.
Overworld #A new file starts at a random sub-area exit in the first kingdom instead of at the Odyssey.
Max #A new file starts at a random sub-area exit in the first kingdom, or inside a sub-area you can still walk back out of.
Odyssey # A new save file starts inside the Odyssey, so you do not see what kingdom you are in until you step outside.    
    """
    display_name = 'Starting Position'
    vanilla = 0
    overworld = 1
    max = 2
    odyssey = 3
    default = 0

class Goal(Choice):
    """Sets the completion goal. This is the kingdom you must get the last story multi moon in to win the game.
    Valid options: Metro (A Traditional Festival), Luncheon (Cookatiel Showdown), Moon (Beat the game), Dark (Arrival at Rabbit Ridge), Darker (A Long Journey's End)"""
    display_name = "Goal"
    option_sand = 2
    option_lake = 4
    option_metro = 7
    option_luncheon = 10
    option_moon = 13
    option_dark = 15
    option_darker = 16
    default = 13  # default to moon

class RandomizePaintings(Choice):
    """
    Determines how paintings are randomized.
    Disabled: No paintings are random
    Core: The standard 10 paintings
    Extre: All 16 kingdoms have paintings and are randomized with one another
    """
    display_name = "Randomize Paintings"
    disabled = 0
    core = 1
    extra = 2
    default = 0

class RandomizeKingdomOrder(Toggle):
    """Randomizes the Kingdom Order"""
    display_name = "Randomize Kingdom Order"

class LoadingZones(Choice):
    """Determines how Loading Zones are Randomized
    Off: Loading Zones keep their original destination
    Small Chains: Loading Zones are connected in shorter sequences
    Standard: Loading Zones are connected in standard sequences
    Long Chains: Loading Zones are connected in longer sequences
    Limited: Loading Zones swap sub-areas but never connect
    """
    display_name = "Loading Zone Randomization"
    off = 0
    small_chains = 1
    standard = 2
    long_chains = 3
    limited = 4
    default = 2

class LogicLevel(Choice):
    """Determines what Logic Difficulty is played on"""
    display_name = "Logic Level"
    beginner = 0
    advanced = 1
    expert = 2
    glitched = 3
    default = 1

class StorySanity(Choice):
    """Adds story progression moons to the pool."""
    display_name = "Randomize Story Moons"
    option_single_moons = 1
    option_multi_moons = 2
    option_all = 3
    option_off = 0
    default = 0 # default to off

class MoonRocks(Toggle):
    """Adds Moon Rocks to the pool.
    This option is ignored for goals that do not include post game
    unless Entrance Randomization is enabled."""
    display_name = "Randomize Moon Rocks"

class ShopSanity(Choice):
    """Adds various shop items to the pool.
    shuffle: shuffles outfits amongst themselves keeping them in your game."""
    display_name = "Randomize Shops"
    option_shuffle = 1
    option_outfits  = 2
    option_non_outfits = 3
    option_all = 4
    option_off = 0
    default = 0  # default to off

class RandomizeMoonColors(Choice):
    """Changes the color of moons.
    kingdom : shuffles color dependent on kingdom (all moons in one kingdom will be the same color similar to the original implementation)
    item : color is dependent on the item at the location (SMO items only)
    classification : color is dependent on the item classification of the item at the location
    random : randomizes the colors instead of using the default set.
    chaos : colors are completely random for each moon individually."""
    display_name = "Randomize Moon Colors"
    option_off = 0
    option_kingdom_random = 1
    option_item = 2
    option_classification = 3
    option_item_random = 4
    option_classification_random = 5
    option_chaos = 6
    default = 0
    #visibility = 0b1101

class MoonRequirement(Range):
    """
    How many total moons you need to beat the game
    """
    display_name = "Moon Requirement"
    range_start = 1
    range_end = 657
    default = 124


class ExtraMoons(NamedRange):
    """
    Sets the multiplier for the number of extra moons available in the pool for each kingdom.
    Default: some = 1.2x moons
    """
    range_start = 100
    range_end = 1000
    special_range_names = {
        "none": 100,
        "some": 120,
        "more": 150,
        "many": 175,
        "double": 200,
    }

    display_name = "Extra Moons"


    default = 120  # default to some

class RequirementDifficulty(Choice):
    """
    Easy: kingdoms with fewer moons and earlier kingdoms need fewer.
    Normal: vanilla requirement distribution.
    Hard: kingdoms with fewer moons and earlier kingdoms need more, capped at 30% of each kingdom’s moons.
    Harder: randomly assigns each eligible kingdom 0 to 40% of its moons, preserving the total.
    Hardest: randomly assigns each eligible kingdom 0 to 60% of its moons, preserving the total.
    Insane: randomly assigns each eligible kingdom 0 to 80% of its moons, preserving the total.
    Max: randomly assigns each eligible kingdom 0 to its max moons, preserving the total.
    """
    display_name = "Requirement Difficulty"
    easy = 0
    normal = 1
    hard = 2
    harder = 3
    hardest = 4
    insane = 5
    max = 6
    default = 1



class SMODeathLink(DeathLink):
    __doc__ = DeathLink.__doc__ + "\n    In Super Mario Odyssey, Mario dying in any way sends a death and receiving a death causes Mario to die where he stands."

class SMORegionalCoinSanity(Choice):
    """
        Add Regional Coins to the pool.
        groups: Each group of regional coins is a check.
        individual: Each regional coin is a check.
    """
    option_off = 0
    option_groups = 1
    option_individual = 2

    default = 0
    display_name = "Randomize Regional Coins"

class AbilitySanity(Toggle):
    """
        Add Abilities to the pool.
        This includes all of Mario's default movement options.
    """

    display_name = "Randomize Abilities"

class CaptureSanity(Toggle):
    """Randomizes Captures.
    Warning this is an experimental feature!
    NOT ALL Captures have logic, use at YOU OWN RISK!
    Logic for post game is still missing.
    """
    display_name = "Randomize Captures"
    #visibility = 0b1101

class WorldPeace(Choice):
    """
    Story Progression: The Chapel Door only needs the moon requirements.
    On Kingdom Complete: The chapel door stays shut until you leave for every kingdom, but leaving a kingdom for another one automatically brings it to peace
    Required: The chapel door stays shut until world peace is achieved in every kingdom.
    """
    display_name = "World Peace"
    story_progression = 0
    kingdom_complete = 1
    required = 2
    default = 0

class MoonRockKey(Toggle):
    """Each Moon Rock kingdom has a randomized kingdom moon that must be found before Mario can open that kingdom’s Moon Rock."""
    display_name = "Moon Rock Key"

class StartingInventory(Choice):
    """
    Scarce: Start with just a single jump and a cap throw.
    Normal: Start with 2 captures and an extra ability
    Plentiful: Start with 4 captures and 2 extra abilities.
    """
    display_name = "Starting Inventory"
    scarce = 0
    normal = 1
    plenitful = 2
    default = 1




@dataclass
class SMOOptions(PerGameCommonOptions):
    goal: Goal
    story : StorySanity
    regional_coins : SMORegionalCoinSanity
    trick_logic : LogicLevel
    extra_moons : ExtraMoons
    shop_sanity : ShopSanity
    # replace: ReplaceUnneededMoons
    colors : RandomizeMoonColors
    requirements : 
    capture_sanity : CaptureSanity
    ability_sanity : AbilitySanity
    entrance_randomization : LoadingZones
    death_link : SMODeathLink

option_groups = [
    OptionGroup(
        "Core Randomization",
        [Goal, StartingPosition, RandomizePaintings, RandomizeKingdomOrder, LoadingZones, LogicLevel, MoonRequirement, ExtraMoons, RequirementDifficulty, DeathLink, StartingInventory] 
    ),
    OptionGroup(
        "Sanities"
        [ShopSanity, StorySanity, CaptureSanity, SMORegionalCoinSanity, AbilitySanity, MoonRocks, MoonRockKey, WorldPeace]
    )
]