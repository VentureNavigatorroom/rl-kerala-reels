# kit: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd025', 'online_seller', 'B', 'home', 'ഓൺലൈൻ വിൽപനയ്ക്ക് GST ആദ്യമേ\nവേണമെന്നത് നിങ്ങളറിഞ്ഞോ?', [('A', 'wide', 'അരുണേ, ഇ-കോമേഴ്സ് വഴി വസ്ത്രങ്ങൾ വിൽക്കാൻ GST വേണോ?'), ('V', 'V', 'സ്നേഹേ, ചെറിയ രീതിയിൽ ചെയ്യുമ്പോൾ ആദ്യമേ എടുക്കണോ?'), ('A', 'A', 'ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസ് വഴി വിൽക്കുമ്പോൾ ആദ്യമേ GSTIN വേണം.'), ('V', 'wide', 'ബ്രാൻഡ് സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്കും കൂടെ കരുതുന്നത് നല്ലതാണ്.')],
 'ഓൺലൈൻ വിൽപന കൃത്യമായ\nനിയമങ്ങളോടെ തുടങ്ങൂ SHOPKIT\nഎന്ന് കമന്റ് ചെയ്യൂ', topics.CTAS['kit'][1], theme='new',
 cap_ml='ഓൺലൈൻ മാർക്കറ്റ്പ്ലേസുകൾ വഴി സാധനങ്ങൾ വിൽക്കാൻ GST നിർബന്ധമാണ്. കൂടാതെ ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ട്രേഡ്മാർക്കും ചെയ്യാം. നിങ്ങളിൽ എത്രപേർ ഓൺലൈൻ ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്നുണ്ട്?',
 cap_en='Online marketplace sellers need GST registration early along with brand protection via trademark. Are you planning an e-commerce setup?',
 cap_mg='Online sellings thudangumpol GST lightning fast aayi edukkanam. Ningalkku enthenkilum samshayam undo?')

