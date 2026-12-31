# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd255', 'small_trader_acc', 'B', 'home', 'GSTR-1 ബിൽ\nതെറ്റിയോ?\n3B ഫയൽ ചെയ്യും മുൻപ്', [('A', 'wide', 'അരുണേ, ജി.എസ്.ടി സെയിൽസ് കണക്കുകൾ നൽകിയതിൽ തെറ്റ് വന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇനി 3B ഫയൽ ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'GSTR-1-ലെ വിവരങ്ങൾ ഇപ്പോൾ 3B-ലേക്ക് ലോക്ക് ചെയ്യപ്പെടും.'), ('V', 'wide', 'തെറ്റ് വന്നാൽ ആദ്യം GSTR-1A വഴി തിരുത്തുക.')],
 'GSTR-1 തെറ്റിയാൽ\n3B-ക്ക് മുൻപ് തിരുത്തുക', topics.CTAS['acc'][1], theme='new',
 cap_ml='GSTR-1 ലെ സെയിൽസ് കണക്കുകൾ 3B യിലേക്ക് ലോക്ക് ചെയ്യപ്പെടും. തെറ്റുകൾ ഉണ്ടെങ്കിൽ GSTR-1A വഴി തിരുത്തേണ്ടതാണ്.',
 cap_en='Sales figures in GSTR-3B come locked from GSTR-1, so errors must be fixed in GSTR-1A first.',
 cap_mg='GSTR-1 THETTIYAL 3B-KKU MUNPU THIRUTHUKA. IDHU BUSINESS CHEYYUM FRIENDS KKKU SEND CHEYYOO.')

duo('acd257', 'notice_holder', 'A', 'classroom', 'എല്ലാ ബില്ലുകളും\nഅക്കൗണ്ടിൽ\nചേർക്കുന്നുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ചെറിയ ചെലവുകളുടെ ബില്ലുകൾ സൂക്ഷിക്കാറില്ലേ?'), ('V', 'V', 'നിമ്മീ, ഇത് പിന്നീട് വലിയ പ്രശ്നമാകുമോ?'), ('A', 'A', 'വരുന്ന ഓരോ വരവും ചെലവും കണക്കുകളിൽ ഉൾപ്പെടുത്തണം.'), ('V', 'wide', 'കൃത്യമായ ബുക്ക് കീപ്പിംഗ് ബിസിനസിന് സുരക്ഷിതത്വമാണ്.')],
 'ഓരോ ബില്ലും\nകണക്കിൽ വേണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='വരുന്നതും പോകുന്നതുമായ എല്ലാ ബില്ലുകളും അക്കൗണ്ടിൽ സൂക്ഷിക്കുക. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Every single receipt and expense must be recorded properly in business accounts to stay compliant.',
 cap_mg='ELLA BILLUM ACCOUNTIL CHERKKUKA. IDHU BUSINESS CHEYYUNNA FRUITS KKKU SEND CHEYYOO.')

