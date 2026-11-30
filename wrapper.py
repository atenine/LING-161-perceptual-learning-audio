import pyttsx3
engine = pyttsx3.init() # object creation

# RATE
rate = engine.getProperty('rate')   # getting details of current speaking rate
print (rate)                        # printing current voice rate
engine.setProperty('rate', 125)     # setting up new voice rate

# VOLUME
volume = engine.getProperty('volume')   # getting to know current volume level (min=0 and max=1)
print (volume)                          # printing current volume level
engine.setProperty('volume',1.0)        # setting up volume level  between 0 and 1

# VOICE
voices = engine.getProperty('voices')       # getting details of current voice
#engine.setProperty('voice', voices[0].id)  # changing index, changes voices. o for male
engine.setProperty('voice', voices[1].id)   # changing index, changes voices. 1 for female

# ---------------------------------------------
# generate the original audio (sentences)
# ---------------------------------------------

with open('f_sentences_f.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/f_sentences_audio/f_sentence_' + str(i) + '_f.mp3')

with open('f_sentences_s.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/f_sentences_audio/f_sentence_' + str(i) + '_s.mp3')

with open('s_sentences_s.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/s_sentences_audio/s_sentence_' + str(i) + '_s.mp3')

with open('s_sentences_f.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/s_sentences_audio/s_sentence_' + str(i) + '_f.mp3')

with open('filler_sentences.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/filler_sentences_audio/filler_sentence_' + str(i) + '.mp3')

with open('nonword_sentences.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'experiment_audio/nonword_sentences_audio/nonword_sentence_' + str(i) + '.mp3')

engine.save_to_file('es', 'es.mp3')
engine.save_to_file('ef', 'ef.mp3')

# ---------------------------------------------
# generate the original audio (words)
# ---------------------------------------------

with open('f_words.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/f_words/f_word_' + str(i) + '.mp3')

with open('f_words_s.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/f_words/f_word_' + str(i) + '_s.mp3')

with open('s_words.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/s_words/s_word_' + str(i) + '.mp3')

with open('s_words_f.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/s_words/s_word_' + str(i) + '_f.mp3')

with open('filler_words.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/filler_words/filler_word_' + str(i) + '.mp3')

with open('nonwords.txt') as file:
    i = 0
    for line in file:
        i += 1
        engine.save_to_file(line, 'norris_audio/filler_words/nonword_' + str(i) + '.mp3')

engine.runAndWait()