# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd100', 'freelancer_itr', 'B', 'home', 'പുതിയ നിയമത്തിൽ ടാക്സ് വർഷം മാറിയോ?', [('A', 'wide', 'അരുണേ, ഈ വർഷത്തെ ITR ഫയലിംഗ് രീതി മാറിയോ?'), ('V', 'V', 'സ്നേഹേ, പുതിയ നിയമപ്രകാരം ടാക്സ് വർഷം ബാധകമാണ്.'), ('A', 'A', 'വരുമാനത്തിന്റെ തോത് അനുസരിച്ച് ലേറ്റ് ഫീ വരാം.'), ('V', 'wide', 'നിയമ മാറ്റങ്ങൾ അറിഞ്ഞ് ഫയൽ ചെയ്യുക.')],
 'പുതിയ നിയമങ്ങൾ\nമനസ്സിലാക്കി ചെയ്യുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='വരുമാന നികുതി നിയമങ്ങളിലെ പുതിയ മാറ്റങ്ങളും നിബന്ധനകളും അറിഞ്ഞിരിക്കേണ്ടത് പ്രധാനമാണ്.',
 cap_en='Understand the new income tax act provisions and tax year rules before filing.',
 cap_mg='Puthiya niyama mattangalum tax year vidhikalum arinjirikkuka.')

duo('acd101', 'notice_holder', 'A', 'metro', 'GSTR-1 ശരിയാക്കാതെ 3B ചെയ്യരുത്', [('A', 'wide', 'കിരണേ, വിൽപ്പന വിവരങ്ങൾ നൽകിയതിൽ ചെറിയൊരു തെറ്റ്.'), ('V', 'V', 'അഞ്ജലീ, നേരെ 3B ഫയൽ ചെയ്യാൻ നോക്കുകയാണോ?'), ('A', 'A', 'ആദ്യം GSTR-1A വഴി അത് തിരുത്തണം.'), ('V', 'wide', 'രണ്ടും ഒത്തുപോയാൽ മാത്രമേ പ്രശ്നം തീരൂ.')],
 'തെറ്റുകൾ തിരുത്തി\nമാത്രം റിട്ടേൺ നൽകുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ ലോക്കാകുന്നതിന് മുൻപ് GSTR-1 ലെ തെറ്റുകൾ തിരുത്തുക.',
 cap_en='Fix errors in GSTR-1 before filing 3B to avoid mismatch issues.',
 cap_mg='GST sales figures lock avunnu munpu GSTR-1 thiruthuka.')

duo('acd102', 'nil_filer', 'B', 'office', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ\nകിട്ടില്ല', [('A', 'wide', 'രാഹുലേ, പഴയ ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കി.'), ('V', 'V', 'നേഹ, പോർട്ടൽ അത് സ്വീകരിക്കുന്നില്ലല്ലോ?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേണുകൾ ബ്ലോക്കാകും.'), ('V', 'wide', 'കാലതാമസം വരുത്താതെ സമയത്ത് നൽകുക.')],
 'സുഹൃത്തേ, ഇത് നിങ്ങളുടെ\nകടക്കാരനായ കൂട്ടുകാരന് അയച്ചു\nകൊടുക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കാലം കഴിഞ്ഞുള്ള റിട്ടേൺ ഫയലിംഗുകൾ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.',
 cap_en='Portal blocks returns after three years from the due date.',
 cap_mg='Kalam kazhinja returns portal block cheyyum.')

toon('acx16', 'nil_filer', 'B', {'A': 'സനൽ', 'B': 'അമ്മൂമ്മ', 'C': 'മീര'}, 'സെയിൽസ് ഇല്ലെങ്കിൽ\nGST റിട്ടേൺ\nനൽകേണ്ടതുണ്ടോ?', [('A', 'അമ്മൂമ്മേ, ഈ മാസം സെയിൽസ് ഒന്നും ഉണ്ടായിരുന്നില്ല. പിന്നെന്തിനാണ് GST റിട്ടേൺ?'), ('B', 'സനലേ, സെയിൽസ് ഇല്ലെങ്കിലും നിർബന്ധമായും നിൽ റിട്ടേൺ നൽകണം. ഇത് ഓർക്കുക.'), ('A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ അമ്മൂമ്മേ?'), ('B', 'തീർച്ചയായും. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.')],
 {'title': 'നിൽ റിട്ടേൺ നിയമം', 'rows': [('സെയിൽസ് ഇല്ലെങ്കിൽ', 'നിൽ റിട്ടേൺ നൽകുക'), ('വൈകിയാൽ', 'പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും'), ('കാലാവധി', 'മൂന്ന് വർഷം')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യമായി ഫയൽ ചെയ്യുക')},
 ['സെയിൽസ് ഇല്ലെങ്കിലും GST റിട്ടേൺ നൽകുക.', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'],
 'സെയിൽസ് ഇല്ലെങ്കിലും റിട്ടേൺ\nവേണം, വൈകിയാൽ പോർട്ടൽ ബ്ലോക്ക്\nചെയ്യും.', topics.CTAS['acc'][1], mentor='B', series='സനലിന്റെ കണക്കുപുസ്തകം', ep=16, next='വൈകിയുള്ള ITR ഫയലിംഗിനെക്കുറിച്ച് അടുത്തതിൽ.', scene='office', theme='new',
 cap_ml='സനലിന്റെ കണക്കുപുസ്തകം, എപ്പിസോഡ് 16: സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ടോ എന്ന് നോക്കാം. വിൽപ്പന നടന്നില്ലെങ്കിലും നിൽ റിട്ടേൺ സമയത്ത് നൽകിയിരിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Sanalinte Kanakupusthakam, episode 16: Do you need to file GST returns even if there are no sales? Learn why nil returns are mandatory. Comment ACCOUNTS to know more. Follow so you don't miss the next episode.",
 cap_mg='Sanalinte Kanakupusthakam, episode 16: Sales illengilum GST return kodukkanamo? Nil return vazhi varunna mattangal ariyuka. Comment ACCOUNTS cheyyoo. Adutha episode nshdappedathirikkan follow cheyyoo.')

