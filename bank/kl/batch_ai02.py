# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

toon('lcx14', 'new_shop', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'ലൈസൻസ് ഇല്ലാതെ\nകട തുറക്കാനാവില്ലേ?\nപെട്ടെന്നു നോക്കൂ!', [('A', 'അപ്പൂപ്പന്\u200d, ഞാന്\u200d കട തുടങ്ങാന്\u200d ആഗ്രഹിക്കുന്നു.'), ('B', 'പ്രഥമം, മുനിസിപ്പാലിറ്റി അല്ലെങ്കിൽ പഞ്ചായത്ത് ലൈസൻസ് നേടണം.'), ('A', 'അത് കിട്ടി, പിന്നെ എന്ത് ചെയ്യണം?'), ('B', 'പിന്നെ ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ, ലൈസൻസിന്റെ കോപ്പി ചേർത്ത് 60 ദിവസത്തിനുള്ളിൽ അപേക്ഷിക്കുക.')],
 {'title': 'ലൈസൻസ് ക്രമം', 'rows': [('പടി 1', 'മുനിസിപ്പാലിറ്റി / പഞ്ചായത്ത് ലൈസൻസ്'), ('പടി 2', 'ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ'), ('പടി 3', 'ലൈസൻസ് കോപ്പി ചേർക്കുക')], 'total': ('മാർഗം', 'പടി\u202f1→2')},
 ['mentor gives two short lessons', 'exactly 4 dialogue lines'],
 'ലൈസൻസ് ക്രമം പാലിക്കൂ.\nഅപേക്ഷ സമയം നഷ്ടപ്പെടുത്തരുത്.', topics.CTAS['kl'][0], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=14, next='അടുത്ത എപ്പിസോഡിൽ പുതുക്കൽ രീതി!', scene='shop', theme='new',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 14: ലൈസൻസ് ക്രമം മനസിലാക്കി കട തുറക്കാൻ തയ്യാറാകൂ. മുനിസിപ്പാലിറ്റി ലൈസൻസ്, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ, 60 ദിവസത്തിനുള്ളിൽ. നിങ്ങൾക്ക് ഈ ക്രമം അറിയാമോ? SHOPS എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en="Binu's New Shop, episode 14: Get the licensing steps right before opening. First the local-body licence, then the Shops Act registration within 60 days. Do you know the order? Comment SHOPS so you don’t miss the next tip.",
 cap_mg="Binu's new shop, episode 14: licence steps first, then shop act registration within 60 days. You know the order? Comment SHOPS now.")

