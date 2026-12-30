# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd128', 'town_business', 'A', 'office', 'ലോക്കൽ ബോഡി ലൈസൻസ് എവിടെ എടുക്കണം?', [('A', 'wide', 'രാഹുലേ, കട നിൽക്കുന്ന സ്ഥലത്തുള്ള പഞ്ചായത്തിലോ'), ('V', 'V', 'നേഹ, മുനിസിപ്പാലിറ്റിയിലോ ആണ് ലൈസൻസ് എടുക്കേണ്ടത്.'), ('A', 'A', 'നമ്മൾ താമസിക്കുന്ന സ്ഥലത്തല്ല ലൈസൻസ് വേണ്ടത്.'), ('V', 'wide', 'കടയുടെ കൃത്യമായ സ്ഥലം തന്നെ നോക്കണം.')],
 'ശരിയായ സ്ഥലത്ത്\nലൈസൻസ് എടുക്കൂ', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കട തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെയാണ് എടുക്കേണ്ടത് എന്ന് പലർക്കും സംശയമുണ്ട്. കട നിൽക്കുന്ന സ്ഥലത്തുള്ള പഞ്ചായത്തിലോ മുനിസിപ്പാലിറ്റിയിലോ ആണ് ലൈസൻസ് എടുക്കേണ്ടത്. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Where should you get the local body licence for your shop? It must be from the panchayat or municipality where the shop stands, not where you live. Send this to a friend starting a shop.',
 cap_mg='കട തുടങ്ങുമ്പോൾ ലൈസൻസ് എവിടെയാണ് എടുക്കേണ്ടത് എന്ന് പലർക്കും സംശയമുണ്ട്. കട നിൽക്കുന്ന സ്ഥലത്തുള്ള പഞ്ചായത്തിലോ മുനിസിപ്പാലിറ്റിയിലോ ആണ് ലൈസൻസ് എടുക്കേണ്ടത്. Send this to a friend starting a shop.')

duo('lcd133', 'town_business', 'B', 'classroom', 'ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി\nതീർന്നോ?', [('A', 'wide', 'ആദർശേ, കാലാവധി തീരുന്നതിന് മുമ്പ് തന്നെ അപേക്ഷിക്കണം.'), ('V', 'V', 'നിമ്മീ, മുപ്പത് ദിവസം മുൻപ് എൽസിഎഎസ് പോർട്ടലിൽ നൽകാം.'), ('A', 'A', 'കൃത്യസമയത്ത് അപേക്ഷിച്ചാൽ അത് പുതുക്കപ്പെടും.'), ('V', 'wide', 'സർട്ടിഫിക്കറ്റിലെ തീയതി കൃത്യമായി നോക്കുക.')],
 'കാലാവധി തീരും മുൻപ്\nപുതുക്കുക', topics.CTAS['kl'][0], theme='faq',
 cap_ml='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി എപ്പോഴാണ് നോക്കേണ്ടത്? കാലാവധി തീരുന്നതിന് മുമ്പ് തന്നെ ഓൺലൈൻ പോർട്ടൽ വഴി അപേക്ഷ നൽകണം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When should you check your Shops Act certificate expiry? Apply before it expires through the portal. Send this to a friend starting a shop.',
 cap_mg='ഷോപ്സ് ആക്ട് സർട്ടിഫിക്കറ്റ് കാലാവധി എപ്പോഴാണ് നോക്കേണ്ടത്? കാലാവധി തീരുന്നതിന് മുമ്പ് തന്നെ ഓൺലൈൻ പോർട്ടൽ വഴി അപേക്ഷ നൽകണം. Send this to a friend starting a shop.')

toon('lcx19', 'town_business', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'ടൗണിലെ കടയ്ക്ക്\nK-SMART എന്താണ്?', [('A', 'അപ്പൂപ്പാ, ടൗണിൽ കട തുടങ്ങാൻ പോകുന്നു. ലൈസൻസ് എവിടെ നിന്ന് തുടങ്ങണം?'), ('B', 'നഗരത്തിലെ കടങ്ങൾക്ക് K-SMART വേണം. അത് കെസ്സമർട്ട് പ്രോട്ടൽ ഉപയോഗിച്ച് ഓൺലൈൻ അപേക്ഷിക്കാം.'), ('C', 'അതോ, അത് ഏത് സ്ഥലത്ത് നിന്നാണ്? ഞാൻ ആദ്യം പേപ്പർ തയ്യാറാക്കട്ടെ.'), ('B', 'ശരി. ആദ്യം അത് ഹാൻഡി അക്കോർഡിംഗ്, പിന്നെ ഷോപ്സ് ആക്ട്. ക്രമം തെറ്റാൻ പാടില്ല.')],
 {'title': 'ടൗൺ ബിസിനസ് ലൈസൻസ്', 'rows': [('പ്ലാറ്റ്ഫോം', 'K-SMART'), ('രീതി', 'ഓൺലൈൻ'), ('ക്രമം', 'ആദ്യം ലൈസൻസ്')], 'total': ('പ്രധാനം', 'കടയുടെ സ്ഥലം')},
 ['നഗരത്തിലെ കടങ്ങൾക്ക് K-SMART പ്രോട്ടൽ ഉപയോഗിക്കുക', 'ആദ്യം ലൈസൻസ് എടുത്ത്, പിന്നെ ഷോപ്സ് ആക്ട് ഫയൽ ചെയ്യുക'],
 'ടൗണിലെ കടയ്ക്ക് K-SMART ആണ്\nവഴി. ക്രമം പാലിച്ചാൽ\nപ്രശ്നമില്ല.', topics.CTAS['kl'][0], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=17, next='അടുത്ത എപ്പിസോഡിൽ: ലൈസൻസ് എടുത്ത ശേഷം എന്ത് ചെയ്യണം?', scene='shop', theme='new',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 17: ടൗണിൽ കട തുടങ്ങുമ്പോൾ K-SMART പ്രോട്ടൽ ഉപയോഗിക്കാം. ലൈസൻസ് ആദ്യം എടുക്കുന്നതാണ് ശരിയായ ക്രമം. നിങ്ങളുടെ കട ഏത് സ്ഥലത്താണ്? കമന്റ് ചെയ്യൂ, SHOPS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Binu's New Shop, episode 17: For urban shops, use the K-SMART portal. Getting the local body licence first is the correct order. Where is your shop located? Comment below, type SHOPS to engage.",
 cap_mg='binu new shop ep 17: Town shops need K-SMART portal. Get licence first. Where is your shop? Comment SHOPS.')

