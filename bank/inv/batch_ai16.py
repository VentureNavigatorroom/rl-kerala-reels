# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd130', 'angel', 'A', 'metro', 'ഏഞ്ചൽ ടാക്സ് ഇപ്പോഴും ഉണ്ടോ?', [('A', 'wide', 'കിരണേ, പുതിയ നിക്ഷേപങ്ങൾക്ക് നികുതി വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ നിക്ഷേപകർക്കും ടാക്സ് ബാധകമാണോ?'), ('A', 'A', 'ഇല്ല, ഇപ്പോൾ ഏഞ്ചൽ ടാക്സ് ഒഴിവാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപകർക്കും ഇത് ബാധകമാണ്.')],
 'ഏഞ്ചൽ ടാക്സ്\nഇപ്പോൾ പൂർണ്ണമായി ഒഴിവാക്കി.', topics.CTAS['inv'][1], theme='faq',
 cap_ml='എല്ലാ നിക്ഷേപകർക്കും ബാധകമായിരുന്ന ഏഞ്ചൽ ടാക്സ് സർക്കാർ പൂർണ്ണമായി ഒഴിവാക്കിയിട്ടുണ്ട്. ഇത് പുതിയ സംരംഭങ്ങൾക്ക് വലിയൊരു ആശ്വാസമാണ്.',
 cap_en='Angel tax has been abolished for all investors, removing a major tax burden on early-stage funding rounds for startups.',
 cap_mg='Angel tax ellavarukkum ozhivakkiyiunnu. Ithu startup-kalukku valiya anugraham aanu.')

duo('vd131', 'cofounder_split', 'A', 'library', 'ടേം ഷീറ്റിൽ ഒപ്പിട്ട ഉടനെ പണം വരുമോ?', [('A', 'wide', 'അനൂപേ, ടേം ഷീറ്റിൽ ഒപ്പിട്ടല്ലോ പിന്നെ എന്താണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം ഉടൻ അക്കൗണ്ടിൽ എത്തുമോ?'), ('A', 'A', 'ഇല്ല, അത് ഒരു കരാർ മാത്രമാണ്.'), ('V', 'wide', 'പിന്നീട് ഷെയർ സബ്സ്ക്രിപ്ഷൻ കരാർ വേണം.')],
 'ടേം ഷീറ്റ് ഒപ്പിട്ടാൽ\nതുടർ നടപടികൾ വേഗത്തിലാക്കണം.', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ടേം ഷീറ്റ് എന്നത് മിക്കവാറും നിയമപരമായി ബാധകമല്ലാത്ത ഒരുക്കരടാണ്. അതിനുശേഷമാണ് ഷെയർ സബ്സ്ക്രിപ്ഷൻ കരാറും ഷെയർഹോൾഡേഴ്സ് കരാറും വരുന്നത്.',
 cap_en="A term sheet is mostly non-binding. It is followed by definitive documents like the share subscription agreement and shareholders' agreement.",
 cap_mg='Term sheet ennullathu oru preliminary agreement aanu. Adutha step aayi SSA, SHA documents cheyyanam.')

toon('vx13', 'founder_raising', 'B', {'A': 'അരുൺ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ശരണ്യ'}, 'ഫൗണ്ടർ വെസ്റ്റിംഗ്:\nപണി പാളിയാൽ പടിയിറക്കം', [('A', 'അപ്പൂപ്പേ, ഫൗണ്ടർ വെസ്റ്റിംഗ് എന്നാൽ എന്താണ് എന്നൊന്ന് പറഞ്ഞു തരുമോ?'), ('B', 'അനഘേ, ഓഹരികൾ ഘട്ടം ഘട്ടമായി കൈവരുന്ന രീതിയേയാണ് ഫൗണ്ടർ വെസ്റ്റിംഗ് എന്ന് പറയുന്നത്.'), ('A', 'അത് എന്തുകൊണ്ടാണ് കമ്പനിയിൽ നിർബന്ധമാക്കുന്നത്?'), ('B', 'തുടക്കക്കാർ പെട്ടെന്ന് കമ്പനി വിട്ടുപോയാൽ ബാക്കിയുള്ളവർക്ക് പ്രയാസം ഉണ്ടാകാതിരിക്കാനാണ് ഇത്.')],
 {'title': 'ഫൗണ്ടർ വെസ്റ്റിംഗ്', 'rows': [('ഘട്ടം', 'പതുക്കെ ലഭിക്കുന്നു'), ('ലക്ഷ്യം', 'സുരക്ഷിതത്വം'), ('നിയമം', 'ആർട്ടിക്കിൾസിൽ വേണം')], 'total': ('ഓഹരി', 'സുരക്ഷിതം')},
 ['ഓഹരികൾ ഘട്ടം ഘട്ടമായി കൈവരുന്ന രീതിയേയാണ് ഫൗണ്ടർ വെസ്റ്റിംഗ് എന്ന് പറയുന്നത്.', 'തുടക്കക്കാർ പെട്ടെന്ന് കമ്പനി വിട്ടുപോയാൽ ബാക്കിയുള്ളവർക്ക് പ്രയാസം ഉണ്ടാകാതിരിക്കാനാണ് ഇത്.'],
 'ഫൗണ്ടർ വെസ്റ്റിംഗ് കൃത്യമായാൽ,\nകമ്പനിയുടെ ഭാവിയും സുരക്ഷിതം.', topics.CTAS['inv'][0], mentor='B', series='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്', ep=13, next='പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് നിയമങ്ങൾ', scene='home', theme='crm',
 cap_ml='അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്, എപ്പിസോഡ് 13:\nഫൗണ്ടർ വെസ്റ്റിംഗിനെക്കുറിച്ച് അറിയേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ എപ്പിസോഡിൽ നമ്മൾ ചർച്ച ചെയ്യുന്നു.\nഫൗണ്ടർ വെസ്റ്റിംഗ് എന്താണെന്ന് മനസ്സിലായോ?\nഅടുത്ത എപ്പിസോഡ് മിസ്സ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Arun's First Funding, episode 13:\nEverything you need to know about founder vesting is discussed in this episode.\nDid you understand what founder vesting is?\nFollow so you don't miss the next episode.",
 cap_mg='Aruninte First Funding, episode 13:\nFounder vesting kurichullu ariyendathu enthanennu ee episodeil parayunnu.\nManassilayoo?\nAdutha episode miss aakathirikkan follow cheyyoo.')
