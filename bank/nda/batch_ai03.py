# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd055', 'agency_client', 'B', 'library', 'എൻഡിഎ എപ്പോൾ\nനിയമപരമായി സാധുവാകും?', [('A', 'wide', 'അനൂപേ, എൻഡിഎ ഒപ്പിട്ടു എന്നാൽ അത് കോടതിയിൽ നിൽക്കുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താൽ സാധുവാണ്.'), ('A', 'A', 'ശരിയായി ഡ്രാഫ്റ്റ് ചെയ്ത് സ്റ്റാമ്പ് ചെയ്ത കരാറുകൾ നടപ്പിലാക്കാം.'), ('V', 'wide', 'നിയമപരമായ എല്ലാ വശങ്ങളും നോക്കി മാത്രം കരാർ ഒപ്പിടുക.')],
 'ശരിയായ സ്റ്റാമ്പ്\nനിയമം പാലിക്കുക', topics.CTAS['nda'][1], theme='new',
 cap_ml='ഒരു എൻഡിഎ നിയമപരമായി സാധുവാകാൻ എന്തൊക്കെ വേണം? സ്റ്റാമ്പ് നിയമങ്ങളെ കുറിച്ച് അറിയാം. കൂടുതൽ വിവരങ്ങൾക്ക് രഹസ്യം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What makes an NDA legally valid? Know about stamp laws. Comment secret for more info.',
 cap_mg='Oru NDA niyamaparamaayi sadhuvakaan entokke venam? Stamp niyamangale kurichu ariyaam. Kooduthal விவரങ്ങൾക്ക് secret ennu comment cheyyu.')

duo('ndd057', 'vendor_supplier', 'B', 'rooftop', 'പരസ്പരമുള്ള കരാർ\nഎന്തുകൊണ്ട് പ്രധാനം?', [('A', 'wide', 'ശ്യാമേ, രണ്ട് കൂട്ടർക്കും വിവരങ്ങൾ കൈമാറുമ്പോൾ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ആര്യേ, പരസ്പരമുള്ള അല്ലെങ്കിൽ മ്യൂച്വൽ ആയ എൻഡിഎ ഉപയോഗിക്കാം.'), ('A', 'A', 'ഇത് രണ്ട് ഭാഗത്തുമുള്ള രഹസ്യങ്ങളെയും ഒരുപോലെ സംരക്ഷിക്കും.'), ('V', 'wide', 'വ്യാപാര ബന്ധങ്ങളിൽ ഇരുവശത്തെയും സുരക്ഷിതത്വം ഉറപ്പാക്കുക.')],
 'പരസ്പര സുരക്ഷിതത്വം\nവളരെ പ്രധാനം', topics.CTAS['nda'][1], theme='faq',
 cap_ml='മ്യൂച്വൽ എൻഡിഎ എപ്പോഴാണ് ഉപയോഗിക്കേണ്ടത്? ബിസിനസ് പങ്കാളികൾ ഇത് അറിയണം. രഹസ്യം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='When should you use a mutual NDA? Business partners must know this. Comment secret.',
 cap_mg='Mutual NDA eppozhanu upayogikkendathu? Business pankalikal ithu ariyanam. Secret ennu comment cheyyu.')

duo('ndt058', 'employee_nda', 'A', 'office', '3 കാര്യം:\nഎൻഡിഎ എഴുതുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, എൻഡിഎ തയ്യാറാക്കുമ്പോൾ ഏതൊക്കെ പ്രധാന കാര്യങ്ങൾ നോക്കണം?'), ('V', 'V', 'നേഹ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം ഇതിൽ ഉണ്ടായിരിക്കണം.'), ('A', 'A', 'കരാറിന്റെ കാലാവധിയും ലംഘിച്ചാൽ ഉള്ള പരിഹാരങ്ങളും വ്യക്തമാക്കുക.'), ('V', 'wide', 'സ്വതന്ത്രമായി വികസിപ്പിച്ച വിവരങ്ങൾ ഇതിൽ നിന്ന് ഒഴിവാക്കണം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nഎഴുതി ചേർക്കുക', topics.CTAS['nda'][0], theme='tip',
 cap_ml='ഒരു നല്ല എൻഡിഎ തയ്യാറാക്കാൻ ശ്രദ്ധിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഈ അറിവ് ഉപകാരപ്പെടുമെന്ന് കരുതുന്നു. അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Three key things to focus on while drafting a good NDA. Hope this helps. Comment your thoughts.',
 cap_mg='Oru nalla NDA thayaaraakkaan shraddhikkenda moonnu pradhaana karyangal. Ee arivu upakarappumennu karuthunathu. Abhiprayangal comment cheyyu.')

duo('ndd059', 'agency_client', 'A', 'metro', 'രഹസ്യം ചോർന്നാൽ\nഎന്ത് പരിഹാരം കിട്ടും?', [('A', 'wide', 'കിരണേ, കരാർ ലംഘിക്കപ്പെട്ടാൽ നിയമപരമായി എന്ത് ചെയ്യാൻ കഴിയും?'), ('V', 'V', 'അഞ്ജലീ, കോടതിയുടെ തടസ്സ ഉത്തരവ് പോലുള്ള പരിഹാരങ്ങൾ തേടാം.'), ('A', 'A', 'ഇൻജങ്ഷൻ വഴി കൂടുതൽ നഷ്ടങ്ങൾ തടയാൻ സാധിക്കും.'), ('V', 'wide', 'കരാറിൽ തന്നെ നിയമപരമായ പരിഹാരങ്ങൾ മുൻകൂട്ടി എഴുതുക.')],
 'നിയമപരമായ പരിഹാരം\nതേടുക', topics.CTAS['nda'][1], theme='crm',
 cap_ml='കരാർ ലംഘനം ഉണ്ടായാൽ എന്ത് നടപടി എടുക്കാം? കോടതിയുടെ സഹായത്തോടെ എങ്ങനെ പ്രതിരോധിക്കാം? രഹസ്യം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What action can be taken if an agreement is breached? How to use court help? Comment secret.',
 cap_mg='Krar langhanam undayaal entu nadapadi edukkam? Kodatiyude sahayathode engane prathirodhikkam? Secret ennu comment cheyyu.')
