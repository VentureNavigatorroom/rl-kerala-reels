# price toon series ep 7 (4 Dec, 04:17 refill), SHORT format (4 dialogue lines). The second shop: new rent and staff, a margin per
# shop, the pack MRP stays the ceiling. Facts only from topics.FACTS_PRICE. Percentages / method only, never a rupee price or our fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon('pzx07', 'price_raise', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മൂമ്മ'}, 'രണ്ടാമത്തെ കട.\nഅതേ നിരക്ക് മതിയോ?', [
 ('A', 'അമ്മൂമ്മേ, ടൗണിൽ രണ്ടാമത്തെ കട തുടങ്ങുന്നു. അവിടെയും പഴയ നിരക്ക് തന്നെ മതിയല്ലോ?'),
 ('B', 'അവിടത്തെ വാടക, സ്റ്റാഫ്, ഡെലിവറി ദൂരം എഴുതി നോക്ക്. ഓരോ കടയ്ക്കും ചെലവ് വേറെ.'),
 ('A', 'ചെലവ് കൂടുതലാണെങ്കിൽ നിരക്ക് കൂട്ടണോ?'),
 ('B', 'ആദ്യം മാർജിൻ നോക്ക്. പാക്കറ്റിലെ എംആർപി എല്ലായിടത്തും മുകളിലെ അതിര്.')],
 {'title': 'രണ്ടാമത്തെ കട', 'rows': [('വാടക, സ്റ്റാഫ്', 'പുതിയ ചെലവ്'), ('ഓരോ കടയ്ക്കും', 'മാർജിൻ വേറെ'), ('പാക്കറ്റ് എംആർപി', 'മുകളിൽ വിൽക്കരുത്')], 'total': ('തുറക്കും മുമ്പ്', 'ഒരു കണക്ക് ഷീറ്റ്')},
 ['ഓരോ കടയ്ക്കും സ്വന്തം കണക്ക്.', 'മാർജിൻ കുറഞ്ഞാൽ ആദ്യം ചെലവ് നോക്ക്.'], 'പുതിയ കട,\nപുതിയ കണക്ക്', topics.CTA_MARGIN,
 mentor='B', series='ഫാത്തിമയുടെ കേക്ക് കട', ep=7, next='സ്റ്റാഫിന്റെ ശമ്പളം കൂടുമ്പോൾ', scene='shop', theme='faq',
 cap_ml='ഫാത്തിമയുടെ കേക്ക് കട, എപ്പിസോഡ് 7: രണ്ടാമത്തെ കട തുടങ്ങുമ്പോൾ പഴയ നിരക്ക് അതേപടി എടുക്കരുത്. പുതിയ വാടക, സ്റ്റാഫ്, ഡെലിവറി ദൂരം എഴുതി ഓരോ കടയുടെയും മാർജിൻ (വിൽക്കുന്ന നിരക്കിലെ ലാഭ ശതമാനം) വെവ്വേറെ നോക്കൂ. പാക്കറ്റിലെ MRP (എല്ലാ നികുതിയും ഉൾപ്പെടെയുള്ള പരമാവധി വിൽപ്പന നിരക്ക്) എവിടെയും മുകളിലെ അതിര്. രണ്ടാമത്തെ കട ആലോചിക്കുന്ന ഒരാൾക്ക് അയക്കൂ.',
 cap_en="Fathima's Cake Shop, episode 7: when you open a second shop, don't copy the old rates as they are. Write down the new rent, staff and delivery distance and check each shop's margin (profit as a share of the selling price) separately. The MRP on a pack (the maximum retail price, inclusive of all taxes) stays the ceiling everywhere. Send this to someone planning a second shop.",
 cap_mg='Fathimayude cake kada, episode 7: randaamatthe kada thudangumbol pazhaya nirakku athepadi edukkaruthu. Puthiya vaadaka, staff, delivery dooram ezhuthi oro kadayudeyum margin (vilkkunna nirakkile laabha shathamaanam) vevvere nokkoo. Packet-ile MRP (ella nikuthiyum ulppedeyulla paramaavadhi vilppana nirakku) evideyum mukalile athiru. Randaamatthe kada aalochikkunna oraalkku ayakkoo.')
