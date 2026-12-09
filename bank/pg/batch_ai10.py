# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('pgd062', 'app_founder_pg', 'B', 'rooftop', 'ബാങ്ക് അക്കൗണ്ട് പേരും\nരജിസ്ട്രേഷൻ പേരും വ്യത്യാസമാണോ?\nഗേറ്റ്\u200cവേ തടയും.', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ആപ്പ് പേരും ബാങ്ക് പേരും മാറിപ്പോയി.'), ('V', 'V', 'ആര്യേ, അത് വലിയൊരു പ്രശ്നമായി മാറുമോ?'), ('A', 'A', 'പാനും ബാങ്കും രജിസ്ട്രേഷനും ഒരേ പേരിൽ വേണം.'), ('V', 'wide', 'പേരിൽ വ്യത്യാസം വന്നാൽ അക്കൗണ്ട് വൈകും.')],
 'പേരുകളിലെ ചെറിയ വ്യത്യാസം\nപോലും അക്കൗണ്ട് വൈകിപ്പിക്കാം.', topics.CTAS['pg'][0], theme='new',
 cap_ml='ഗേറ്റ്\u200cവേ കെവൈസി സമയത്ത് പേര് ഒരേപോലെ ആയിരിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. ഈ വിവരം ആവശ്യമുണ്ടെങ്കിൽ ഗേറ്റ്\u200cവേ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check why name consistency across PAN, bank, and registration is crucial for gateway KYC. Comment GATEWAY if you need this.',
 cap_mg='ഗേറ്റ്\u200cവേ കെവൈസി സമയത്ത് പേര് ഒരേപോലെ ആയിരിക്കേണ്ടത് എങ്ങനെയെന്ന് നോക്കൂ. ഗേറ്റ്\u200cവേ എന്ന് കമന്റ് ചെയ്യൂ.')

duo('pgd063', 'online_seller_pg', 'B', 'home', 'സ്വന്തം പേരിൽ ബാങ്ക് അക്കൗണ്ട്,\nപക്ഷെ കട രജിസ്ട്രേഷൻ വേറെ.', [('A', 'wide', 'അരുണേ, ഞാൻ വ്യക്തിഗത അക്കൗണ്ടാണ് നൽകിയത്.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തുകൊണ്ട് അത് എടുത്തുമാറ്റി?'), ('A', 'A', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ് പേരിൽ വേണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ അക്കൗണ്ട് ആക്ടിവേഷൻ നടക്കില്ല.')],
 'ബിസിനസ് അക്കൗണ്ട് തന്നെ\nസെറ്റിൽമെന്റിനായി ഉപയോഗിക്കുക.', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ് പേരിൽ തന്നെ ആയിരിക്കേണ്ടത് എങ്ങനെയെന്ന് കാണൂ. ഗേറ്റ്\u200cവേ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='See why the settlement account must be in the business name for gateway activation. Comment GATEWAY.',
 cap_mg='ഗേറ്റ്\u200cവേ സെറ്റിൽമെന്റ് അക്കൗണ്ട് ബിസിനസ് പേരിൽ തന്നെ ആയിരിക്കേണ്ടത് എങ്ങനെയെന്ന് കാണൂ. ഗേറ്റ്\u200cവേ എന്ന് കമന്റ് ചെയ്യൂ.')

