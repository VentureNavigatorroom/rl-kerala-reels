# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd047', 'client_deal', 'B', 'office', 'വാട്സാപ്പിൽ ക്ലയന്റ് ഡീൽ ഉറപ്പിച്ചു.', [('A', 'wide', 'രാഹുലേ, വാട്സാപ്പിൽ ക്ലയന്റ് ഡീൽ ഉറപ്പിച്ചു.'), ('V', 'V', 'നേഹ, പിന്നെ എന്തിനാണ് ഈ കരാർ?'), ('A', 'A', 'ചാറ്റിലെ വാക്കുകൾക്ക് നിയമപരമായ ഉറപ്പ് കുറവാണ്.'), ('V', 'wide', 'ഒപ്പിട്ട കരാറാണ് തർക്കങ്ങളിൽ ഏറ്റവും ശക്തമായ തെളിവ്.')],
 'കരാർ ഇല്ലാതെ\nതുടങ്ങരുത്', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പ് ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചാലും എഴുതി ഒപ്പിട്ട കരാർ വളരെ അത്യാവശ്യമാണ്. തർക്കങ്ങൾ വരുമ്പോൾ ഇത് വലിയ തുണയാകും. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Even if a deal is confirmed on chat, a written contract is essential. It helps resolve disputes safely. Send this reel to someone who needs to see it.',
 cap_mg='WhatsApp chat-il deal ഉറപ്പിച്ചാലും written contract വളരെ അത്യാവശ്യമാണ്. Send this reel to a friend starting a business.')

duo('kcd049', 'unpaid_dues', 'B', 'rooftop', 'ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചു.', [('A', 'wide', 'ശ്യാമേ, ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചു.'), ('V', 'V', 'ആര്യേ, പണം തരാതെ ക്ലയന്റ് മുങ്ങിയോ?'), ('A', 'A', 'ഫോൺ ചാറ്റുകൾ കോടതിയിൽ തെളിവായി എടുക്കാം.'), ('V', 'wide', 'എന്നാൽ ഒപ്പിട്ട കരാർ ഉള്ളതുപോലെ കാര്യങ്ങൾ വേഗത്തിൽ നടക്കില്ല.')],
 'എഴുതി ഒപ്പിട്ട\nകരാർ സുരക്ഷിതം', topics.CTAS['contract'][0], theme='new',
 cap_ml='ചാറ്റിലെ വിവരങ്ങൾ തെളിവായി ഉപയോഗിക്കാമെങ്കിലും ഒപ്പിട്ട കരാറുള്ളതാണ് എപ്പോഴും കൂടുതൽ സുരക്ഷിതം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Chat records can act as proof, but a signed contract is always safer. Send this reel to someone who needs to see it.',
 cap_mg='Chat details proof aayi use cheyyamengilum signed contract aanu safety. Send this reel to a friend starting a business.')

duo('kcd050', 'freelance_service', 'B', 'metro', 'കൂടുതൽ ജോലി ചെയ്യിച്ചു.', [('A', 'wide', 'കിരണേ, കൂടുതൽ ജോലി ചെയ്യിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, അധിക പണം തന്നില്ലേ?'), ('A', 'A', 'സ്കോപ്പ് ഓഫ് വർക്ക് കരാറിൽ വ്യക്തമായി എഴുതിയിട്ടില്ലെങ്കിൽ ഇത് സംഭവിക്കും.'), ('V', 'wide', 'എത്ര ജോലി ചെയ്യണം എന്ന് ആദ്യം തന്നെ കരാറിൽ പറയുക.')],
 'സ്കോപ്പ് വ്യക്തമായി\nഎഴുതുക', topics.CTAS['contract'][1], theme='crm',
 cap_ml='ഫ്രീലാൻസ് ജോലികളിൽ സ്കോപ്പ് വ്യക്തമായി എഴുതിയില്ലെങ്കിൽ അധിക ജോലിക്ക് പണം കിട്ടാതെ വരാം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='In freelance work, unwritten scope can lead to unpaid extra work. Send this reel to a friend who does freelance work.',
 cap_mg='Freelance work-il scope clear allengil extra work-ku payment kittilla. Send this reel to your freelance friends.')

duo('kcd051', 'staff_contract', 'B', 'home', 'സ്റ്റാഫ് പെട്ടെന്ന് പിരിഞ്ഞുപോയി.', [('A', 'wide', 'അരുണേ, സ്റ്റാഫ് പെട്ടെന്ന് പിരിഞ്ഞുപോയി.'), ('V', 'V', 'സ്നേഹേ, ബിസിനസ് രഹസ്യങ്ങൾ പുറത്തായാൽ?'), ('A', 'A', 'കൺസൾട്ടന്റ് അല്ലെങ്കിൽ എംപ്ലോയ്മെന്റ് കരാറിൽ രഹസ്യസ്വഭാവം ഉറപ്പാക്കുന്ന ക്ലോസുകൾ വേണം.'), ('V', 'wide', 'ആരാണ് വർക്കിന്റെ ഉടമ എന്നും കരാറിൽ എഴുതി വെക്കണം.')],
 'രഹസ്യസ്വഭാവം\nഉറപ്പാക്കുക', topics.CTAS['contract'][1], theme='faq',
 cap_ml='ജീവനക്കാരുമായുള്ള കരാറിൽ കമ്പനി രഹസ്യങ്ങളും വർക്കിന്റെ ഉടമസ്ഥതയും വ്യക്തമായി പറയണം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Employee contracts must clearly state confidentiality and IP ownership. Send this reel to a friend running a business.',
 cap_mg='Staff contract-il confidentiality and IP ownership clear aayirikkanam. Send this reel to a friend running a business.')

duo('kcd053', 'vendor_deal', 'B', 'office', 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ', [('A', 'wide', 'രാഹുലേ, സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ'), ('V', 'V', 'നേഹ, കോടതിയിൽ തെളിവായി എടുക്കുമോ?'), ('A', 'A', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് മുദ്രപ്പത്രം ഇല്ലാത്ത കരാറുകൾ തടസ്സപ്പെടാം.'), ('V', 'wide', 'കുറവുളള ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ മാത്രമേ അവ തെളിവായി സ്വീകരിക്കൂ.')],
 'സ്റ്റാമ്പ് ഡ്യൂട്ടി\nശ്രദ്ധിക്കുക', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ തടസ്സങ്ങൾ ഉണ്ടായേക്കാം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Unstamped agreements may face legal hurdles as evidence in court. Send this reel to a friend starting a business.',
 cap_mg='Unstamped agreements court-il evidence aayi edukkan thadassam varam. Send this reel to a friend starting a business.')

