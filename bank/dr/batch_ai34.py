# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('drd192', 'loan_dd', 'B', 'library', 'ബാങ്ക് ലോണിന് ഡാറ്റ റൂം വേണം', [('A', 'wide', 'അനൂപേ, കമ്പനിയുടെ ഫിനാൻഷ്യൽ രേഖകൾ ചോദിച്ചപ്പോൾ കുടുങ്ങി.'), ('V', 'V', 'ഗ്രീഷ്മേ, പഴയ ഫയലുകൾ ഒന്നും കയ്യിൽ കൃത്യമായില്ല.'), ('A', 'A', 'ബാങ്ക് ആവശ്യപ്പെടുന്ന വിവരങ്ങൾ സമയത്ത് നൽകാനായില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കൃത്യമായ രേഖകൾ,\nലോൺ എളുപ്പമാക്കും.', topics.CTAS['dr'][1], theme='new',
 cap_ml='ബാങ്ക് ലോണിനായി രേഖകൾ എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കൂ. ഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='See how to prepare documents for a bank loan. Send this to a friend who needs it.',
 cap_mg='Bank loaninayi rekakal engane thayarakkanam enn nokku. Ith ningalude friendsinu aychu kodukku.')

duo('drd193', 'selling_business', 'A', 'hospital', 'ബിസിനസ് വിൽക്കുമ്പോൾ രേഖകൾ ചോദിക്കും', [('A', 'wide', 'ജോസഫേ, കച്ചവടം സംസാരിച്ചു തുടങ്ങിയപ്പോൾ പഴയ കണക്കുകൾ ചോദിച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, ആവശ്യമായ ഫയലുകൾ ഒന്നും ഒരിടത്ത് ഇല്ലായിരുന്നു.'), ('A', 'A', 'ഈ ചെറിയ കാരണം കൊണ്ട് ഡീൽ മുടങ്ങിപ്പോയി.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'കണക്കുകൾ വൃത്തിയാക്കി,\nവിലപേശാം.', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബിസിനസ് കൈമാറുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to watch out for when handing over a business. Send this to a friend who needs it.',
 cap_mg='Business kaimarumbol sraddhikkenda karyangal. Ith ningalude friendsinu aychu kodukku.')
