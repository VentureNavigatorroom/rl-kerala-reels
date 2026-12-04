# price toon series ep 8 (4 Dec, 08:17 refill), SHORT format. Staff pay goes up: recount every cost, check the margin, raise
# with notice and a reason; percentages only, never rupee prices. Facts only from topics.FACTS_PRICE.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('pzx08', 'price_raise', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'സ്റ്റാഫിന് ശമ്പളം കൂട്ടി.\nകേക്കിന്റെ നിരക്കോ?', [
 ('A', 'അമ്മൂമ്മേ, രണ്ട് സ്റ്റാഫിനും ശമ്പളം കൂട്ടി. കേക്കിന്റെ നിരക്ക് പഴയത് തന്നെ.'),
 ('B', 'ശമ്പളവും ചെലവാണ്. ഒരു കേക്കിൽ എത്ര മണിക്കൂർ പണി? അത് കൂട്ടി ചെലവ് വീണ്ടും കണക്കാക്ക്.'),
 ('A', 'നോക്കി. മാർജിൻ മുപ്പതിൽ നിന്ന് ഇരുപത്തിരണ്ട് ശതമാനമായി.'),
 ('B', 'എങ്കിൽ നിരക്ക് മാറ്റം നേരത്തെ കസ്റ്റമർമാരോട് പറ, കാരണവും.')],
 {'title': 'ശമ്പളം കൂടുമ്പോൾ', 'rows': [('ഒരു കേക്കിലെ പണി', 'മണിക്കൂർ കണക്ക്'), ('ആകെ ചെലവ്', 'വീണ്ടും കൂട്ടുക'), ('മാർജിൻ കുറഞ്ഞാൽ', 'നോട്ടീസോടെ മാറ്റം')], 'total': ('ഓരോ ശമ്പള വർധനയും', 'ചെലവ് ഷീറ്റിൽ')},
 ['ശമ്പളം കൂട്ടിയ ദിവസം ചെലവും നോക്കുക.', 'നിരക്ക് മാറ്റം നോട്ടീസോടെ, കാരണത്തോടെ.'], 'ശമ്പളം കൂടിയാൽ\nചെലവ് ഷീറ്റും മാറണം', topics.CTA_MARGIN,
 mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=8, next='ഓൺലൈൻ ആപ്പിൽ വിൽക്കുമ്പോൾ', scene='shop', theme='new',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 8: സ്റ്റാഫിന്റെ ശമ്പളം കൂട്ടിയാൽ ഒരു ഉൽപ്പന്നത്തിന്റെ ചെലവും കൂടും. ഓരോന്നിനും എത്ര മണിക്കൂർ പണി എന്ന് കൂട്ടി ചെലവ് വീണ്ടും കണക്കാക്കി മാർജിൻ (വിൽക്കുന്ന നിരക്കിലെ ലാഭ ശതമാനം) നോക്കൂ. മാറ്റം വേണമെങ്കിൽ കസ്റ്റമർമാരോട് നേരത്തെ, കാരണത്തോടെ പറയുക. നിങ്ങളുടെ ചെലവ് ഷീറ്റിൽ ശമ്പളം ഉണ്ടോ?',
 cap_en="Fathima's Cake Shop, episode 8: when you raise staff pay, the cost of each product goes up too. Add the hours of work in each item, recount the cost and check the margin (profit as a share of the selling price). If the rate must change, tell customers early, with the reason. Is staff pay in your cost sheet?",
 cap_mg='Fathimayude cake kada, episode 8: staff-inte shambalam koottiyaal oru ulpannathinte chelavum koodum. Oronninum ethra manikkoor pani ennu kootti chelavu veendum kanakkaakki margin (vilkkunna nirakkile laabha shathamaanam) nokkoo. Maattam venamenkil customer-maarodu nerathe, kaaranathode parayuka. Ningalude chelavu sheet-il shambalam undo?')
