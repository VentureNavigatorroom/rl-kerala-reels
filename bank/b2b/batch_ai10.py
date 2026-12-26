# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd073', 'first_b2b_client', 'A', 'office', 'ആദ്യ B2B ഓർഡർ കിട്ടി', [('A', 'wide', 'രാഹുലേ, ആദ്യ B2B ഓർഡർ കിട്ടി, വലിയ കമ്പനിയാണ്.'), ('V', 'V', 'നേഹ, കരാർ ഒപ്പിടേണ്ടേ, അതോ വാട്ട്സാപ്പ് മതിയോ?'), ('A', 'A', 'വാട്ട്സാപ്പ് മാത്രം പോരാ, രേഖാമൂലം കരാർ വേണം.'), ('V', 'wide', 'കൃത്യമായ സ്കോപ്പും ഡെലിവറി തീയതിയും എഴുതി വെക്കൂ.')],
 'വ്യക്തമായ കരാർ,\nതർക്കങ്ങൾ ഒഴിവാക്കും.', topics.CTAS['b2b'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് ഡീൽ ചെയ്യുമ്പോൾ എഴുതി തയ്യാറാക്കിയ കരാർ വളരെ പ്രധാനമാണ്. വാട്ട്സാപ്പ് സന്ദേശങ്ങൾ മാത്രം പോരാ.',
 cap_en='Getting your first B2B order is exciting, but always have a written contract covering scope and delivery dates.',
 cap_mg='Puthiya B2B deal cheyyumbol written contract romba mukhyamanu. WhatsApp messages mathram pora.')

duo('bzd074', 'supplier_deal', 'B', 'library', 'സപ്ലയർക്ക് പണം നൽകാൻ വൈകിയോ?', [('A', 'wide', 'അനൂപേ, ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള സപ്ലയർക്ക് പണം നൽകണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എത്ര ദിവസത്തിനുള്ളിൽ നൽകണം എന്ന് അറിയാമോ?'), ('A', 'A', 'പരമാവധി നാല്\u200dപത്തിയഞ്ച് ദിവസത്തിനുള്ളിൽ നൽകണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ നിയമപ്രകാരം പലിശ നൽകേണ്ടി വരും.')],
 'കൃത്യസമയത്ത് പണം നൽകുക,\nനിയമക്കുരുക്കുകൾ ഒഴിവാക്കാം.', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള ചെറിയ സപ്ലയർമാർക്ക് കരാർ അനുസരിച്ചോ പരമാവധി നാല്\u200dപത്തിയഞ്ച് ദിവസത്തിനുള്ളിലോ പണം നൽകിയിരിക്കണം.',
 cap_en='MSME suppliers registered under Udyam must be paid within the agreed time, not exceeding 45 days.',
 cap_mg='Udyam registered suppliers-ku payment 45 days-kullil kodukkanam ennund.')
