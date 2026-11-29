# nri batch05.py (29 Nov): returnee growing. Learnings from anonymised calls; no names, places or figures from them.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PRAVASI, CTA_NORKA = topics.CTA_PRAVASI, topics.CTA_NORKA

duo('pvd101', 'returnee_loan', 'A', 'home', 'പ്രവാസം കഴിഞ്ഞ്\nതുടങ്ങിയ ബേക്കറി\nനന്നായി പോകുന്നു', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് വന്ന് ലോണെടുത്ത് തുടങ്ങിയ ബേക്കറി നന്നായി പോകുന്നു. ഇനി വലുതാക്കണം.'), ('V', 'V', 'സ്നേഹേ, ലോൺ കൃത്യമായി അടയ്ക്കുന്നുണ്ടോ?'), ('A', 'A', 'ഉണ്ട്, ഒരു മുടക്കവുമില്ല.'), ('V', 'V', 'അതാണ് നിങ്ങളുടെ ശക്തി. കൃത്യമായ തിരിച്ചടവ് റെക്കോർഡ് അടുത്ത ലോണിന് സഹായിക്കും.'), ('A', 'wide', 'വലുതാക്കാൻ എത്ര, എന്തിന് എന്ന് പ്രോജക്ട് റിപ്പോർട്ടിൽ എഴുതുക. ലോണോ ഇൻവെസ്റ്ററോ എന്നതും അപ്പോൾ വ്യക്തമാകും.'), ('V', 'wide', 'റെക്കോർഡ് ആണ് മൂലധനം.')],
 'റെക്കോർഡ് ആണ്\nമൂലധനം', CTA_PRAVASI, theme='crm',
 cap_ml='പ്രവാസം കഴിഞ്ഞ് തുടങ്ങിയ ബിസിനസ് വളരുമ്പോൾ, കൃത്യമായ ലോൺ തിരിച്ചടവ് റെക്കോർഡ് ആണ് അടുത്ത ഘട്ടത്തിന്റെ ശക്തി. എത്ര, എന്തിന് എന്ന് പ്രോജക്ട് റിപ്പോർട്ടിൽ എഴുതി ലോണോ ഇൻവെസ്റ്ററോ എന്ന് തീരുമാനിക്കൂ. നിങ്ങളുടെ ബിസിനസ് എത്ര വർഷമായി?',
 cap_en='He came back from the Gulf, started a bakery with a loan, and repays on time; now he wants to grow. That clean repayment record is his strength for the next loan. Write how much and for what in a project report, then decide between a loan and an investor. How long has your business been running?',
 cap_mg='Pravaasam kazhinju thudangiya business valarumbol, krithyamaaya loan thiricchadavu record aanu adutha ghattathinte shakthi. Ethra, enthinu ennu project report-il ezhuthi loan-o investor-o ennu theerumaanikku. Ningalude business ethra varshamaayi?')

