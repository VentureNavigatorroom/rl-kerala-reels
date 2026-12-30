# dpr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dpd286', 'expansion', 'B', 'home', 'ബിസിനസ് വിപുലീകരണത്തിന് പുതിയ\nറിപ്പോർട്ട് വേണോ?', [('A', 'wide', 'അരുണേ, നിലവിലുള്ള ബിസിനസ് വലുതാക്കാൻ ലോൺ ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, പഴയ പ്രൊജക്ട് റിപ്പോർട്ട് മതിയോ?'), ('A', 'A', 'പുതിയ പ്ലാനും കണക്കുകളും ചേർത്തുള്ള റിപ്പോർട്ട് വേണം.'), ('V', 'wide', 'വളർച്ചയുടെ യഥാർത്ഥ കണക്കുകൾ വ്യക്തമാക്കണം.')],
 'വളർച്ചയുടെ കണക്കുകൾ\nവ്യക്തമായി നൽകുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='ബിസിനസ് വിപുലീകരണത്തിന് പുതിയ പ്രൊജക്ട് റിപ്പോർട്ട് എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Learn about project reports for business expansion. Share this with a friend expanding their business.',
 cap_mg='ബിസിനസ് വിപുലീകരണത്തിന് പുതിയ പ്രൊജക്ട് റിപ്പോർട്ട് വേണോ എന്ന് നോക്കാം. Send this to someone expanding their shop.')

duo('dpd287', 'working_capital', 'A', 'metro', 'കമ്മിങ് ക്യാപിറ്റലിന് CMA ഡാറ്റ\nഎന്തിന്?', [('A', 'wide', 'കിരണേ, വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് അപേക്ഷിക്കുമ്പോൾ ബാങ്ക് ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് ഈ സിഎംഎ ഡാറ്റ?'), ('A', 'A', 'സാമ്പത്തിക സ്ഥിതിയും പ്രൊജക്ഷനുകളും കാണിക്കുന്ന രേഖയാണിത്.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി കമ്മ്യൂണിക്കേറ്റ് ചെയ്യാൻ ഇത് സഹായിക്കും.')],
 'കണക്കുകൾ കൃത്യമായി\nബാങ്കിൽ നൽകുക', topics.CTAS['dpr'][1], theme='crm',
 cap_ml='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണുകൾക്ക് സിഎംഎ ഡാറ്റ എന്തിനാണ് എന്ന് അറിയാമോ? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand why CMA data is needed for working capital loans. Share this with a business owner.',
 cap_mg='വർക്കിംഗ് ക്യാപിറ്റൽ ലോണിന് CMA ഡാറ്റ എന്തിന് എന്ന് അറിയാം. Send this to a business friend.')

duo('dpd288', 'term_loan', 'B', 'classroom', 'പ്രൊജക്ട് റിപ്പോർട്ടിലെ സാധാരണ\nതെറ്റുകൾ', [('A', 'wide', 'ആദർശേ, ലോണിനായി നൽകിയ പ്രൊജക്ട് റിപ്പോർട്ട് ബാങ്ക് തിരിച്ചയച്ചു.'), ('V', 'V', 'നിമ്മീ, എവിടെയാണ് തെറ്റ് പറ്റിയത്?'), ('A', 'A', 'വില്പന കണക്കുകൾ അതിയായി കൂട്ടിയെഴുതുന്നത് പ്രശ്നമാണ്.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം റിപ്പോർട്ടിൽ ഉൾപ്പെടുത്തുക.')],
 'യഥാർത്ഥ കണക്കുകൾ\nമാത്രം നൽകുക', topics.CTAS['dpr'][1], theme='faq',
 cap_ml='പ്രൊജക്ട് റിപ്പോർട്ടിൽ വരുത്തുന്ന സാധാരണ തെറ്റുകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഈ വീഡിയോ മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Avoid common mistakes in project reports. Share this with someone who is preparing one.',
 cap_mg='പ്രൊജക്ട് റിപ്പോർട്ടിലെ സാധാരണ തെറ്റുകൾ ഒഴിവാക്കാം. Send this to a friend.')
