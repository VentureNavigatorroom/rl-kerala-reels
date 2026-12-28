# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd226', 'family_money', 'A', 'home', 'ബന്ധുക്കളിൽ നിന്ന് പണം\nവാങ്ങുമ്പോൾ എന്ത് വേണം?', [('A', 'wide', 'അരുണേ, വീട്ടുകാരുടെയും സുഹൃത്തുക്കളുടെയും കയ്യിൽ നിന്ന് പണം വാങ്ങി ബിസിനസ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് ഏതെങ്കിലും പേപ്പറുകൾ ഒപ്പിടേണ്ടതുണ്ടോ?'), ('A', 'A', 'തീർച്ചയായും, ഫ്രണ്ട്സ് ആൻഡ് ഫാമിലി പണമായാലും ഷെയറും കരാറും വേണം.'), ('V', 'wide', 'എല്ലാ നിക്ഷേപങ്ങൾക്കും നിയമപരമായ രേഖകൾ ഉണ്ടാകണം.')],
 'ബന്ധുക്കളുടെ പണവും\nകരാറിലൂടെ നൽകുക', topics.CTAS['inv'][1], theme='faq',
 cap_ml='സുഹൃത്തുക്കളിൽ നിന്നും ബന്ധുക്കളിൽ നിന്നും പണം വാങ്ങുമ്പോൾ സാധാരണ നിക്ഷേപങ്ങൾ പോലെ തന്നെ കരാറും ഷെയറുകളും നൽകണം.\n\nഇത് സംബന്ധിച്ച് എന്താണ് നിങ്ങളുടെ അഭിപ്രായം?',
 cap_en='Money from friends and family is still an investment that requires proper shares, agreements, and filings.\n\nWhat are your thoughts on this?',
 cap_mg='friends and family-yil ninnu panam vangumbolum sharum agreementum venam.\n\nIthu sambandhichu entanu ningalude abhiprayam?')

duo('vd228', 'cofounder_split', 'B', 'metro', 'ഷെയർ കൈമാറ്റ നിയമങ്ങൾ\nശ്രദ്ധിച്ചില്ലെങ്കിൽ എന്ത്?', [('A', 'wide', 'കിരണേ, കമ്പനിയുടെ ഷെയർ ആർക്ക് വേണമെങ്കിലും എപ്പോൾ വേണമെങ്കിലും വിൽക്കാമല്ലോ?'), ('V', 'V', 'അഞ്ജലീ, അങ്ങനെ എളുപ്പത്തിൽ വിൽക്കാൻ പറ്റുമോ?'), ('A', 'A', 'ഷെയർ കൈമാറ്റ പരിധികളും മറ്റ് നിബന്ധനകളും ആർട്ടിക്കിൾസിൽ എഴുതി ചേർക്കണം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കുക.')],
 'നിയമങ്ങൾ അറിയുക\nനഷ്ടങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['inv'][0], theme='faq',
 cap_ml='ഷെയർ കൈമാറ്റവുമായി ബന്ധപ്പെട്ട നിയമങ്ങൾ കമ്പനിയുടെ ആർട്ടിക്കിൾസിൽ ഉൾപ്പെടുത്തിയിരിക്കണം.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Share transfer rights and limits must be properly written into the company documents to be legally binding.\n\nWhat is your question on this? Comment below.',
 cap_mg='Share transfer rules company-ude articles-il ulppaduthirikanam.\n\nNingalkku ithil enthu sanshayamanu? Comment cheyoo.')

duo('vd229', 'founder_raising', 'B', 'hospital', 'പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റിൽ\nപണം കൈപ്പറ്റുന്ന വഴി', [('A', 'wide', 'ജോസഫേ, നിക്ഷേപകരുടെ പണം കമ്പനിയുടെ ഏത് അക്കൗണ്ടിലേക്കാണ് വാങ്ങേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, സാധാരണ അക്കൗണ്ടിലേക്ക് വാങ്ങിയാൽ പോരെ?'), ('A', 'A', 'ഇല്ല, നിക്ഷേപകന്റെ അക്കൗണ്ടിൽ നിന്ന് പ്രത്യേക ബാങ്ക് അക്കൗണ്ടിലേക്ക് തന്നെ അയക്കണം.'), ('V', 'wide', 'നിയമപരമായ മാനദണ്ഡങ്ങൾ പാലിക്കുക.')],
 'പ്രത്യേക അക്കൗണ്ട്\nനിർബന്ധമായും വേണം', topics.CTAS['inv'][1], theme='new',
 cap_ml='പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് വഴി പണം സ്വീകരിക്കുമ്പോൾ നിക്ഷേപകന്റെ ബാങ്ക് അക്കൗണ്ടിൽ നിന്നും പ്രത്യേക അക്കൗണ്ടിലേക്ക് മാത്രമാണ് തുക മാറ്റേണ്ടത്.\n\nഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en="Money in private placement must come directly from the investor's bank account into a separate company account.\n\nShare this video with someone who needs to know.",
 cap_mg='Private placement vazhi panam സ്വീകരിക്കുമ്പോൾ investor-ude bank account-il ninnu separate account-ilekku mathrame panam mattanavoo.\n\nEe vivaram koottukarilekku ethikkoo.')
