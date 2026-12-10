# nri: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvt113', 'nri_investing', 'A', 'classroom', '3 കാര്യം: പ്രവാസികൾക്കായി', [('A', 'wide', 'ആദർശേ, 3 കാര്യം: പ്രവാസികൾക്കായി'), ('V', 'V', 'നിമ്മീ, FC-GPR, FC-TRS, FLA'), ('A', 'A', 'ഓരോന്നും അല്ലെ ഫോം'), ('V', 'wide', 'ഒന്ന് മറന്നാൽ പിണക്.')],
 'FEMA ഓർത്തുവെക്കൂ\nപിണക് ഒഴിവാക്കൂ', topics.CTAS['nri'][1], theme='tip',
 cap_ml='പ്രവാസികൾക്കായി 3 FEMA ഫോം ഓർത്തുവെക്കൂ. FC-GPR, FC-TRS, FLA. ഒന്ന് മറന്നാൽ പിണക്. നിങ്ങൾ ഏത് ഫോം ഫൈൽ ചെയ്തു?',
 cap_en='3 FEMA forms for NRIs: FC-GPR, FC-TRS, FLA. Missing one causes penalty. Which form did you file?',
 cap_mg='Pravasikalyayi 3 FEMA form oruthuvekku. FC-GPR, FC-TRS, FLA. Ondu maranthal pinak. Neey e form file cheythoo?')

toon('pvx12', 'nri_investing', 'B', {'A': 'നൗഷാദ്', 'B': 'ഉമ്മൂമ്മ'}, 'സബ്സിഡി തുക എപ്പോൾ\nബാങ്ക് അക്കൗണ്ടിൽ\nവന്നു ചേരും?', [('A', 'ഉമ്മൂമ്മേ, NORKA ലോണിന്റെ കാപ്പിറ്റൽ സബ്സിഡിയും പലിശ സബ്സിഡിയും എപ്പോഴാണ് കൃത്യമായി ലഭിക്കുക?'), ('B', 'അനഘേ, സബ്സിഡി എപ്പോൾ റിലീസ് ചെയ്യും എന്ന തിയതിയെക്കുറിച്ച് നിയമങ്ങളിൽ മുൻകൂട്ടി ഉറപ്പ് പറയാൻ കഴിയില്ല.'), ('A', 'എന്നാൽ പലിശ സബ്സിഡിയുടെ കാര്യത്തിൽ എന്തെങ്കിലും പ്രത്യേക വ്യവസ്ഥകൾ ഉണ്ടോ ഉമ്മൂമ്മേ?'), ('B', 'ഉണ്ട്, കൃത്യസമയത്ത് തിരിച്ചടവ് നടത്തുന്നവർക്ക് ആദ്യ നാല് വർഷത്തേക്ക് പലിശ സബ്സിഡി ലഭിക്കാൻ അർഹതയുണ്ട്.')],
 {'title': 'സബ്സിഡി വിവരങ്ങൾ', 'rows': [('മൂലധന സഹായം', 'പതിനഞ്ച് ശതമാനം'), ('പലിശ ഇളവ്', 'നാല് വർഷത്തേക്ക്'), ('നിബന്ധന', 'കൃത്യമായ തിരിച്ചടവ്')], 'total': ('സഹായം', 'ബാങ്കുകൾ വഴി')},
 ['സബ്സിഡി തുക ലഭിക്കുന്ന കൃത്യമായ സമയം മുൻകൂട്ടി പറയാൻ കഴിയില്ല.', 'കൃത്യസമയത്ത് തിരിച്ചടയ്ക്കുന്നവർക്ക് മാത്രമേ പലിശ സബ്സിഡി ലഭിക്കൂ.'],
 'കൃത്യതയോടെ തിരിച്ചടവുകൾ നടത്തുക;\nനിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കുക.', topics.CTAS['nri'][1], mentor='B', series='നൗഷാദിന്റെ തിരിച്ചുവരവ്', ep=12, next='അടുത്ത സീസണിലെ പുതിയ വിശേഷങ്ങളുമായി വരാം.', scene='office', theme='faq',
 cap_ml='നൗഷാദിന്റെ തിരിച്ചുവരവ്, എപ്പിസോഡ് 12: പ്രവാസി വായ്പയുടെ സബ്സിഡി വിവരങ്ങളെക്കുറിച്ചും പലിശ ഇളവുകളെക്കുറിച്ചും ഉമ്മൂമ്മ വിശദീകരിക്കുന്നു. കൃത്യമായ തിരിച്ചടവ് എത്രത്തോളം പ്രധാനമാണ്? താഴെ NORKA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Naushad's Comeback, episode 12: Ummuma explains the subsidy details and interest concessions of the returnee loan. How important is timely repayment? Comment NORKA below.",
 cap_mg='Naushadinte thirichuvaravu, episode 12: Pravasi loaninte subsidy vivarangal ummuma vishadeekarikkunnu. Comment Norka below.')
