# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd172', 'agency_client', 'B', 'library', 'ഈ രഹസ്യ കരാർ കൂട്ടുകാരന് അയച്ചു\nകൊടുക്കൂ', [('A', 'wide', 'അനൂപേ, ബിസിനസ് തുടങ്ങുന്ന കൂട്ടുകാരൻ പുതിയ ക്ലയന്റിനെ കാണുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എൻഡിഎ ഒപ്പിടാതെ പ്രോജക്റ്റ് ഡീറ്റെയിൽസ് അയക്കാമോ?'), ('A', 'A', 'രഹസ്യ സ്വഭാവമുള്ള വിവരങ്ങൾ എഴുതി ഒപ്പിടണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ നമ്മുടെ ഐഡിയ വേറെ ആരും എടുക്കും.')],
 'പുതിയ ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['nda'][0], theme='new',
 cap_ml='ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാർക്ക് ഈ വിവരം ഉപകാരപ്പെടും. ഇത് അവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this useful business tip with a friend who is starting out.',
 cap_mg='Business cheyyunna kootukarkku ee vivaram upakarappadum. Ithu avarkku ayachu kodukku.')

