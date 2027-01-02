# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd209', 'client_deal', 'A', 'office', 'കരാർ ഇല്ലാതെ വർക്ക് തുടങ്ങിയാൽ പണം\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, സംസാരിച്ചു ഉറപ്പിച്ചതല്ലേ എന്ന് കരുതി വർക്ക് ചെയ്യും.'), ('V', 'V', 'നേഹ, പിന്നെ പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ കരാർ ഇല്ലാെങ്കിൽ അത് വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'ഓരോ ഡീലിനും കൃത്യമായ കരാർ വേണം.')],
 'കരാർ ഇല്ലാതെ ഡീൽ വേണ്ട\nഎഴുതി ഉറപ്പിക്കുക', topics.CTAS['contract'][0], theme='crm',
 cap_ml='കരാർ ഇല്ലാതെ വർക്ക് ചെയ്യുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ കരാർ ഉണ്ടാകേണ്ടതിന്റെ പ്രാധാന്യം എന്താണ്? ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Why starting work without a written contract is risky for your business. Send this to a friend who needs to know.',
 cap_mg='കരാർ ഇല്ലാതെ വർക്ക് ചെയ്യുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.')
