# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd037', 'salon_clinic', 'A', 'hospital', 'ലോഗോയിൽ TM ഇട്ടു. R ഇടാൻ പറ്റുമോ?', [('A', 'wide', 'ജോസഫേ, ഫയൽ ചെയ്ത ഉടനെ ലോഗോയിൽ R ചിഹ്നം ഇടാമോ'), ('V', 'V', 'ലക്ഷ്മീ, അത് വലിയ തെറ്റാണ് രജിസ്ട്രേഷൻ കഴിയണം'), ('A', 'A', 'ഫയൽ ചെയ്താൽ TM ചിഹ്നം മാത്രമേ ഉപയോഗിക്കാവൂ'), ('V', 'wide', 'രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയാൽ R ഇടാം')],
 'TM ചിഹ്നം ഇടുക\nR കാത്തിരിക്കുക', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ് മാർക്ക് ഫയൽ ചെയ്ത ഉടനെ ലോഗോയിൽ R ചിഹ്നം ഉപയോഗിക്കാൻ പാടില്ല. രജിസ്ട്രേഷൻ പൂർത്തിയായാൽ മാത്രമേ R ഉപയോഗിക്കാൻ അനുവാദമുള്ളൂ.',
 cap_en='You cannot use the R symbol on your logo right after filing. It is allowed only after complete registration.',
 cap_mg='Trade mark file cheytha udane logoyil R chihnam upayogikkan padilla. Registration poorthiyayal mathram R upayogikkan anumadathullu.')

duo('tmd038', 'app_founder', 'B', 'rooftop', '45 ക്ലാസുകൾ ഉണ്ട്. എവിടെ ഫയൽ ചെയ്യും?', [('A', 'wide', 'ശ്യാമേ, എല്ലാ ബിസിനസിനും ഒരേ ക്ലാസിൽ ആണോ ഫയൽ ചെയ്യുന്നത്'), ('V', 'V', 'ആര്യേ, അല്ല നമ്മൾ ചെയ്യുന്ന ഉൽപ്പന്നത്തിന്റെ ക്ലാസ് നോക്കണം'), ('A', 'A', 'ആകെ നാற்பത്തി അഞ്ച് ക്ലാസുകൾ ഉണ്ട്'), ('V', 'wide', 'വ്യാപാരം ചെയ്യുന്ന ക്ലാസിൽ മാത്രം ഫയൽ ചെയ്യുക')],
 'ശരിയായ ക്ലാസ് തിരഞ്ഞെടുക്കുക\nവ്യക്തത ഉണ്ടാക്കുക', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ് മാർക്കിന് ആകെ നാற்பത്തി അഞ്ച് ക്ലാസുകൾ ഉണ്ട്. നിങ്ങൾ ഏത് ഉൽപ്പന്നമാണോ വിൽക്കുന്നത്, ആ ക്ലാസിൽ വേണം ഫയൽ ചെയ്യാൻ.',
 cap_en='There are forty five classes in trademark. You must file in the specific class where you trade your products.',
 cap_mg='Trade markinu aake naarpathi anju classukal undu. Ningal ethu utpannamanoh vilkkunathu, aa classil venam file cheyyan.')

toon('tmx13', 'food_brand', 'B', {'A': 'ദിവ്യ', 'B': 'അമ്മൂമ്മ', 'C': 'നിഖിൽ'}, 'ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തു.\nഇനി ഏത് ചിഹ്നം ഉപയോഗിക്കാം?', [('A', 'അമ്മൂമ്മേ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തു.\nഇനി ലേബലിൽ ഏത് ചിഹ്നം ഇടാം?'), ('B', 'ദിവ്യേ, ഫയൽ ചെയ്ത ശേഷം TM ചിഹ്നം ഉപയോഗിക്കാം.'), ('A', 'അപ്പോൾ ആർ (R) ചിഹ്നം എപ്പോഴാണ് ഇടേണ്ടത്?'), ('B', 'രജിസ്ട്രേഷൻ കിട്ടിയ ശേഷം മാത്രമേ R ചിഹ്നം ഉപയോഗിക്കാവൂ.')],
 {'title': 'ട്രേഡ്മാർക്ക് ചിഹ്നങ്ങൾ', 'rows': [('ഫയൽ ചെയ്ത ഉടൻ', 'TM ചിഹ്നം'), ('രജിസ്ട്രേഷന് ശേഷം', 'R ചിഹ്നം'), ('രണ്ട് ഘട്ടങ്ങൾ', 'വ്യത്യസ്തം')], 'total': ('നിയമം', 'കൃത്യമായി പാലിക്കുക')},
 ['ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ശേഷം TM ചിഹ്നം ഉപയോഗിക്കാം.', 'രജിസ്ട്രേഷൻ ലഭിച്ചതിന് ശേഷം മാത്രമേ R ചിഹ്നം ഉപയോഗിക്കാവൂ.'],
 'ഫയൽ ചെയ്തു എന്ന് കരുതി R ഇടരുത്,\nനിയമങ്ങൾ പാലിക്കുക ദിവ്യേ.', topics.CTAS['tm'][0], mentor='B', series='ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്', ep=13, next='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ എന്ത് ചെയ്യണം?', scene='shop', theme='faq',
 cap_ml='ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്, എപ്പിസോഡ് 13: ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ശേഷം ഏത് ചിഹ്നം ഉപയോഗിക്കണം എന്ന് അറിയാമോ? TM ചിഹ്നവും R ചിഹ്നവും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കൂ. അടുത്ത ഭാഗം മിസ്സ് ചെയ്യാതിരിക്കാൻ ട്രേഡ്മാർക്ക് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Divya's Cake Brand, episode 13: Know the difference between TM and R symbols after filing a trademark. Comment TRADEMARK so you don't miss the next part.",
 cap_mg="Divya's Cake Brand, episode 13: Trademark file cheytha sesham ethu chinham upayogikkanam? TM, R symbol vyathyasam ariyan TR എന്ന് comment cheyyu.")
