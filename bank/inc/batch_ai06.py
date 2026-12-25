# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd055', 'grant_received', 'A', 'office', 'ഗ്രാന്റ് വന്നു\nപക്ഷേ പകുതി മാത്രം!\nഎന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, അനുവദിച്ച തുകയുടെ പകുതി മാത്രമാണ് അക്കൗണ്ടിൽ വന്നത്.'), ('V', 'V', 'നേഹ, ബാക്കി തുക എവിടെ പോയി എന്ന് സംശയമുണ്ടോ?'), ('A', 'A', 'ഗ്രാന്റ് തുക ട്രഞ്ചുകളായിട്ടാണ് നൽകുന്നത്.'), ('V', 'wide', 'ആദ്യ ഘട്ട ലക്ഷ്യങ്ങൾ പൂർത്തിയാക്കിയാൽ അടുത്തത് കിട്ടും.')],
 'ലക്ഷ്യങ്ങൾ പൂർത്തിയാക്കൂ\nഅടുത്ത ഫണ്ട് നേടൂ', topics.CTAS['inc'][0], theme='crm',
 cap_ml='ഗ്രാന്റ് തുക ഒറ്റയടിക്ക് കിട്ടില്ല, ട്രഞ്ചുകളായിട്ടാണ് ലഭിക്കുക. നിബന്ധനകൾ പാലിച്ചാൽ മാത്രമേ അടുത്ത ഘട്ടം ലഭിക്കൂ. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Grants are disbursed in tranches based on milestones. Understand how grant funds work. Share this with your co-founder.',
 cap_mg='ഗ്രാന്റ് തുക ട്രഞ്ചുകളായിട്ടാണ് കിട്ടുക. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയക്കൂ.')

duo('ibd057', 'grant_hunt', 'B', 'home', 'സ്റ്റാർട്ടപ്പ് ഫണ്ട്\nಇത് ഗ്രാന്റോ ലോണോ\nതിരിച്ചറിയൂ', [('A', 'wide', 'അരുണേ, എല്ലാ ഫണ്ടിംഗും ഗ്രാന്റാണെന്നാണോ നിങ്ങൾ കരുതുന്നത്?'), ('V', 'V', 'സ്നേഹേ, ചിലത് തിരിച്ചടക്കേണ്ട സോഫ്റ്റ് ലോണോ ഇക്വിറ്റിയോ ആകാം.'), ('A', 'A', 'കെ.എസ്.യു.എം സീഡ് ഫണ്ട് ഒരു ലോൺ ആണ്.'), ('V', 'wide', 'പണം വാങ്ങും മുൻപ് സ്കീമിന്റെ വ്യവസ്ഥകൾ അറിയുക.')],
 'വ്യവസ്ഥകൾ അറിയുക\nഫണ്ട് തിരഞ്ഞെടുക്കുക', topics.CTAS['inc'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഫണ്ടുകൾ എല്ലാം ഗ്രാന്റ് ആകണമെന്നില്ല, ചിലത് ലോൺ ആകാം. സ്കീമുകളുടെ വ്യവസ്ഥകൾ കൃത്യമായി മനസ്സിലാക്കുക. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് പങ്കുവെക്കൂ.',
 cap_en='Not all startup funds are grants; some are soft loans or equity. Understand the scheme terms. Share this with someone starting a business.',
 cap_mg='എല്ലാ ഫണ്ടും ഗ്രാന്റ് ആകണമെന്നില്ല, ചിലത് ലോൺ ആണ്. ഈ വിവരം കൂട്ടുകാർക്ക് അയക്കൂ.')

