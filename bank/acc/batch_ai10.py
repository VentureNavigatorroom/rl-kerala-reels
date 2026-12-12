# acc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd052', 'nil_filer', 'A', 'office', 'വിൽപന ഇല്ല, GST റിട്ടേൺ?', [('A', 'wide', 'രാഹുലേ, വിൽപന ഇല്ല, പക്ഷേ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'നേഹ, അത് നിൽ റിട്ടേൺ എന്ന് പറ\u200dയുന്നോ?'), ('A', 'A', 'അതെ, സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'പോരാ, നിൽ റിട്ടേൺ നിങ്ങളുടെ നിയമാനുസൃത സ്ഥിതിയാണ്.')],
 'നിലവാരം നിലനിർത്താൻ,\nഫയൽ ചെയ്യൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='GST റിട്ടേൺ നിൽ മാസങ്ങളിലുമുണ്ട്. സെയിൽസ് ഇല്ലെങ്കിലും ഇത് നിർബന്ധിതമാണ്. നിങ്ങൾക്ക് ഇത് അറിയാമോ?',
 cap_en="GST nil returns are required each month. Even without sales it's mandatory. Did you know this?",
 cap_mg='GST nil returns monthly aayi venam. Sales illaayalum mandatory aanu. Ninge ariyamo?')

duo('acd053', 'freelancer_itr', 'A', 'rooftop', 'ITR വൈകിയാൽ എന്ത്?', [('A', 'wide', 'ശ്യാമേ, ITR സമയം കവിഞ്ഞു, പേനയിൽ ഭയമുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഇത് പിഴ വരുമോ?'), ('A', 'A', 'വൈകിയാൽ ലേറ്റ് പിഴ ബാധകം, അതിനാൽ വേഗം ഫയൽ ചെയ്യുക.'), ('V', 'wide', 'വേഗം ഫയൽ, പിഴ ഒഴിവാക്കൂ.')],
 'പിഴ ഇല്ല, മനശാന്തി\nഫയൽ സമയത്ത്', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ITR വൈകിയാൽ പിഴ വരാം. സമയത്ത് ഫയൽ ചെയ്യാൻ ശ്രമിക്കൂ. നിങ്ങൾ ഇതിനകം ഫയൽ ചെയ്തോ?',
 cap_en='If ITR is delayed, penalties apply. Try to file on time. Have you already filed?',
 cap_mg='ITR delay aayal penalty varum. Time il file cheyyan try cheyyu. Ninge already file cheytho?')

duo('acd054', 'small_trader_acc', 'B', 'beach', 'GST നിരക്ക് 22 സെപ്റ്റം മാറ്റം', [('A', 'wide', 'നിഖിലേ, പുതിയ GST നിരക്ക് 22 സെപ്റ്റം മുതൽ മാറി.'), ('V', 'V', 'ദിവ്യേ, എന്ത് മാറ്റം?'), ('A', 'A', '5% , 18% , 40% എന്നിങ്ങനെ മൂന്ന് നിരക്കുകൾ.'), ('V', 'wide', 'നിങ്ങളുടെ ബില്ലുകളിൽ ശരിയായ നിരക്ക് ഉപയോഗിക്കുക.')],
 'നിശ്ചയമായി പരിശോധിക്കുക\nപിശക് ഒഴിവാക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='22 സെപ്റ്റം മുതൽ GST നിരക്കുകൾ മാറി. നിങ്ങളുടെ ബില്ലുകൾ പരിശോധിക്കുക. പുതിയ നിരക്ക് നിങ്ങൾക്ക് അറിയാമോ?',
 cap_en='GST rates changed from 22 Sep. Check your invoices. Do you know the new rates?',
 cap_mg='22 Sep ninn GST rates maari. Invoice check cheyyu. New rates ninge ariyamo?')

duo('acd055', 'notice_holder', 'B', 'home', 'റിട്ടേൺ നോട്ടീസ് ലഭിച്ചു?', [('A', 'wide', 'അരുണേ, റിട്ടേൺ നോട്ടീസ് കിട്ടി, എന്ത് ചെയ്യണം?'), ('V', 'V', 'സ്നേഹേ, പോർട്ടൽ ബ്ലോക്ക് ആകുമോ?'), ('A', 'A', '3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക്, അതിനാൽ ഉടൻ ഫയൽ ചെയ്യുക.'), ('V', 'wide', 'നോട്ടീസ് മറക്കരുത്, സമയത്ത് പരിഹരിക്കുക.')],
 'ബ്ലോക്ക് ഒഴിവാക്കൂ\nഫയൽ ചെയ്യൂ', topics.CTAS['acc'][0], theme='crm',
 cap_ml='റിട്ടേൺ നോട്ടീസ് ലഭിച്ചു? 3 വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക്. ഇപ്പോൾ തന്നെ ഫയൽ ചെയ്യൂ. ആരെയെങ്കിലും അറിയോ?',
 cap_en='Got a return notice? After 3 years the portal blocks. File now. Do you know someone?',
 cap_mg='Return notice kitti? 3 years kazhin portal block. Ippol file cheyyu. Yaarum ariyumo?')

duo('acd056', 'nil_filer', 'B', 'classroom', 'GSTR-1, 3B ബന്ധം?', [('A', 'wide', 'ആദർശേ, GSTR-1 ൽ സെയിൽസ് മാറ്റം, 3B ഫയലിൽ ലോക്ക്?'), ('V', 'V', 'നിമ്മീ, അത് എങ്ങനെ?'), ('A', 'A', 'GSTR-1Aയിൽ തിരുത്തി, 3B ലോക്ക് ഒഴിവാക്കാം.'), ('V', 'wide', 'മുമ്പേ തിരുത്തി, പ്രശ്നം തീർത്ത്.')],
 'തിരുത്തൽ പ്രധാനമാണ്\nപിഴവില്ലാതെ', topics.CTAS['acc'][1], theme='new',
 cap_ml='GSTR-1, 3B ബന്ധം അറിയാമോ? GSTR-1Aയിൽ തിരുത്തി ലോക്ക് ഒഴിവാക്കാം. ഇതു ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Do you know the GSTR-1 and 3B connection? Correct in GSTR-1A to avoid lock. Have you done it?',
 cap_mg='GSTR-1, 3B relation ariyamo? GSTR-1A il correct cheythal lock avoid. Ninge cheythundo?')
