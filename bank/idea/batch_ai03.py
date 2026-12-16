# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd229', 'career_switch', 'B', 'gym', 'ബിസിനസ് രജിസ്ട്രേഷൻ എപ്പോൾ വേണം?', [('A', 'wide', 'ജസ്റ്റിനേ, ആദ്യം കച്ചവടം തുടങ്ങൂ, പിന്നെ രജിസ്ട്രേഷൻ.'), ('V', 'V', 'റിയാ, സൗജന്യ ഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യാൻ പറ്റും.'), ('A', 'A', 'എന്നാൽ വ്യക്തിഗത ഉത്തരവാദിത്തം അറിയാമോ?'), ('V', 'wide', 'കടം വന്നാൽ സ്വന്തം സ്വത്തുക്കൾ പോകാം.')],
 'വ്യക്തിഗത ഉത്തരവാദിത്തം,\nശ്രദ്ധിക്കുക.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='സൗജന്യ ഉദ്യം രജിസ്ട്രേഷൻ നോക്കുക.',
 cap_en='Check free Udyam registration for testing.',
 cap_mg='Udyam registration free ആയി നോക്കൂ.')

duo('ivd230', 'side_project', 'B', 'metro', 'ഐഡിയയുടെ വാല്യുവേഷൻ എങ്ങനെ നോക്കും?', [('A', 'wide', 'കിരണേ, വരുമാനമില്ലാത്ത കമ്പനിയുടെ വാല്യുവേഷൻ.'), ('V', 'V', 'അഞ്ജലീ, പ്രൊജക്ഷനും മാർക്കറ്റും വെച്ചാണ് നോക്കുന്നത്.'), ('A', 'A', 'ഒരു വർഷം കഴിഞ്ഞാൽ അത് മാറാം.'), ('V', 'wide', 'വാല്യുവേഷൻ എന്നത് ഒരു സമയത്തെ കണക്കാണ്.')],
 'വാല്യുവേഷൻ എന്നത്\nഒരു സമയത്തെ കണക്കാണ്.', topics.CTAS['idea'][0], theme='new',
 cap_ml='വരുമാനമില്ലാത്ത ഐഡിയയുടെ വാല്യുവേഷൻ അറിയുക.',
 cap_en='Understand early valuation without revenue.',
 cap_mg='Valuation എങ്ങനെയെന്ന് മനസ്സിലാക്കുക.')

