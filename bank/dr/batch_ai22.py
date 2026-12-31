# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd143', 'messy_docs', 'A', 'library', 'ഡാറ്റ റൂമിലെ രേഖകൾ\nതലതിരിഞ്ഞാൽ എന്ത്?', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്റർക്ക് ലിങ്ക് അയച്ചു,\nപക്ഷേ ഒന്നും തുറക്കുന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫോൾഡർ ക്രമമല്ലാതെ കിടന്നാൽ\nഎന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഓരോ രേഖയും കൃത്യമായി\nഫോൾഡറുകളിൽ വെക്കുക.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത രേഖകൾ\nവലിയ റെഡ് ഫ്ലാഗ് ആണ്.')],
 'രേഖകൾ ചിതറിയാൽ\nഡീൽ പോകും', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകൾ കൃത്യമായി ക്രമീകരിച്ചില്ലെങ്കിൽ എന്ത് സംഭവിക്കും? ഇൻവെസ്റ്റർമാർ പരിശോധന നടത്തുമ്പോൾ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='What happens if your data room files are messy? Learn how proper document organization prevents investor red flags.',
 cap_mg='Data roomile rekhakal kramamallengil enthu sambavikkum? Investor vetting samayathu undakkuna prasnangal.')

duo('drd147', 'selling_business', 'B', 'gym', 'ബിസിനസ് വിൽക്കാൻ\nആലോചിക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, സ്ഥാപനം മറ്റൊരാൾക്ക് കൈമാറുമ്പോൾ\nവാങ്ങുന്നയാൾ ചോദിക്കുന്നത്.'), ('V', 'V', 'റിയാ, കമ്പനിയുടെ ആസ്തിയും ബാധ്യതയും\nആദ്യം നോക്കും.'), ('A', 'A', 'എല്ലാ നിയമപരമായ രേഖകളും\nകൃത്യമായി സൂക്ഷിക്കുക.'), ('V', 'wide', 'വ്യക്തതയുള്ള കണക്കുകൾ\nഇടപാട് എളുപ്പമാക്കും.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nവിലപേശാം', topics.CTAS['dr'][1], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ് വിൽക്കാൻ ആലോചിക്കുമ്പോൾ വാങ്ങുന്നയാൾ ആദ്യം പരിശോധിക്കുന്ന രേഖകൾ ഏവയാണ്? ഡാറ്റ റൂമിന്റെ പ്രധാന്യം മനസിലാക്കൂ.',
 cap_en='Thinking of selling your business? Learn what buyers look for in your data room during valuation and due diligence.',
 cap_mg='Ningalude business vilkkan alochikkumbol vangunnayal aadyam parishodikkuna rekhakal evayaanu? Data roominte pradhanyam manasilaakku.')
