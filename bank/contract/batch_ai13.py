# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd085', 'client_deal', 'A', 'library', 'സേവന കരാറില്ലാതെ ക്ലയന്റിന് വർക്ക്\nചെയ്തു കൊടുത്താൽ?', [('A', 'wide', 'അനൂപേ, പണം തരാൻ വൈകിയാൽ ചോദിക്കാൻ ഒരു രേഖയും ഉണ്ടാകില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ചാറ്റിലെ സംസാരം മാത്രം കോടതിയിൽ പര്യാപ്തമാകില്ല.'), ('A', 'A', 'കരാർ ഉണ്ടെങ്കിൽ മാത്രമേ ജോലിയുടെ വ്യാപ്തി വ്യക്തമാകൂ.'), ('V', 'wide', 'ഒപ്പിട്ട രേഖയാണ് എപ്പോഴും ഏറ്റവും സുരക്ഷിതം.')],
 'രേഖകൾ ഇല്ലാതെ\nഡീൽ ഉറപ്പിക്കരുത്', topics.CTAS['contract'][1], theme='faq',
 cap_ml='ക്ലയന്റുകളുമായി കരാർ ഇല്ലാതെ ജോലി ചെയ്യുന്നത് വലിയ റിസ്കാണ്. എപ്പോഴും കൃത്യമായ കരാർ ഉണ്ടാക്കുക.',
 cap_en='Always have a signed service agreement with clients before starting work.',
 cap_mg='Clients-umayi agreement illathe work cheyyunnathu risk aanu.')

duo('kcd087', 'client_deal', 'B', 'gym', 'വാട്സാപ്പ് ചാറ്റിലെ ഡീൽ കോടതിയിൽ\nതെളിവാകുമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, മെസ്സേജുകളും ഇമെയിലുകളും ഡീൽ തെളിയിക്കാൻ സഹായിക്കും.'), ('V', 'V', 'റിയാ, എന്നാൽ ഒപ്പിട്ട ഒരു ഔദ്യോഗിക കരാറിനേക്കാൾ ബലം കുറവാണ്.'), ('A', 'A', 'ചാറ്റിലെ വാഗ്ദാനങ്ങൾ പലപ്പോഴും തർക്കങ്ങളിൽ തികയാതെ വരാം.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ കരാർ തന്നെയാണ് ഏറ്റവും നല്ലത്.')],
 'ചാറ്റ് തെളിവാണ്\nകരാർ ഉറപ്പാണ്', topics.CTAS['contract'][1], theme='new',
 cap_ml='മെസ്സേജുകൾ സഹായകരമാണെങ്കിലും ഒപ്പിട്ട കരാറിന്റെ അത്രയും സുരക്ഷിതമല്ല.',
 cap_en='Chats help prove a deal, but a signed written contract is far stronger.',
 cap_mg='Chats deal prove cheyyan sahayamakkum, pakshe signed contract aanu better.')

