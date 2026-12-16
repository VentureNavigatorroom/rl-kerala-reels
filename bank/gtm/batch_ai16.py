# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmt109', 'local_shop_gtm', 'B', 'office', '3 കാര്യം: ലോക്കൽ കട തുടങ്ങുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, കട തുറന്നാൽ മാത്രം ആളുകൾ വരില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ഗൂഗിൾ ബിസിനസ് പ്രൊഫൈൽ സെറ്റ് ചെയ്യൂ.'), ('V', 'wide', 'വായിച്ചറിഞ്ഞെത്തുന്ന കസ്റ്റമറെ നിലനിർത്തൂ.')],
 'കട ആളുകളിലേക്ക് എത്തിക്കൂ\nവിൽപ്പന ഉയർത്തൂ', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='പുതിയ കട തുടങ്ങുമ്പോൾ ലോക്കൽ വിപണിയിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ അറിയാമോ? ഗൂഗിൾ വഴി ആളുകൾക്ക് നിങ്ങളെ എളുപ്പത്തിൽ കണ്ടെത്താനാകണം.\n\nFIRSTSALE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Key steps to launch a local shop effectively with proper online visibility and customer reach.\n\nComment FIRSTSALE.',
 cap_mg='Puthiya kada thudangumbol local market-il shradhikkendiya karyangal. Google business profile setup cheyyuka.\n\nComment FIRSTSALE.')

duo('jmd112', 'd2c_launch', 'B', 'office', 'പിച്ച് ഡെക്കിൽ ഈ ഭാഗം ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപകർ കാണാൻ ആഗ്രഹിക്കുന്നതെന്താണ്?'), ('V', 'V', 'നേഹ, വെറും ആശയങ്ങൾ മാത്രം മതിയോ?'), ('A', 'A', 'ആദ്യ കസ്റ്റമറും ചാനലും വ്യക്തമാക്കൂ.'), ('V', 'wide', 'വിപണിയിലെ പദ്ധതി കൃത്യമായി എഴുതൂ.')],
 'ബിസിനസ്സ് സുഹൃത്തിന്\nഈ വിവരം അയച്ചു കൊടുക്കൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='പുതിയൊരു ബിസിനസ്സ് തുടങ്ങുമ്പോൾ പിച്ച് ഡെക്കിൽ ജി.ടി.എം. പ്ലാൻ ഉൾപ്പെടുത്തേണ്ടത് എങ്ങനെയെന്ന് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.\n\nബിസിനസ്സ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Every good pitch deck needs a clear market plan showing your target customer and channels. Send this reel to a friend who needs to see this.\n\nബിസിനസ്സ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_mg='Pitch deck-il market plan eppozhum clear aayiirikkanam. Ithu start cheyyunna oru frind-inu ayach kodukku.\n\nബിസിനസ്സ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.')

