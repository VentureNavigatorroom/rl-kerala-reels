# gtm: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd135', 'first_customers', 'B', 'office', 'നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ എവിടെയുണ്ട്?', [('A', 'wide', 'രാഹുലേ, GTM പ്ലാൻ തുടങ്ങാൻ ആദ്യ കസ്റ്റമർ എവിടെ കണ്ടെത്താം?'), ('V', 'V', 'നേഹ, എന്ത് മാനദണ്ഡം നോക്കണം?'), ('A', 'A', 'ഒരു നഗരം, ഒരു നിഷ്, ഒരു പ്രശ്നം – അതാണ് ആദ്യം.'), ('V', 'wide', 'ചെറിയതിൽ തുടങ്ങൂ, പഠിച്ച് വളരൂ.')],
 'പഠിച്ചാൽ വളരും\nപുതിയ കസ്റ്റമർ കണ്ടെത്താം', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='GTM പ്ലാൻ തയ്യാറാക്കാൻ ആലോചിക്കുകയാണോ? ആദ്യ കസ്റ്റമർ കണ്ടെത്തൽ പ്രധാനമാണ്. നിങ്ങൾക്ക് എന്താണ് ചോദ്യമെന്ന് അറിയിക്കൂ?',
 cap_en='Thinking of creating a GTM plan? Finding your first customer is key. What challenges do you face?',
 cap_mg='GTM plan thayarakkam? First customer kandethal important. Ningalude doubts paranju tharu?')

desk('jmk004', 'first_customers', 'A', 'ബിസിനസ് തുടങ്ങുമ്പോൾ \nവലിയ പരസ്യം വേണോ?', [('W', 'wide', 'ബിസിനസ് തുടങ്ങുമ്പോൾ എല്ലാവരിലേക്കും എത്താൻ വലിയ പരസ്യം നൽകണോ?'), ('K', 'react:mouth', 'വേണ്ട. എല്ലാവരെയും നോക്കിയാൽ നീ പെടും. ഒരു പ്രത്യേക ഗ്രൂപ്പിനെ മാത്രം നോക്ക്.'), ('W', 'close', 'എല്ലാവരും കസ്റ്റമേഴ്സ് അല്ലേ? എന്തിനാ ഒരാളെ മാത്രം നോക്കുന്നത്?'), ('K', 'panel:search', 'ഷീല ഒരു പ്രത്യേക തരം കസ്റ്റമറെ മാത്രം ആദ്യം തിരഞ്ഞെടുത്തു.'), ('K', 'panel:chat', 'അവൾ ആ ഒരു പ്രശ്നം പരിഹരിച്ച് നേരിട്ട് വിൽപന നടത്തി.'), ('W', 'think:phone', 'പരസ്യം ഇല്ലാതെ എങ്ങനെ ആദ്യ കസ്റ്റമറെ കിട്ടും?'), ('K', 'panel:calendar', 'ഫൗണ്ടർ തന്നെ നേരിട്ട് വിറ്റ് പഠിച്ച ശേഷമേ സ്ക്രിപ്റ്റ് ഉണ്ടാക്കാവൂ.'), ('K', 'panel:growth', 'ഒരു സ്ഥലത്ത് തുടങ്ങി ലാഭം കണ്ടാൽ മാത്രം പരസ്യത്തിലേക്ക് കടക്കൂ.'), ('W', 'gag:shake', 'ശരിയാ! വലിയ പരസ്യം നൽകി വെറുതെ പൈസ കളയുമായിരുന്നു!'), ('K', 'react:laugh', 'ആദ്യം ഒരു ചെറിയ ഗ്രൂപ്പിൽ വിജയം കാണിക്ക്.')],
 'ആദ്യം ഒരു ചെറിയ ഗ്രൂപ്പിൽ \nവിജയിക്കാൻ ശ്രമിക്കൂ', topics.CTAS['gtm'][0], example='ഷീല', theme='faq', opener='shop',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ എല്ലാവരെയും കസ്റ്റമർ ആക്കാൻ ശ്രമിക്കരുത്. ഒരു പ്രത്യേക വിഭാഗത്തെ കണ്ടെത്തി അവർക്ക് നേരിട്ട് വിൽക്കാൻ ശ്രമിക്കൂ. വിജയിച്ച ശേഷം മാത്രം പരസ്യങ്ങൾക്കായി പണം ചിലവാക്കാം. നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en="Don't try to sell to everyone at once. Find a niche, sell manually first, and learn from them. Scale with ads only after initial success. What is your GTM strategy?",
 cap_mg='Aadyam oru niche kandethoo. Nerittu vilppana nadathi padikkoo. Ningalude aadyathe customer aaraanu?')

