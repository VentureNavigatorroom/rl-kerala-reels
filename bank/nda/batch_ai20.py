# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd126', 'freelancer_nda', 'B', 'library', 'ഫ്രീലാൻസർ ഒപ്പിട്ട NDA\nകാലാവധി ഇല്ലെങ്കിൽ?', [('A', 'wide', 'അനൂപേ, ഡിസൈൻ ചെയ്ത ഫ്രീലാൻസർ NDA-യിൽ കാലാവധി എഴുതിയില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, എത്ര കാലം ഈ രഹസ്യം സൂക്ഷിക്കണം?'), ('A', 'A', 'കാലാവധി വ്യക്തമായി എഴുതിയിട്ടില്ലെങ്കിൽ പ്രശ്നമാണ്.'), ('V', 'wide', 'വ്യക്തമായ കാലാവധി ചേർക്കുക.')],
 'കാലാവധി വ്യക്തമാക്കുക\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ഫ്രീലാൻസറുമായി ഒപ്പിടുന്ന NDA-യിൽ കാലാവധി വളരെ പ്രധാനമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് SECRET എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Duration is critical in freelancer NDAs. Comment SECRET to learn more.',
 cap_mg='Freelancer aayi oppidunna NDA yil kaalavadhi romba mukhyamanu. Comment SECRET.')

duo('ndd127', 'vendor_supplier', 'B', 'rooftop', 'സപ്ലയർക്ക് കൊടുത്ത പ്രൊഡക്റ്റ്\nNDA ഇല്ലെങ്കിൽ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ പുതിയ ഉൽപ്പന്നം സപ്ലയർക്ക് നൽകി.'), ('V', 'V', 'ആര്യേ, അവർ NDA ഒപ്പിട്ടു നൽകാൻ തയ്യാറല്ല.'), ('A', 'A', 'രഹസ്യങ്ങൾ പുറത്തുപോയാൽ നിയമനടടിക്ക് പ്രയാസമാണ്.'), ('V', 'wide', 'രേഖകൾ ഇല്ലാതെ കൈമാറരുത്.')],
 'രേഖകൾ ഉറപ്പാക്കുക\nവ്യാപാരം സുരക്ഷിതം', topics.CTAS['nda'][0], theme='new',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ സപ്ലയർക്ക് കൈമാറുമ്പോൾ NDA എത്രത്തോളം ആവശ്യമാണ്? അറിയാൻ NDA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How important is an NDA when sharing products with suppliers? Comment NDA below.',
 cap_mg='Puthiya ulppannangal supplier ku kaimarumbol NDA ethra tholam avashyamanu? Comment NDA.')

duo('ndd129', 'founder_pitching', 'A', 'metro', 'ഇൻവെസ്റ്റർ NDA ഒപ്പിടാൻ\nതയ്യാറല്ലെങ്കിൽ?', [('A', 'wide', 'കിരണേ, പിച്ച് ചെയ്യുമ്പോൾ ഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല என்கிறார்கள்.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എങ്ങനെ ഐഡിയ സേഫ് ആക്കും?'), ('A', 'A', 'ആദ്യ ഘട്ടത്തിൽ പല ഇൻവെസ്റ്റർമാരും NDA ഒപ്പിടാറില്ല.'), ('V', 'wide', 'വിശദാംശങ്ങൾ ശ്രദ്ധിച്ചു പങ്കിടുക.')],
 'ആദ്യ ഘട്ടത്തിൽ ജാഗ്രത\nവിവരങ്ങൾ ശ്രദ്ധിക്കുക', topics.CTAS['nda'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ പിച്ച് സ്റ്റേജിൽ NDA ഒപ്പിടാൻ മടിക്കുമ്പോൾ എന്ത് ചെയ്യണം? അറിയാൻ NDA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What to do when investors refuse to sign an NDA during pitches? Comment NDA.',
 cap_mg='Investor mar pitch stage il NDA oppidaan madikkumbol enthu cheyyanam? Comment NDA.')

duo('ndt130', 'employee_nda', 'B', 'office', '3 കാര്യം:\nജീവനക്കാരുടെ NDA-യിൽ വേണ്ടത്', [('A', 'wide', 'രാഹുലേ, ജീവനക്കാരുടെ NDA-യിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'നേഹ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം വേണം.'), ('A', 'A', 'പിന്നെ എക്സ്ക്ലൂഷൻസും പരിഹാരങ്ങളും എഴുതണം.'), ('V', 'wide', 'ശരിയായ നിയമോപദേശം തേടുക.')],
 'കൃത്യമായ വ്യവസ്ഥകൾ\nനിയമപരമായ സുരക്ഷ', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ജീവനക്കാരുമായുള്ള NDA തയ്യാറാക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ SECRET എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 things to include in employee NDAs. Comment SECRET for details.',
 cap_mg='Employee audaiyulla NDA thayarakkumbol arinjirikkanḍa 3 karyangal. Comment SECRET.')

duo('ndd131', 'founder_pitching', 'A', 'rooftop', 'മറ്റൊരു സംസ്ഥാനത്തുനിന്ന്\nNDA ഒപ്പിടുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, മറ്റൊരു സ്റ്റേറ്റിലെ കമ്പനിക്ക് NDA അയച്ചു കൊടുത്തു.'), ('V', 'V', 'ആര്യേ, അവർ അവിടെയുള്ള സ്റ്റാമ്പ് പേപ്പർ ഉപയോഗിക്കാമോ?'), ('A', 'A', 'സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമം അനുസരിച്ചായിരിക്കണം.'), ('V', 'wide', 'നിയമപരമായ ചട്ടങ്ങൾ പാലിക്കുക.')],
 'സ്റ്റാമ്പ് നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക', topics.CTAS['nda'][0], theme='new',
 cap_ml='ഇത് നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ. കൂട്ടുകാരന് ഉപകാരപ്പെടട്ടെ.',
 cap_en='Send this to your friend who is starting a business. Share it with them now.',
 cap_mg='Ithu nattil business thudangan thayarakkunna ungalukku friend ku anuppi kodukku. Share with your friend.')

