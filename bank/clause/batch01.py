# clause batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_CLAUSE. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_CLAUSE, CTA_REDFLAG = topics.CTA_CLAUSE, topics.CTA_REDFLAG

duo('cld001', 'dev_contract', 'A', 'office', 'ആപ്പ് എന്ന്\nമാത്രം എഴുതി.\nബാക്കി എക്സ്ട്രാ!', [('A', 'wide', 'രാഹുലേ, കരാറിൽ ആപ്പ് ഉണ്ടാക്കും എന്ന് മാത്രം. ഇപ്പോൾ അഡ്മിൻ പാനലും ഐഫോൺ വേർഷനും എക്സ്ട്രാ എന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, വ്യക്തമല്ലാത്ത സ്കോപ്പ് ആണ് ഏറ്റവും സാധാരണ കെണി.'), ('A', 'A', 'ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'അടുത്ത കരാറിൽ ഡെലിവറബിൾ ലിസ്റ്റ്, അക്സപ്റ്റൻസ് മാനദണ്ഡം, എത്ര തിരുത്തൽ, മാറ്റത്തിനുള്ള പ്രക്രിയ.'), ('A', 'wide', 'സോഴ്സ് കോഡും IP-യും കമ്പനിക്ക് എന്നും എഴുതുക.'), ('V', 'wide', 'വ്യക്തമായി എഴുതിയാൽ തർക്കം കുറയും.')],
 'വ്യക്തമായി എഴുതിയാൽ\nതർക്കം കുറയും', CTA_CLAUSE, theme='crm',
 cap_ml='ആപ്പ് ഉണ്ടാക്കും എന്ന് മാത്രം എഴുതിയ കരാർ തർക്കത്തിലേക്ക് നയിക്കും. ഡെലിവറബിൾ ലിസ്റ്റ്, അക്സപ്റ്റൻസ് മാനദണ്ഡം, തിരുത്തലുകളുടെ എണ്ണം, മാറ്റങ്ങളുടെ പ്രക്രിയ, സോഴ്സ് കോഡ് കൈമാറ്റം എഴുതുക. നിങ്ങളുടെ കരാറിൽ സ്കോപ്പ് വ്യക്തമാണോ?',
 cap_en="The contract only said 'build an app', so now the admin panel and iPhone version are 'extra'. Write the deliverables, acceptance criteria, revision rounds, change process and source-code handover. Is your scope clear?",
 cap_mg='App undaakkum ennu maathram ezhuthiya karaar tharkkathilekku nayikkum. Deliverable list, acceptance criteria, thiruthalukalude ennam, maattangalude prakriya, source code kaimaattam ezhuthuka. Ningalude karaaril scope vyakthamaano?')

duo('cld002', 'late_payment', 'B', 'hospital', 'നാല് മാസമായി\nപണം കിട്ടിയില്ല.\nകരാറിൽ തീയതി ഇല്ല', [('A', 'wide', 'ജോസഫേ, വലിയ കമ്പനിക്ക് സാധനം കൊടുത്തിട്ട് നാല് മാസം. പണം ഇതുവരെ ഇല്ല.'), ('V', 'V', 'ലക്ഷ്മീ, നിങ്ങൾ ഉദ്യം രജിസ്റ്റർ ചെയ്ത മൈക്രോ അല്ലെങ്കിൽ സ്മോൾ ബിസിനസാണോ?'), ('A', 'A', 'അതെ.'), ('V', 'V', 'എങ്കിൽ നിയമം പറയുന്നത്: സമ്മതിച്ച സമയത്ത്, പരമാവധി നാൽപ്പത്തഞ്ച് ദിവസത്തിനുള്ളിൽ. വൈകിയാൽ പലിശ.'), ('A', 'wide', 'അടുത്ത കരാറിൽ പേയ്മെന്റ് തീയതിയും പലിശ ക്ലോസും എഴുതുക. MSME സമാധാൻ പോർട്ടലും ഉണ്ട്.'), ('V', 'wide', 'തീയതി എഴുതിയാൽ പണം വരും.')],
 'തീയതി എഴുതിയാൽ\nപണം വരും', CTA_REDFLAG, theme='faq',
 cap_ml='ഉദ്യം രജിസ്റ്റർ ചെയ്ത മൈക്രോ, സ്മോൾ സപ്ലയർമാർക്ക് സമ്മതിച്ച സമയത്ത്, പരമാവധി 45 ദിവസത്തിനുള്ളിൽ പണം കിട്ടണം; വൈകിയാൽ RBI ബാങ്ക് റേറ്റിന്റെ മൂന്നിരട്ടി പലിശ. കരാറിൽ പേയ്മെന്റ് തീയതി എഴുതൂ. നിങ്ങൾക്ക് പണം വൈകി കിട്ടുന്നുണ്ടോ?',
 cap_en='Four months and no payment. Registered micro and small suppliers must be paid within the agreed time, never more than 45 days, with interest at three times the RBI bank rate if late; write payment dates into every contract and use MSME Samadhaan if needed. Are you paid late?',
 cap_mg='Udyam register cheytha micro, small suppliers-inu sammathicha samayathu, paramaavadhi 45 divasathinullil panam kittanam; vaikiyaal RBI bank rate-inte moonniratti palisha. Karaaril payment date ezhuthu. Ningalkku panam vaiki kittunnundo?')

duo('cld003', 'term_sheet', 'A', 'rooftop', 'ടേം ഷീറ്റിൽ\nഒരു വരി: ഫുൾ\nറാച്ചറ്റ്', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ടേം ഷീറ്റ് അയച്ചു. ആന്റി ഡൈല്യൂഷൻ, ഫുൾ റാച്ചറ്റ് എന്ന് കണ്ടു. പ്രശ്നമുണ്ടോ?'), ('V', 'V', 'ആര്യേ, അടുത്ത റൗണ്ട് കുറഞ്ഞ വാല്യുവേഷനിൽ നടന്നാൽ ഇൻവെസ്റ്ററുടെ ഷെയർ നിരക്ക് ആ ഏറ്റവും കുറഞ്ഞ നിരക്കിലേക്ക് മാറും.'), ('A', 'A', 'അപ്പോ നമുക്ക്?'), ('V', 'V', 'ഫൗണ്ടർമാരുടെ ശതമാനം വല്ലാതെ കുറയും. വെയ്റ്റഡ് ആവറേജ് ആണ് സാധാരണ ന്യായമായത്.'), ('A', 'wide', 'ലിക്വിഡേഷൻ പ്രിഫറൻസും ഡ്രാഗ് അലോങ്ങും കൂടി മനസ്സിലാക്കി ഒപ്പിടുക.'), ('V', 'wide', 'ഒരു വരി, വലിയ നഷ്ടം.')],
 'ഒരു വരി,\nവലിയ നഷ്ടം', CTA_REDFLAG, theme='new',
 cap_ml='ടേം ഷീറ്റിലെ ഫുൾ റാച്ചറ്റ് ആന്റി ഡൈല്യൂഷൻ അടുത്ത റൗണ്ട് കുറഞ്ഞ വാല്യുവേഷനിൽ നടന്നാൽ ഫൗണ്ടർമാരെ വല്ലാതെ ഡൈല്യൂട്ട് ചെയ്യും. വെയ്റ്റഡ് ആവറേജ് സാധാരണ ന്യായമാണ്. ലിക്വിഡേഷൻ പ്രിഫറൻസും ഡ്രാഗ് അലോങ്ങും നോക്കൂ. നിങ്ങൾക്ക് ടേം ഷീറ്റ് കിട്ടിയോ?',
 cap_en="One line in the term sheet said 'full ratchet'. In a down round it resets the investor's entry terms to the lowest later round and heavily dilutes founders; broad-based weighted average is usually fairer. Check liquidation preference and drag-along too. Have you got a term sheet?",
 cap_mg='Term sheet-ile full ratchet anti-dilution adutha round kuranja vilayil nadannaal founders-ine vallaathe dilute cheyyum. Weighted average saadhaarana nyaayamaanu. Liquidation preference-um drag-along-um nokku. Ningalkku term sheet kittiyo?')

