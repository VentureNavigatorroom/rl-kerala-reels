# room: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rmd001', 'investor_ready', 'A', 'office', 'ബാങ്ക് ലോണിന് ചോദിച്ചപ്പോൾ\nഡോക്യുമെന്റുകൾ കാണാനില്ല', [('A', 'wide', 'രാഹുലേ, ബാങ്ക് മാനേജർ പേപ്പറുകൾ ചോദിച്ചപ്പോൾ വാട്സാപ്പ് ചാറ്റിൽ പരതുകയാണ്.'), ('V', 'V', 'നേഹ, അങ്ങനെയാണെങ്കിൽ പിന്നെ എന്തിനാണ് കൃത്യമായി സൂക്ഷിക്കുന്നത്?'), ('A', 'A', 'ഇൻവെസ്റ്റർമാർക്കും ബാങ്കുകൾക്കും ആവശ്യമായ രേഖകൾ ഒരു ഓൺലൈൻ റൂമിൽ സൂക്ഷിക്കാം.'), ('V', 'wide', 'എല്ലാ ഡോക്യുമെന്റുകളും കൃത്യസമയത്ത് കൈയിൽ കിട്ടാൻ ഇത് സഹായിക്കും.')],
 'രേഖകൾ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കൂ സുഹൃത്തേ', topics.CTAS['room'][0], theme='crm',
 cap_ml='ബാങ്ക് ലോണിനും ഗ്രാന്റുകൾക്കും ആവശ്യമായ രേഖകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഓൺലൈൻ റൂം ഉപയോഗിക്കൂ.',
 cap_en='Keep all your company documents ready for banks and investors in one online room.',
 cap_mg='Bank loanum grantukalkum thevayaya rekshakal oru online roomil sookshikoo.')

duo('rmd002', 'deadline_misser', 'A', 'rooftop', 'കംപ്ലയൻസ് ഡെഡ്\u200cലൈൻ തെറ്റിച്ച് പിഴ\nഒടുക്കേണ്ടി വന്നു', [('A', 'wide', 'ശ്യാമേ, തീയതി കഴിഞ്ഞുപോയത് അറിഞ്ഞത് ഫൈൻ വന്നപ്പോഴാണ്.'), ('V', 'V', 'ആര്യേ, ഇങ്ങനെയുള്ള തീയതികൾ ഓർമ്മിപ്പിക്കാൻ ആരെങ്കിലും ഉണ്ടെങ്കിൽ?'), ('A', 'A', 'കംപ്ലയൻസ് ഡെഡ്\u200cലൈനുകൾക്ക് മുൻപ് തന്നെ ഓർമ്മപ്പെടുത്തലുകൾ ലഭിക്കും.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഫയലിംഗ് ചെയ്ത് പിഴകൾ ഒഴിവാക്കാം.')],
 'ഡെഡ്\u200cലൈനുകൾ തെറ്റിക്കാതെ\nമുന്നോട്ട് പോകൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='കംപ്ലയൻസ് ഡെഡ്\u200cലൈനുകൾ സമയത്തിന് ഓർമ്മിക്കാൻ റൂം സഹായിക്കും.',
 cap_en='Never miss a compliance deadline with timely reminders.',
 cap_mg='Compliance deadlines samayathulathu ormikkum.')

duo('rmd003', 'paper_chaos', 'B', 'library', 'ഫയലുകൾ ചിതറികിടന്ന് ആവശ്യസമയത്ത്\nകിട്ടുന്നില്ല', [('A', 'wide', 'അനൂപേ, ഓഫീസിൽ അത്യാവശ്യ രേഖ അന്വേഷിക്കുമ്പോൾ ഒന്നും കൈയിൽ കിട്ടുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ പേപ്പറുകളും ഓരോ സ്ഥലത്ത് വെച്ചാൽ പിന്നെ എങ്ങനെ നടക്കും?'), ('A', 'A', 'ഒരു ഓൺലൈൻ റൂമിൽ എല്ലാ കമ്പനി രേഖകളും ഒന്നിച്ച് സൂക്ഷിക്കാം.'), ('V', 'wide', 'എന്ത് രേഖ എവിടെയുണ്ടെന്ന് അറിയാൻ ചെക്ക്\u200cലിസ്റ്റും ലഭ്യമാണ്.')],
 'രേഖകളുടെ കുഴപ്പം\nഇനി വേണ്ട', topics.CTAS['room'][0], theme='new',
 cap_ml='കമ്പനി രേഖകൾ നഷ്ടപ്പെടാതെ ഒരു റൂമിൽ സൂക്ഷിക്കൂ.',
 cap_en='Organize all your company documents in one online space.',
 cap_mg='Company rekhakal oru roomil sookshikoo.')

duo('rmt004', 'loan_ready', 'B', 'metro', '3 കാര്യം: ബാങ്ക് ലോണിന് ആവശ്യമായ\nപ്രധാന രേഖകൾ', [('A', 'wide', 'കിരണേ, ബിസിനസ് ലോണിനായി ബാങ്കിൽ പോകും മുൻപ് ഈ രേഖകൾ തയ്യാറാണോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത്രയധികം പേപ്പറുകൾ ഒന്നിച്ച് കണ്ടെത്താൻ പ്രയാസമാണോ?'), ('A', 'A', 'എല്ലാ പ്രധാന രേഖകളും ഒരു ഓൺലൈൻ റൂമിൽ സുരക്ഷിതമായി വെക്കാം.'), ('V', 'wide', 'ചെക്ക്\u200cലിസ്റ്റ് ഉപയോഗിച്ച് എന്തൊക്കെ കുറവെന്ന് എളുപ്പം മനസ്സിലാക്കാം.')],
 'ലോണിനായി തയ്യാറെടുക്കൂ\nഎളുപ്പത്തിൽ', topics.CTAS['room'][0], theme='tip',
 cap_ml='ബാങ്ക് ലോണിന് ആവശ്യമായ രേഖകൾ ഒരു റൂമിൽ സൂക്ഷിക്കൂ.',
 cap_en='Keep documents ready for bank loans easily.',
 cap_mg='Bank loan thevayaya rekhakal oru roomil sookshikoo.')

duo('rmd005', 'investor_ready', 'B', 'home', 'ഇൻവെസ്റ്റർമാർ രേഖകൾ ചോദിക്കുമ്പോൾ\nഎവിടെയാണ് നോക്കേണ്ടത്?', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഒരു ഓഡിറ്റിനോ ഇൻവെസ്റ്റർ മീറ്റിംഗിനോ വിളിച്ചാൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ഡോക്യുമെന്റുകളും അപ്പോൾ തേടിപ്പിടിക്കാൻ സമയം കിട്ടുമോ?'), ('A', 'A', 'റൂം ഉപയോഗിച്ച് എല്ലാ കമ്പനി രേഖകളും ഒരിടത്ത് തയ്യാറാക്കി വെക്കാം.'), ('V', 'wide', 'ആവശ്യപ്പെടുമ്പോൾ നിമിഷങ്ങൾക്കുള്ളിൽ രേഖകൾ കാണിച്ചു കൊടുക്കാം.')],
 'ഇൻവെസ്റ്റർമാർക്കായി തയ്യാറാവൂ\nഇപ്പോൾ തന്നെ', topics.CTAS['room'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ ചോദിക്കുമ്പോൾ രേഖകൾ ഉടൻ നൽകാൻ റൂം സഹായിക്കും.',
 cap_en='Be investor ready with all documents in one place.',
 cap_mg='Investor ready aakoo ellam oridathu.')

duo('rmd006', 'deadline_misser', 'B', 'gym', 'ഏതൊക്കെ ഫയലിംഗ് തീയതികളാണ്\nഅടുത്തുള്ളത് എന്നറിയാമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, വലിയ ബിസിനസ് മീറ്റിംഗിനിടയിൽ ഫയലിംഗ് ഡെഡ്\u200cലൈൻ മറന്നുപോയി.'), ('V', 'V', 'റിയാ, ഇത്തരം തീയതികൾ ഓർമ്മപ്പെടുത്താൻ ആരെങ്കിലും ഉണ്ടായിരുന്നെങ്കിൽ?'), ('A', 'A', 'ഓരോ കംപ്ലയൻസ് ഡെഡ്\u200cലൈനും കൃത്യസമയത്ത് ഓർമ്മപ്പെടുത്തലുകൾ കിട്ടും.'), ('V', 'wide', 'പിഴകൾ ഒഴിവാക്കാൻ ഈ മുൻകരുതൽ ഉപകരിക്കും.')],
 'കൃത്യസമയത്ത് ഫയൽ ചെയ്യൂ\nസുരക്ഷിതരായിരിക്കൂ', topics.CTAS['room'][0], theme='faq',
 cap_ml='ഡെഡ്\u200cലൈൻ റിമൈൻഡറുകൾ വഴി പിഴകൾ ഒഴിവാക്കാം.',
 cap_en='Avoid penalties with compliance deadline reminders.',
 cap_mg='Penalties ozhivakkan reminders upayogikoo.')

duo('rmd007', 'paper_chaos', 'A', 'hospital', 'കമ്പനി രേഖകൾ നഷ്ടപ്പെടാതെ\nസൂക്ഷിക്കാൻ ഒരു വഴി', [('A', 'wide', 'ജോസഫേ, ഫോണിലും ലാപ്ടോപ്പിലുമായി ഫയലുകൾ പരന്നുകിടക്കുകയാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, ആവശ്യത്തിന് ഒരു ഡോക്യുമെന്റ് കിട്ടാൻ മണിക്കൂറുകൾ വേണ്ടിവരുന്നു.'), ('A', 'A', 'എല്ലാ കമ്പനി രേഖകളും ഒരു ഓൺലൈൻ റൂമിൽ ക്രമമായി വെക്കാം.'), ('V', 'wide', 'മാസം 199 രൂപയ്ക്ക് ഈ ഓൺലൈൻ റൂം ഉപയോഗപ്പെടുത്താം.')],
 'രേഖകൾ ഇനി ഒരിക്കലും\nനഷ്ടപ്പെടില്ല', topics.CTAS['room'][0], theme='new',
 cap_ml='മാസം 199 രൂപ നിരക്കിൽ ഓൺലൈൻ റൂം ഉപയോഗിച്ച് രേഖകൾ സൂക്ഷിക്കൂ.',
 cap_en='Use the online room to manage documents for 199 rupees a month.',
 cap_mg='Maasam 199 roopakk online room upayogikoo.')

