# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd078', 'service_pro_pg', 'A', 'home', 'വീഡിയോ കെവൈസി വന്നത് എന്തിനാണ്?', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഗേറ്റ്വേ അപേക്ഷയ്ക്ക് വീഡിയോ കോൾ വന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് എന്തിനാണ് ചെയ്യുന്നത് എന്ന് അറിയാമോ?'), ('A', 'A', 'സി കെവൈസി വിവരങ്ങൾ ഇല്ലാത്തപ്പോഴാണ് വീഡിയോ കോൾ.'), ('V', 'wide', 'നേരിൽ വിവരങ്ങൾ ഉറപ്പാക്കാനാണ് ഈ പരിശോധന.')],
 'വീഡിയോ കെവൈസിക്ക്\nരേഖകൾ തയ്യാറാക്കുക', topics.CTAS['pg'][0], theme='faq',
 cap_ml='മുൻപുള്ള സി കെവൈസി വിവരങ്ങൾ ലഭ്യമല്ലാതിരിക്കുമ്പോഴാണ് പേയ്മെന്റ് ഗേറ്റ്വേകൾ വീഡിയോ കെവൈസി നടത്തുന്നത്.\n\nഈ വിവരം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Video KYC is requested by payment gateways when existing CKYC records are not found.\n\nSend this to a friend starting a business.',
 cap_mg='Video KYC varunnathu CKYC records illathirikkumbol an. Idhukku records ready akku.\n\nSend this to a friend starting a business.')
