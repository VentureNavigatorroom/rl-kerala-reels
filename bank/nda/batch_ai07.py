# nda: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd074', 'freelancer_nda', 'B', 'office', 'ഐഡിയ മാത്രം ഉള്ളവർ കേൾക്കൂ\nഎൻഡിഎയുടെ വാസ്തവം', [('A', 'wide', 'രാഹുലേ, ഫ്രീലാൻസർ എന്റെ പ്രധാന ഐഡിയ മോഷ്ടിക്കുമോ?'), ('V', 'V', 'നേഹ, അതിന് ഒരു എൻഡിഎ ഒപ്പിട്ടാൽ പോരേ?'), ('A', 'A', 'ഇന്ത്യയിൽ സ്റ്റാമ്പ് ചെയ്ത എൻഡിഎ മാത്രമേ നിയമാനുസൃതമാകൂ.'), ('V', 'wide', 'സ്റ്റാമ്പ് പേപ്പറിൽ കൃത്യമായി തയ്യാറാക്കി ഒപ്പിടുക.')],
 'നിയമപരമായ എൻഡിഎ\nബിസിനസിന് സുരക്ഷ നൽകും', topics.CTAS['nda'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് രഹസ്യങ്ങൾ സുരക്ഷിതമാണോ? സ്റ്റാമ്പ് പേപ്പറിൽ ഒപ്പിട്ട എൻഡിഎ മാത്രമേ കോടതിയിൽ നിലനിൽക്കൂ. സവിശേഷമായ വിവരങ്ങൾ കൃത്യമായി രേഖപ്പെടുത്തണം. നിങ്ങളുടെ എൻഡിഎ നിയമപരമായി സാധുതയുള്ളതാണോ?',
 cap_en='Are your business secrets safe? Only properly stamped NDAs are enforceable in India. Make sure confidential terms are clearly defined. Is your agreement legally valid?',
 cap_mg='Ningalude business secrets safe aano? Stamp cheytha NDA maathrame courtil nilanilkoo. Legal rules ariyo?')

duo('ndd075', 'agency_client', 'A', 'library', 'ഇന്റർനെറ്റിലുള്ള വിവരത്തിന് എൻഡിഎ?\nവലിയ അബദ്ധം', [('A', 'wide', 'അനൂപേ, പൊതുവായ കാര്യങ്ങൾക്കും എൻഡിഎ വെക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ വിവരവും എൻഡിഎ വഴി സംരക്ഷിക്കാൻ കഴിയുമോ?'), ('A', 'A', 'നേരത്തെ ലഭ്യമായ പൊതുവിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമല്ല.'), ('V', 'wide', 'സ്വന്തമായി വികസിപ്പിച്ച കാര്യങ്ങൾ ഒഴിവാക്കപ്പെടും.')],
 'പൊതുവിവരങ്ങൾ എൻഡിഎയിലൂടെ\nസംരക്ഷിക്കാൻ സാധിക്കില്ല', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ഇന്റർനെറ്റിലോ പൊതു ഇടത്തിലോ ഉള്ള കാര്യങ്ങൾക്ക് എൻഡിഎ സംരക്ഷണം നൽകില്ല. എൻഡിഎയിൽ എക്സ്ക്ലൂഷൻസ് വ്യക്തമായി എഴുതേണ്ടതുണ്ട്. സ്വന്തമായി വികസിപ്പിച്ച വിവരങ്ങളും സംരക്ഷിക്കപ്പെടില്ല. ഇത് മുൻപ് ശ്രദ്ധിച്ചിട്ടുണ്ടോ?',
 cap_en='Information already public cannot be protected under an NDA. Always include explicit exclusions in your contract. Properly define what is truly confidential. Did you know this rule?',
 cap_mg='Public aaya karyangal NDA vazhi protect cheyyaan pattilla. Exclusions kararil venam. Ithu muthu sredhichittundo?')

duo('ndd076', 'employee_nda', 'B', 'home', 'ഒരു വശത്തേക്ക് മാത്രമുള്ള എൻഡിഎ\nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും', [('A', 'wide', 'അരുണേ, ജീവനക്കാർക്ക് ഒരേ തരത്തിലുള്ള എൻഡിഎ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, വൺ വേ എൻഡിഎയും മ്യൂച്വൽ എൻഡിഎയും ഒന്നാണോ?'), ('A', 'A', 'വിവരങ്ങൾ കൈമാറുന്ന രീതി അനുസരിച്ച് ടൈപ്പ് മാറ്റണം.'), ('V', 'wide', 'ആവശ്യത്തിന് അനുയോജ്യമായ എൻഡിഎ തിരഞ്ഞെടുക്കുക.')],
 'ശരിയായ എൻഡിഎ ടൈപ്പ്\nകൃത്യമായി തിരഞ്ഞെടുക്കൂ', topics.CTAS['nda'][0], theme='new',
 cap_ml='വൺ വേ എൻഡിഎ ഒരു വശത്തേക്ക് മാത്രം വിവരങ്ങൾ കൈമാറുമ്പോൾ ഉപയോഗിക്കുന്നു. ഇരുവശത്തും രഹസ്യ വിവരങ്ങൾ ഉണ്ടെങ്കിൽ മ്യൂച്വൽ എൻഡിഎ വേണം. സ്ഥാപനത്തിന്റെ സുരക്ഷ ഉറപ്പാക്കൂ. നിങ്ങളുടെ എൻഡിഎ ഏത് തരം ആണ്?',
 cap_en='One-way NDAs protect single-direction sharing, while mutual NDAs protect both parties. Choose the correct agreement for your business context. Which type does your business use?',
 cap_mg='One way NDA yum mutual NDA yum vyathyastham aanu. Correct type thiranjeducoo. Ningal ethu NDA aanu upayogikkunnathu?')
