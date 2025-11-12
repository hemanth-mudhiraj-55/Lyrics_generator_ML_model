import numpy as np
import random
import re
from logger import get_logger
from exception import CustomException
import sys

logger = get_logger(__name__)

class TextGenerator:
    def __init__(self):
        self.templates = {
            'pop': {
                'happy': [
                    "Shining like {metaphor}, feeling so {emotion}\n{positive_phrase}, never saying goodbye",
                    "{action} under the {setting}, hearts beating {description}\nThis {adjective} feeling makes me want to {verb}",
                    "Colors seem {adjective} when you're by my side\nWith you I've got nothing left to {verb}"
                ],
                'romantic': [
                    "Your eyes are like {metaphor}, {description}\nI get lost in them whenever {situation}",
                    "Whispering {adjective} nothings under {setting}\nSeeing our future in your {feature}",
                    "Every {sense} electric, every {noun} so {adjective}\nYou make my {ordinary_thing} feel so {positive_adj}"
                ]
            },
            'rock': {
                'energetic': [
                    "{action} loud, {action} the {object}\n{rebellious_phrase} shining in our eyes",
                    "{instrument} screaming, {instrument} beating {description}\nStanding with the {group}, standing with the {quality}",
                    "Turn the {object} up until the {thing} breaks\nFor all the {negative_thing} we couldn't {verb}"
                ],
                'angry': [
                    "{negative_thing} and {negative_thing}\nNothing's ever quite as bad as it seems",
                    "{body_part} grinding, {body_part} clenched up {description}\nGonna stand and face the {negative_thing}",
                    "Blood is {action}, temper's running {description}\nFighting {challenge} I wish I'd never {verb}"
                ]
            },
            'hiphop': {
                'confident': [
                    "From the {low_place} to the {high_place}, now I'm looking {direction}\nWearing my {achievement} like it's my {royal_item}",
                    "{valuable_thing} stacking {description}, goals are getting {adjective}\nLiving like a {successful_person}, man I'm feeling {adjective}",
                    "They {negative_action} every step, said I'd never {achievement}\nNow I'm counting {success_metric} while they watch and {verb}"
                ]
            },
            'country': {
                'melancholy': [
                    "{rural_item} and {sad_item}, memories of {person}\n{drink} can't wash away the {emotion}, no matter what I {verb}",
                    "That old {vehicle} we used to {action} down {place}\nNow it just reminds me of the {negative_thing} and the {negative_thing}",
                    "{nostalgic_item} and {old_item}, {memory_description}\nRemembering what could have {verb}"
                ]
            }
        }
        
        self.word_bank = {
            'metaphor': ['diamonds', 'the ocean', 'summer rain', 'golden fields', 'starlight'],
            'emotion': ['alive', 'free', 'amazing', 'wonderful', 'ecstatic'],
            'positive_phrase': ['Living the dream', 'Chasing sunshine', 'Finding paradise', 'Catching happiness'],
            'action': ['Dancing', 'Singing', 'Laughing', 'Smiling', 'Shining', 'Screaming', 'Breaking'],
            'setting': ['moonlight', 'sunlight', 'starlight', 'city lights', 'neon glow'],
            'description': ['fast', 'slow', 'free', 'wild', 'proud', 'strong'],
            'adjective': ['brighter', 'better', 'warmer', 'sweeter', 'stronger'],
            'verb': ['fly', 'dance', 'sing', 'shine', 'believe', 'achieve'],
            'situation': ['I\'m with you', 'we\'re together', 'you look at me', 'you smile'],
            'feature': ['eyes', 'smile', 'touch', 'voice', 'heart'],
            'sense': ['touch', 'kiss', 'glance', 'whisper', 'moment'],
            'noun': ['kiss', 'touch', 'moment', 'glance', 'promise'],
            'ordinary_thing': ['ordinary life', 'daily routine', 'normal day', 'simple world'],
            'positive_adj': ['complete', 'amazing', 'perfect', 'wonderful', 'magical'],
            'object': ['volume', 'music', 'sound', 'bass', 'beat'],
            'thing': ['speakers', 'walls', 'silence', 'darkness'],
            'negative_thing': ['broken promises', 'shattered dreams', 'empty words', 'lost hopes'],
            'body_part': ['Teeth', 'Fists', 'Hands', 'Jaw'],
            'challenge': ['battles', 'demons', 'darkness', 'struggles'],
            'low_place': ['bottom', 'streets', 'ground', 'concrete'],
            'high_place': ['top', 'peak', 'summit', 'pinnacle'],
            'direction': ['down', 'up', 'around', 'forward'],
            'achievement': ['success', 'victory', 'achievements', 'dreams'],
            'royal_item': ['crown', 'throne', 'scepter', 'kingdom'],
            'valuable_thing': ['Money', 'Success', 'Dreams', 'Goals'],
            'successful_person': ['champion', 'king', 'boss', 'legend'],
            'negative_action': ['doubted', 'mocked', 'questioned', 'undermined'],
            'success_metric': ['profits', 'wins', 'success', 'achievements'],
            'rural_item': ['Dusty roads', 'Empty bottles', 'Old guitars', 'Faded jeans'],
            'sad_item': ['broken hearts', 'empty promises', 'faded memories', 'lost dreams'],
            'person': ['you', 'us', 'better times', 'what we had'],
            'drink': ['Whiskey', 'Beer', 'Tears', 'Time'],
            'vehicle': ['truck', 'car', 'train', 'road'],
            'place': ['lover\'s lane', 'memory road', 'heartbreak street', 'nostalgia avenue'],
            'nostalgic_item': ['Old photographs', 'Faded letters', 'Ancient melodies', 'Yellowed pages'],
            'old_item': ['forgotten dreams', 'ancient memories', 'dusty hopes', 'weathered smiles'],
            'memory_description': ['stories untold', 'whispers of yesterday', 'echoes of laughter', 'shadows of love'],
            'instrument': ['Guitars', 'Drums', 'Bass', 'Vocals'],
            'group': ['rebels', 'fighters', 'survivors', 'dreamers'],
            'quality': ['proud', 'strong', 'brave', 'free']
        }
    
    def generate_lyrics(self, genre, mood, theme):
        """Generate new lyrics based on genre, mood and theme"""
        try:
            logger.info(f"Generating new lyrics for {genre}, {mood}, {theme}")
            
            # Get appropriate templates for the genre and mood
            genre_templates = self.templates.get(genre, self.templates['pop'])
            mood_templates = genre_templates.get(mood, list(genre_templates.values())[0])
            
            if not mood_templates:
                # Fallback template
                template = "A {mood} {genre} song about {theme}\nWith melodies that touch the heart\nAnd rhythms that never part"
            else:
                template = random.choice(mood_templates)
            
            # Fill in the template
            lyrics = self.fill_template(template, genre, mood, theme)
            
            # Add variation - sometimes generate multiple stanzas
            if random.random() > 0.5:
                lyrics += "\n\n" + self.generate_second_stanza(genre, mood, theme)
            
            logger.info("Lyrics generated successfully")
            return lyrics
            
        except Exception as e:
            logger.error(f"Error generating lyrics: {e}")
            return self.generate_fallback_lyrics(genre, mood, theme)
    
    def fill_template(self, template, genre, mood, theme):
        """Fill template with random words from word bank"""
        filled = template
        
        # Replace theme-related placeholders first
        filled = filled.replace('{theme}', theme)
        filled = filled.replace('{genre}', genre)
        filled = filled.replace('{mood}', mood)
        
        # Replace other placeholders
        for placeholder, word_list in self.word_bank.items():
            if f'{{{placeholder}}}' in filled:
                filled = filled.replace(f'{{{placeholder}}}', random.choice(word_list), 1)
        
        return filled
    
    def generate_second_stanza(self, genre, mood, theme):
        """Generate a second stanza for the song"""
        second_line_templates = [
            "Feeling the {emotion} in every single way\n{positive_phrase} throughout the day",
            "With every beat, my heart wants to {verb}\nThis {adjective} feeling I will never {negative_verb}",
            "Lost in the {setting}, found in the {emotion}\nWriting the chapters of our {positive_noun}",
            "The {metaphor} guides us through the {challenge}\nMaking every moment feel so {adjective}",
            "Through the {difficulty} and the {challenge}\nOur {bond} will always {persist_verb}"
        ]
        
        template = random.choice(second_line_templates)
        
        # Extend word bank for second stanza
        extended_bank = self.word_bank.copy()
        extended_bank.update({
            'negative_verb': ['lose', 'forget', 'regret', 'abandon'],
            'positive_noun': ['story', 'journey', 'legacy', 'destiny'],
            'difficulty': ['storms', 'darkness', 'struggles', 'challenges'],
            'bond': ['love', 'connection', 'friendship', 'bond'],
            'persist_verb': ['remain', 'endure', 'persist', 'survive']
        })
        
        filled = template
        for placeholder, word_list in extended_bank.items():
            if f'{{{placeholder}}}' in filled:
                filled = filled.replace(f'{{{placeholder}}}', random.choice(word_list))
        
        return filled
    
    def generate_fallback_lyrics(self, genre, mood, theme):
        """Generate fallback lyrics if template generation fails"""
        fallbacks = [
            f"A {mood} {genre} song about {theme}\nWith words that dance and melodies that gleam\nCreating beauty beyond any dream",
            f"In this {mood} {genre} tune about {theme}\nEvery note feels perfectly right\nShining beautifully through the night",
            f"{mood.capitalize()} {genre} rhythms, stories of {theme}\nWeaving magic in every line\nMaking moments truly divine"
        ]
        return random.choice(fallbacks)