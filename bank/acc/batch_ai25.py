# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd116', 'nil_filer', 'B', 'office', 'വിൽപന ഇല്ലെങ്കിലും\nജി.എസ്.ടി റിട്ടേൺ\nനൽകണമോ?', [('A', 'wide', 'രാഹുലേ, ഈ മാസം കടയിൽ കച്ചവടം തീരെ ഇല്ലായിരുന്നു.'), ('V', 'V', 'നേഹ, പിന്നെ എന്തിനാണ് ജി.എസ്.ടി റിട്ടേൺ?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നിർബന്ധമാണ്.'), ('V', 'wide', 'കച്ചവടം ഇല്ലെങ്കിലും കൃത്യമായി റിട്ടേൺ നൽകുക.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ നൽകണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് എങ്ങനെ ചെയ്യണം എന്ന് അറിയാമോ?',
 cap_en='GST returns are mandatory even when there are no sales in the month.',
 cap_mg='Vilpana illengilum GST return nalkendathundu. Ithu engane cheyyanam ennariyamo?')

duo('acd117', 'small_trader_acc', 'A', 'classroom', 'ജി.എസ്.ടി റിട്ടേൺ\nലോക്ക് ആകാൻ\nകാരണം എന്ത്?', [('A', 'wide', 'ആദർശേ, ജി.എസ്.ടി പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യാറുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'കാലാവധി കഴിയുന്നതിന് മുൻപ് റിട്ടേണുകൾ തീർക്കുക.'), ('V', 'wide', 'കൃത്യസമയത്തെ ഫയലിംഗ് വലിയ തടസ്സങ്ങൾ ഒഴിവാക്കും.')],
 'കാലാവധി കഴിയാൻ\nകാത്തുനിൽക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി പോർട്ടലിൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യുന്ന മൂന്ന് വർഷ നിയമത്തെക്കുറിച്ച് അറിയാമോ?',
 cap_en='The portal blocks a return once three years have passed from its due date.',
 cap_mg='GST portalil return block cheyyunna mooru varsha niyamathkurichu ariyamo?')

