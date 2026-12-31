# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd140', 'client_deal', 'A', 'office', 'വാട്സാപ്പിൽ ക്ലയന്റ് ഡീൽ ഉറപ്പിച്ചു,\nപണം കിട്ടാൻ വൈകുന്നു?', [('A', 'wide', 'രാഹുലേ, ഡീൽ ചാറ്റിൽ ഒക്കെ ശരിയായി.'), ('V', 'V', 'നേഹ, പക്ഷേ പണം തരുമ്പോൾ തർക്കമായി.'), ('A', 'A', 'ചാറ്റ് തെളിവാണ്, എങ്കിലും കരാർ വേണം.'), ('V', 'wide', 'എഴുതി ഒപ്പിട്ട കരാറാണ് ഏറ്റവും സുരക്ഷിതം.')],
 'വാക്കുമാത്രം പോരാ,\nകരാർ വേണം.', topics.CTAS['contract'][0], theme='faq',
 cap_ml='വാട്സാപ്പിൽ ഡീൽ പറഞ്ഞാൽ മാത്രം പോരാ. കൃത്യമായ കരാർ ഉണ്ടാകുന്നത് പണമിടപാടുകളിൽ സുരക്ഷിതത്വം തരും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Chat proofs are good, but written contracts are stronger for client deals. Drop your questions below.',
 cap_mg='Chat proofs nallaathaanu, pakshe written contract aanu safety. Ningalude doubts comment cheyyoo.')

desk('kck004', 'client_deal', 'A', 'കരാർ ഇല്ലാതെ\nവർക്ക് സ്റ്റോപ്പ് ചെയ്യണോ?', [('W', 'wide', 'കരാർ ഇല്ലാതെ ക്ലയന്റ് അഡ്വാൻസ് തന്നില്ലെങ്കിൽ വർക്ക് സ്റ്റോപ്പ് ചെയ്യണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ കരാറിലെ വ്യവസ്ഥകൾ റിയ കൃത്യമായി നോക്കണം.'), ('W', 'close', 'ചാറ്റിൽ പറഞ്ഞിട്ടല്ലേ ഉള്ളൂ, അത് തെളിവിന് മതിയോ?'), ('K', 'panel:docs', 'എഴുതി തയ്യാറാക്കിയ കരാർ ആണ് എപ്പോഴും സുരക്ഷിതം.'), ('K', 'panel:tick', 'സ്കോപ്പ് ഓഫ് വർക്ക്, പേയ്മെന്റ് ടേംസ് വ്യക്തമായിരിക്കണം.'), ('W', 'think:laptop', 'ഫോണിലെ മെസ്സേജുകൾ തെളിവായി എടുക്കാൻ നമുക്ക് പറ്റുമോ?'), ('K', 'panel:phone', 'മെസ്സേജുകൾ സഹായിക്കും, പക്ഷേ ഒപ്പിട്ട കരാർ ശക്തമാണ്.'), ('K', 'panel:shield', 'തർക്കങ്ങൾ വരുമ്പോൾ ഇത് ഒരു വലിയ സംരക്ഷണം തരും.'), ('W', 'gag:papers', 'ഞാൻ ഉടനെ എല്ലാ ഡീൽസും പേപ്പറിൽ ആക്കാം!'), ('K', 'react:laugh', 'അതാണ് ബിസിനസിന് ഏറ്റവും നല്ല വഴി.'), ('W', 'close', 'ഇനി മുതൽ കൃത്യമായി കരാർ ഉണ്ടാക്കാം.')],
 'കൃത്യമായ കരാർ,\nബിസിനസിന് സുരക്ഷിതം.', topics.CTAS['contract'][0], example='റിയ', theme='faq', opener='phone',
 cap_ml='ക്ലയന്റ് ഡീലുകൾ ഒപ്പിട്ട കരാറിലൂടെ ഉറപ്പാക്കുക. അഡ്വാൻസ് തുകയോ വർക്ക് സ്കോപ്പോ തെറ്റിദ്ധാരണകൾ ഒഴിവാക്കാൻ എഴുതി വെക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Ensure client deals are backed by written agreements to avoid disputes. What are your contract doubts?',
 cap_mg='ക്ലയന്റ് ഡീലുകൾ കൃത്യമായ കരാറിലൂടെ മുന്നോട്ട് കൊണ്ടുപോകൂ.')

