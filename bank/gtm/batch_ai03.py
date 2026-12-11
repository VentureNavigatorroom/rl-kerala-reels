# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd044', 'local_shop_gtm', 'B', 'home', 'കട തുറന്നു, പക്ഷേ ആളുകൾ അറിഞ്ഞില്ല', [('A', 'wide', 'അരുണേ, എല്ലാ സോഷ്യൽ മീഡിയയിലും ഒരേ സമയം പോസ്റ്റ് ചെയ്തു.'), ('V', 'V', 'സ്നേഹേ, എന്നിട്ട് എന്തുണ്ടായി? ഒരാളും കടയിലേക്ക് വന്നില്ല.'), ('A', 'A', 'ആളുകൾ എവിടെയാണോ അവിടെ ഒരു ചാനൽ മാത്രം നോക്കൂ.'), ('V', 'wide', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ വഴി ലോക്കൽ സെർച്ച് കൂട്ടൂ.')],
 'എല്ലാ ഇടത്തും പരസ്യം വേണ്ട\nഒരു ചാനൽ മാത്രം വിജയിപ്പിക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='എല്ലാ സ്ഥലത്തും ഒരുമിച്ച് പരസ്യം ചെയ്യുന്നത് ഒഴിവാക്കൂ. ലോക്കൽ കസ്റ്റമർമാരെ കണ്ടെത്താൻ എന്താണ് വഴി? നിങ്ങളുടെ അഭിപ്രായം പറയൂ.',
 cap_en='Avoid advertising everywhere at once. Focus on local search and one main channel. What is your strategy?',
 cap_mg='എല്ലാ ഇടത്തും ഒരേ സമയം പരസ്യം ചെയ്യേണ്ട. ലോക്കൽ സെർച്ച് എങ്ങനെ ഉപയോഗിക്കും?')

duo('jmt046', 'b2b_service_gtm', 'A', 'library', '3 കാര്യം: സ്ഥാപനം വളർത്താൻ', [('A', 'wide', 'അനൂപേ, സ്ഥാപന ഉടമ തന്നെ നേരിട്ട് വിൽപ്പന നടത്തുക.'), ('V', 'V', 'ഗ്രീഷ്മേ, കസ്റ്റമറുടെ സംശയങ്ങൾ കുറിച്ച് വെക്കുക.'), ('A', 'A', 'അതിന് ശേഷം മാത്രം ഒരു സെയിൽസ് സ്ക്രിപ്റ്റ് തയ്യാറാക്കുക.'), ('V', 'wide', 'പഠിച്ചറിഞ്ഞ ശേഷം മാത്രം ടീമിനെ ഏൽപ്പിക്കുക.')],
 'സ്വയം വിറ്റ് പഠിക്കൂ\nപിന്നെ ടീമിനെ വെക്കൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='ആദ്യത്തെ വിൽപ്പന സ്ഥാപന ഉടമ തന്നെ ചെയ്യുന്നതിന്റെ പ്രയോജനം എന്താണ്? നിങ്ങളുടെ ബിസിനസ് ടീമിനെക്കുറിച്ചുള്ള അഭിപ്രായം പറയൂ.',
 cap_en='Why founder-led sales help in the beginning. How do you handle your initial customer talks?',
 cap_mg='ആദ്യം സ്വയം വിറ്റ് പഠിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ. നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.')

duo('jmd047', 'distributor_route', 'B', 'metro', 'ഓരോ മാസവും പുതിയ കസ്റ്റമറെ തേടുന്നു', [('A', 'wide', 'കിരണേ, പഴയ കസ്റ്റമർമാർ പിന്നെ തിരിച്ചു വന്നതേയില്ല.'), ('V', 'V', 'അഞ്ജലീ, അവർ വീണ്ടും വാങ്ങാൻ എന്താണ് വഴി?'), ('A', 'A', 'കസ്റ്റമർ നൽകുന്ന തുകയും ചിലവും ട്രാക്ക് ചെയ്യുക.'), ('V', 'wide', 'ഫലം തരാത്ത ചാനലുകൾ ഉടൻ നിർത്തുക.')],
 'ലഭിക്കുന്ന തുകയും ചെലവും\nകൃത്യമായി നോക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='കസ്റ്റമറെ നിലനിർത്താൻ എന്ത് ചെയ്യണം? പണം തരാത്ത ചാനലുകൾ ഒഴിവാക്കുക. നിങ്ങളുടെ ബിസിനസിൽ ഇത് എങ്ങനെ ബാധിക്കും?',
 cap_en='Track your customer acquisition cost against repeat orders. How do you retain your clients?',
 cap_mg='റിപ്പീറ്റ് ഓർഡറുകൾക്കായി എന്തൊക്കെ ശ്രദ്ധിക്കണം? നിങ്ങളുടെ പ്ലാൻ എന്താണ്?')

toon('jmx12', 'distributor_route', 'B', {'A': 'അഖിൽ', 'B': 'അപ്പൂപ്പൻ'}, 'ഓർഡർ കിട്ടി;\nകണക്ക് നോക്കുമ്പോൾ നഷ്ടം', [('A', 'ഓർഡർ വരുന്നുണ്ട്, പക്ഷേ ലാഭം കയ്യിൽ കിട്ടുന്നില്ല.'), ('B', 'അഖിേല, ഓരോ കസ്റ്റമറെയും കിട്ടാൻ ആകുന്ന ചെലവ് കണക്കാക്കണം.'), ('A', 'ചെലവ് എങ്ങനെ കണക്കാക്കും?'), ('B', 'കസ്റ്റമർ തരുന്ന തുകയും ചെലവും നോക്കുക; നഷ്ടമുള്ള ചാനൽ ഉടൻ നിർത്തുക.')],
 {'title': 'ചെലവ് കണക്ക്', 'rows': [('ചെലവ്', 'ഓരോ കസ്റ്റമർക്കും'), ('വരുമാനം', 'കാലക്രമേണ'), ('തീരുമാനം', 'നഷ്ടം നിർത്തുക')], 'total': ('ലാഭം', 'കൃത്യം')},
 ['ഓരോ കസ്റ്റമറെയും നേടാൻ ആകുന്ന ചെലവ് നോക്കുക.', 'ഫലം തരാത്ത ചാനലുകൾ നിർത്തിവെക്കുക.'],
 'ചെലവ് കൂടുമ്പോൾ ചാനൽ നിർത്തുക,\nകണക്കുകൾ കൃത്യമായി നോക്കുക.', topics.CTAS['gtm'][1], mentor='B', series='അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ', ep=12, next='അടുത്ത ടൗൺ', scene='shop', theme='faq',
 cap_ml='അഖിലിന്റെ ആദ്യ കസ്റ്റമർമാർ, എപ്പിസോഡ് 12: കസ്റ്റമറെ നേടാനുള്ള ചെലവും അവർ തരുന്ന വരുമാനവും തമ്മിൽ താരതമ്യം ചെയ്യുക. ഫലമില്ലാത്തവ നിർത്തുക.\n\nFIRSTSALE എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Akil's First Customers, episode 12: Compare the cost to win a customer with their value over time. Stop non-paying channels.\n\nComment FIRSTSALE!",
 cap_mg='Akilinte adhya customers, episode 12: Customerne nedanulla chilavum varumanavum nokki, labhamillathathu niruthuka.\n\nComment FIRSTSALE!')

