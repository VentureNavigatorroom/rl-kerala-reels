# ud: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('yd060', 'manufacturer', 'A', 'office', 'ഉദ്യമ രജിസ്ട്രേഷൻ, സമയം മാത്രം?', [('A', 'wide', 'രാഹുലേ, ഞാൻ മൈക്രോ യൂണിറ്റ്, രജിസ്റ്റർ ചെയ്യാൻ സമയം പേടിയാണ്.'), ('V', 'V', 'നേഹ, എന്താണ് പ്രക്രിയ?'), ('A', 'A', 'ഉദ്യമ രജിസ്ട്രേഷൻ ഓൺലൈൻ, ആധാർ, പാൻ മാത്രം, പുതുക്കേണ്ടതില്ല.'), ('V', 'wide', 'വേഗം, സങ്കീർണ്ണമില്ല.')],
 'ഓൺലൈൻ, ആധാർ, പാൻ\nപുതുക്കാതെ, വിശദാംശം പുതുക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ഉദ്യമ രജിസ്ട്രേഷൻ സിമ്പിൾ പ്രക്രിയ. ആധാർ, പാൻ മാത്രം. നിങ്ങൾക്ക് രജിസ്റ്റർ ചെയ്യാൻ തയാറാണോ?',
 cap_en='Udyam registration is a simple process. Only Aadhaar and PAN required. Ready to register?',
 cap_mg='Udyam registration simple aanu. Aadhaar, PAN mathram. Register cheyyan ready aano?')

duo('yd061', 'trader_ud', 'A', 'rooftop', 'ട്രേഡറുകൾക്ക് 45‑ദിവസം സംരക്ഷണം?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ റീട്ടെയിൽ ട്രേഡർ, അടവുകൾ താമസിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, ഉദ്യമ രജിസ്ട്രേഷൻ സഹായിക്കുമോ?'), ('A', 'A', 'ട്രേഡറുകൾക്ക് 45‑ദിവസം സംരക്ഷണം ഇല്ല, പക്ഷേ മറ്റ് പ്രോത്സാഹനങ്ങൾ.'), ('V', 'wide', 'പണം ലഭിക്കാൻ മറ്റുള്ള മാർഗം തേടുക.')],
 'ട്രേഡറുകൾക്ക് സംരക്ഷണം ഇല്ല\nവിതരണം ഉറപ്പാക്കുക', topics.CTAS['ud'][0], theme='new',
 cap_ml='ട്രേഡറുകൾക്ക് 45‑ദിവസം സംരക്ഷണം ഇല്ല. പക്ഷേ ഉദ്യമ രജിസ്ട്രേഷൻ മറ്റ് ലാഭം നൽകും. നിങ്ങൾക്ക് എന്താണ് ആവശ്യം?',
 cap_en="Traders don't get 45‑day protection. However Udyam registration offers other benefits. What do you need?",
 cap_mg='Tradersinu 45 days protection illa. Pakshe Udyam registration benefits undu. Nee entha venam?')

duo('yd063', 'manufacturer', 'A', 'classroom', 'MSME വർഗ്ഗം, പുതിയ മാനദണ്ഡം?', [('A', 'wide', 'ആദർശേ, 2025 മുതൽ MSME വർഗ്ഗം വേർതിരിച്ചു.'), ('V', 'V', 'നിമ്മീ, എന്തു മാനദണ്ഡം?'), ('A', 'A', 'നിക്ഷേപവും ടേൺഓവറും, രണ്ട് പരിധി നിറവേൽപ്പിക്കുക.'), ('V', 'wide', 'രണ്ടും പാലിച്ചാൽ വർഗ്ഗം മാറ്റം.')],
 'നിക്ഷേപം + ടേൺഓവർ\nവർഗ്ഗം നിശ്ചയിക്കുന്നു', topics.CTAS['ud'][1], theme='new',
 cap_ml='2025 മുതൽ MSME വർഗ്ഗം നിക്ഷേപം, ടേൺഓവർ അടിസ്ഥാനത്തിൽ. നിങ്ങളുടെ യൂണിറ്റ് ഏത് വർഗ്ഗത്തിൽ?',
 cap_en='From 2025, MSME classification based on investment and turnover. Which class is your unit?',
 cap_mg='2025 ninnu MSME classification investment, turnover basis. Ninte unit evide?')
