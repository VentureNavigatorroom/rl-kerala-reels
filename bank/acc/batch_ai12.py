# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd062', 'notice_holder', 'B', 'home', 'ജി.എസ്.ടി ജി.എസ്.ടി-ആർ-വൺ ലോക്ക് ആയോ?', [('A', 'wide', 'അരുണേ, ജി.എസ്.ടി-ആർ-ത്രീ-ബി ഫയൽ ചെയ്യാൻ നോക്കുമ്പോൾ ലോക്ക് ആയി.'), ('V', 'V', 'സ്നേഹേ, ജി.എസ്.ടി-ആർ-വൺ സെയിൽസ് ഫിഗർ ലോക്ക് ആയതാണ്.'), ('A', 'A', 'ജി.എസ്.ടി-ആർ-വൺ-എ വഴി ഇത് തിരുത്താൻ പറ്റും.'), ('V', 'wide', 'ത്രീ-ബി ഫയൽ ചെയ്യും മുൻപ് ജി.എസ്.ടി-ആർ-വൺ ഉറപ്പാക്കുക.')],
 'തെറ്റുകൾ തിരുത്താൻ\nജി.എസ്.ടി-ആർ-വൺ-എ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി-ആർ-ത്രീ-ബി ഫയൽ ചെയ്യുമ്പോൾ സെയിൽസ് ലോക്ക് ആകുന്നത് എങ്ങനെ ശരിയാക്കാം? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് അയച്ചു നൽകൂ.',
 cap_en='How to fix locked sales in GSTR-3B? Send this to friends who run a business.',
 cap_mg='GST 3B file cheyyumbol sales lock aakunnathu engane shariyakam? ithu business cheyyunna friendsinu ayachu kodukku.')

duo('act063', 'freelancer_itr', 'A', 'library', '3 കാര്യം: ഐ.ടി.ആർ വൈകിയാൽ പിഴ', [('A', 'wide', 'അനൂപേ, ഐ.ടി.ആർ വൈകിയാൽ പിഴ അടക്കേണ്ടി വരുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അഞ്ച് ലക്ഷത്തിന് താഴെയാണെങ്കിൽ ആയിരം രൂപ വരും.'), ('A', 'A', 'മറ്റുള്ളവർക്ക് അഞ്ച് ആയിരം രൂപ വരെയാകാം.'), ('V', 'wide', 'സമയത്തുതന്നെ ഇൻകം ടാക്സ് റിട്ടേൺ ഫയൽ ചെയ്യുക.')],
 'വൈകിയാൽ വരും\nവലിയ ലേറ്റ് ഫീ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഇൻകം ടാക്സ് റിട്ടേൺ വൈകിയാൽ എന്ത് പിഴ വരും? ഈ വിവരം ടാക്സ് ഫയൽ ചെയ്യാനുള്ള സുഹൃത്തുക്കൾക്ക് അയച്ചു നൽകൂ.',
 cap_en='What is the late fee for delayed ITR? Send this to friends who need to file taxes.',
 cap_mg='ITR vaikiyal enthu piza varum? ithu tax file cheyyulla friendsinu ayachu kodukku.')

desk('ack006', 'nil_filer', 'A', 'സെയിൽസ് ഇല്ലെങ്കിലും\nജി.എസ്.ടി റിട്ടേൺ?', [('W', 'wide', 'സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ കൊടുക്കണോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. പക്ഷേ നീതു അത് മുടക്കാറില്ല.'), ('W', 'close', 'വിൽപന ഇല്ലാത്തപ്പോൾ എന്തിനാണ് ഫയൽ ചെയ്യുന്നത്?'), ('K', 'panel:docs', 'സെയിൽസ് ഇല്ലെങ്കിലും പ്രതിമാസ ജി.എസ്.ടി റിട്ടേണുകൾ വേണം.'), ('K', 'panel:calendar', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('W', 'think:warning', 'അപ്പോൾ എല്ലാ മാസവും ഇത് നിർബന്ധമാണോ?'), ('K', 'panel:tick', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിച്ചാൽ പണി എളുപ്പമാകും.'), ('K', 'panel:office', 'വ്യക്തിഗത പരിശോധനയ്ക്ക് ശേഷം നിയമങ്ങൾ പാലിക്കുക.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും!'), ('K', 'react:laugh', 'സാരമില്ല, നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കാം.'), ('W', 'close', 'ശരി, ഇനി മുതൽ മുടങ്ങാതെ നോക്കാം.')],
 'ജി.എസ്.ടി റിട്ടേൺ\nമുടങ്ങാതെ നൽകാം', topics.CTAS['acc'][0], example='നീതു', theme='faq', opener='notice',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും. കൃത്യമായ compliance വിവരങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='GST returns are mandatory even with zero sales. The portal blocks returns after three years. Keep track of timely compliance.',
 cap_mg='സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നിർബന്ധമാണ്.')

desk('ack007', 'small_trader_acc', 'A', 'GST റിട്ടേൺ മൂന്ന് വർഷം\nവൈകിയാൽ ബ്ലോക്കാകുമോ?', [('W', 'wide', 'സത്യം പറ, GST റിട്ടേൺ വൈകിയാൽ പോർട്ടൽ ബ്ലോക്കാകുമോ?'), ('K', 'react:mouth', 'അതെ. പക്ഷേ ധന്യ എല്ലാ മാസവും കൃത്യമായി ഫയൽ ചെയ്യാറുണ്ട്.'), ('W', 'close', 'വിൽപന ഇല്ലെങ്കിലും ഈ റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('K', 'panel:docs', 'തീർച്ചയായും, വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകണം.'), ('K', 'panel:clock', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ പഴയ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('W', 'think:laptop', 'GSTR-1 ലെ വിവരങ്ങൾ ലോക്ക് ആകുമെന്ന് കേട്ടല്ലോ?'), ('K', 'panel:shield', 'അതെ, സെയിൽസ് വിവരങ്ങൾ 3B ഫയൽ ചെയ്യുമ്പോൾ ലോക്ക് ആകും.'), ('K', 'panel:office', 'തെറ്റുകൾ ഉണ്ടെങ്കിൽ GSTR-1A വഴി തിരുത്താൻ സാധിക്കും.'), ('W', 'gag:shake', 'എല്ലാം കൃത്യമായി നോക്കിയില്ലെങ്കിൽ പണി കിട്ടുമല്ലോ!'), ('K', 'react:laugh', 'കൃത്യസമയത്ത് കാര്യങ്ങൾ ചെയ്താൽ നിനക്ക് പേടിക്കേണ്ടതില്ല.'), ('W', 'close', 'ഇന്നുതന്നെ എല്ലാ കണക്കുകളും ഒന്നുകൂടി പരിശോധിക്കാം.')],
 'കണക്കുകൾ കൃത്യമാക്കാം\nപിഴകൾ ഒഴിവാക്കാം', topics.CTAS['acc'][1], example='ധന്യ', theme='new', opener='notice',
 cap_ml='GST റിട്ടേണുകൾ കൃത്യസമയത്ത് ഫയൽ ചെയ്യേണ്ടതുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും. വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യാൻ മറക്കരുത്.',
 cap_en='GST returns must be filed on time. The portal blocks filing after three years from the due date. Nil returns are mandatory even if there are no sales.',
 cap_mg='റിട്ടേണുകൾ കൃത്യമായി നൽകുന്നത് പിഴകൾ ഒഴിവാക്കും. നിങ്ങളുടെ GST ഫയലിംഗ് കൃത്യമാണോ?')

