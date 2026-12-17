# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('pzk001', 'new_product_price', 'A', 'പുതിയ ഉൽപ്പന്നം വില\nഎങ്ങനെ നിശ്ചയിക്കും?', [('W', 'wide', 'പുതിയ ഉൽപ്പന്നം വില നിശ്ചയിക്കുമ്പോൾ മുരളിക്ക് കച്ചവടത്തിൽ നഷ്ടമുണ്ടോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ വിലയിടുന്നതിന് മുമ്പ് മുരളി എല്ലാ ചെലവും കൃത്യമായി എണ്ണിയിരുന്നോ?'), ('W', 'close', 'മെറ്റീരിയൽ ചെലവ് മാത്രം കൂട്ടിയാൽ മതിയെന്ന് കരുതുന്നോ?'), ('K', 'wide', 'സ്റ്റോക്ക്, പാക്കിംഗ്, വാടക, ബില്ലുകൾ, ഡെലിവറി എന്നിവയെല്ലാം ഉൾപ്പെടുത്തണം.'), ('K', 'panel:bank', 'ഓൺലൈൻ ഗേറ്റ്\u200cവേ ചാർജുകളും റിട്ടേൺ നഷ്ടവും കൂടി കണക്കാക്കണം.'), ('W', 'think:laptop', 'ഇവ ചേർത്ത് കോസ്റ്റ് പ്ലസ് വില നോക്കണോ?'), ('K', 'panel:scale', 'അതെ, കോസ്റ്റ് കൂടെ നിന്റെ മാർജിനും ചേർത്ത് വില നിശ്ചയിക്കുക.'), ('K', 'panel:tick', 'മറ്റ് ബിസിനസ്സുകളുടെ വില വെറും ഒരു റഫറൻസാണ്, അതിൽ മാത്രം ആശ്രയിക്കേണ്ടതില്ല.'), ('W', 'gag:shake', 'അയ്യോ! എല്ലാം കണക്കാക്കാൻ സമയം ഇല്ലേ!'), ('K', 'react:laugh', 'ചിന്തിക്കേണ്ട, ഓരോ ചെലവും പട്ടികപ്പെടുത്തി നോക്കിയാൽ എളുപ്പം.'), ('W', 'close', 'ഇത് എന്റെ ബിസിനസ് പ്ലാനിൽ ഉൾപ്പെടുത്താം.')],
 'എല്ലാ ചെലവുകളും എണ്ണൂ\nമാർജിൻ കണക്കാക്കൂ', topics.CTAS['price'][0], example='മുരളി', theme='new', opener='phone',
 cap_ml='വില നിശ്ചയിക്കുമ്പോൾ സ്റ്റോക്ക്, വാടക, ഗേറ്റ്\u200cവേ ചാർജ്, റിട്ടേൺ എന്നിവ ഉൾപ്പെടുത്തുക. മാർജിനും മത്സര വിലയും പരിശോധിക്കുക, പക്ഷേ അതില്\u200d മാത്രം ആശ്രയിക്കേണ്ട. ചെലവുകൾ കണക്കാക്കി മാത്രമേ വില നിശ്ചയിക്കാവൂ?',
 cap_en='When pricing, include stock, rent, gateway fees, returns. Check margin and competitor prices but don’t rely solely on them. Calculate all costs first.',
 cap_mg='വില നിശ്ചയിക്കുമ്പോൾ എല്ലാ ചെലവുകളും കൂട്ടി, മാർജിൻ കണക്കാക്കുക.')

