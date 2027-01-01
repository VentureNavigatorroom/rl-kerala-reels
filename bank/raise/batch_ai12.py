# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd067', 'preseed_mvp', 'A', 'office', 'ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻസ് ഡെക്കിൽ എങ്ങനെ\nചേർക്കും?', [('A', 'wide', 'രാഹുലേ, ഡെക്കിൽ പ്രൊജക്ഷൻസ് ചേർക്കാൻ പ്രയാസമാണോ?'), ('V', 'V', 'നേഹ, വരുമാനവും ചെലവുകളും കണക്കാക്കണം.'), ('A', 'A', 'അടുത്ത നാഴികക്കല്ല് വരെയുള്ള പ്ലാൻ വേണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ നിക്ഷേപകർക്ക് ബോധ്യമാകും.')],
 'വ്യക്തമായ കണക്കുകൾ നൽകുക\nവിശ്വാസ്യത ഉറപ്പാക്കുക', topics.CTAS['raise'][1], theme='faq',
 cap_ml='പിച്ച് ഡെക്കിൽ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻസ് ചേർക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. കൃത്യമായ കണക്കുകൾ നൽകുക.',
 cap_en='How to add financial projections to your pitch deck. Give clear and reliable figures.',
 cap_mg='Pitch deck-il financial projections engane cherkkanam ennu nokkam. Clear figures nalkuka.')

duo('rzt068', 'community_first', 'A', 'library', '3 കാര്യം: ആദ്യ ഘട്ടത്തിൽ ഫണ്ട്\nകണ്ടെത്തുന്ന വഴി', [('A', 'wide', 'അനൂപേ, ആദ്യ ഘട്ടത്തിൽ പണം കണ്ടെത്താൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്വന്തം സമ്പാദ്യവും വരുമാനവും ഉപയോഗിക്കാം.'), ('A', 'A', 'ഗ്രാന്റുകളും ഇൻകുബേറ്റർ സഹായവും തേടാം.'), ('V', 'wide', 'തുടക്കത്തിൽ കൃത്യമായ പ്ലാൻ ഉണ്ടാക്കുക.')],
 'ഘട്ടംഘട്ടമായി വളരുക\nശരിയായ വഴി തിരഞ്ഞെടുക്കുക', topics.CTAS['raise'][1], theme='tip',
 cap_ml='ആദ്യ ഘട്ടത്തിൽ ഫണ്ട് കണ്ടെത്തുന്നതിനുള്ള 3 കാര്യങ്ങൾ. സ്വന്തം പണവും ഗ്രാന്റുകളും ഉപയോഗിക്കുക.',
 cap_en='3 ways to find funds in the early stage. Use your own money and grants.',
 cap_mg='Adya ghattathil fund kandethunna 3 karyangal. Swantham panavum grantsum upayogikkuka.')

duo('rzd069', 'late_founder', 'B', 'rooftop', 'സ്റ്റാർട്ടപ്പിന് ഏത് കമ്പനി ഘടന\nവേണം?', [('A', 'wide', 'ശ്യാമേ, ഫണ്ട് സ്വീകരിക്കാൻ ഏത് ഘടനയാണ് നല്ലത്?'), ('V', 'V', 'ആര്യേ, എൽ.എൽ.പി ആണോ പ്രൈവറ്റ് ലിമിറ്റഡ് ആണോ?'), ('A', 'A', 'ഫണ്ട് വാങ്ങാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് ആണ് നല്ലത്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ ശരിയായ ഘടന തിരഞ്ഞെടുക്കുക.')],
 'ശരിയായ ഘടന തിരഞ്ഞെടുക്കുക\nഭാവിയിലെ വളർച്ച ഉറപ്പാക്കുക', topics.CTAS['raise'][1], theme='crm',
 cap_ml='ഫണ്ട് സ്വീകരിക്കാൻ എൽ.എൽ.പി ആണോ പ്രൈവറ്റ് ലിമിറ്റഡ് ആണോ വേണ്ടത് എന്ന് നോക്കാം.',
 cap_en='Choose between LLP and Private Limited if you plan to raise funds.',
 cap_mg='Fund sweekarikkan LLP ano Private Limited ano venda ennu nokkam.')

duo('rzd070', 'marketplace_raise', 'A', 'home', 'കമ്പനി രജിസ്ട്രേഷന് എന്ത് രേഖകൾ\nവേണം?', [('A', 'wide', 'അരുണേ, കമ്പനി രജിസ്റ്റർ ചെയ്യാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'സ്നേഹേ, വ്യക്തിഗത രേഖകളും വിലാസവും ആവശ്യമാണ്.'), ('A', 'A', 'ആവശ്യമായ എല്ലാ സർട്ടിഫിക്കറ്റുകളും കരുതുക.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായാൽ നടപടികൾ എളുപ്പമാകും.')],
 'രേഖകൾ തയ്യാറാക്കുക\nരജിസ്ട്രേഷൻ എളുപ്പമാക്കുക', topics.CTAS['raise'][1], theme='faq',
 cap_ml='കമ്പനി രജിസ്ട്രേഷന് ആവശ്യമായ പ്രധാന രേഖകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='What are the key documents needed for company registration.',
 cap_mg='Company registration-u avashyamaaya pradhaana rekhaakal enthokkeyaanu ennu nokkam.')

duo('rzd072', 'preseed_mvp', 'A', 'metro', 'വിദേശ നിക്ഷേപകൻ പണം തരുമ്പോൾ എന്ത്\nശ്രദ്ധിക്കണം?', [('A', 'wide', 'കിരണേ, വിദേശത്തു നിന്നും നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ?'), ('V', 'V', 'അഞ്ജലീ, ഫെമ ചട്ടങ്ങളും ആർ.ബി.ഐ നിയമങ്ങളും പാലിക്കണം.'), ('A', 'A', 'മുപ്പത് ദിവസത്തിനകം എഫ്.സി-ജി.പി.ആർ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക.')],
 'ചട്ടങ്ങൾ പാലിക്കുക നിയമപരമായ\nനടപടികൾ പൂർത്തിയാക്കുക', topics.CTAS['raise'][1], theme='crm',
 cap_ml='വിദേശ നിക്ഷേപകർ പണം തരുമ്പോൾ പാലിക്കേണ്ട ഫെമ ചട്ടങ്ങളും ആർ.ബി.ഐ നിയമങ്ങളും.',
 cap_en='FEMA rules and RBI compliance when foreign investors fund your startup.',
 cap_mg='FEMA rulesum RBI complianceum foreign investors panam tharumbol.')
