# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud076', 'tech_founder', 'A', 'office', '10 വർഷം കഴിഞ്ഞ കമ്പനി.\nDPIIT കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പത്ത് വർഷം കഴിഞ്ഞ സ്ഥാപനങ്ങൾക്ക് അംഗീകാരം കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇൻകോർപ്പറേഷൻ കഴിഞ്ഞു പത്ത് വർഷം കഴിഞ്ഞോ?'), ('A', 'A', 'ആദ്യ പത്ത് വർഷത്തിനുള്ളിൽ ആണെങ്കിൽ മാത്രമേ സാധ്യമാകൂ.'), ('V', 'wide', 'തീയതി നോക്കി മാത്രം അപേക്ഷ നൽകുക.')],
 'കാലപരിധി അറിയുക.\nശരിയായ സമയത്ത് അപേക്ഷിക്കുക.', topics.CTAS['sui'][1], theme='faq',
 cap_ml='പത്ത് വർഷം കഴിഞ്ഞ കമ്പനിക്ക് DPIIT കിട്ടുമോ? അറിയേണ്ട കാര്യങ്ങൾ. വിശദമായി കാണുക.',
 cap_en='Can a company older than 10 years get DPIIT recognition? Know the rules.',
 cap_mg='10 varsham kazhinja companykku DPIIT kittumo? Ariyenda karyangal.')

duo('ud079', 'investor_ready', 'B', 'metro', 'തൊഴിൽ നിയമങ്ങൾ.\nസ്വയം സാക്ഷ്യപ്പെടുത്താം.', [('A', 'wide', 'കിരണേ, തൊഴിൽ നിയമങ്ങളിൽ കമ്പനികൾക്ക് ഇളവുകൾ ഉണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, പരിസ്ഥിതി നിയമങ്ങളും ബാധകമാണോ?'), ('A', 'A', 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ വഴി എളുപ്പമാക്കാം.'), ('V', 'wide', 'നടപടിക്രമങ്ങൾ ലളിതമായി തീർക്കാം.')],
 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ.\nസമയം ലാഭിക്കുക.', topics.CTAS['sui'][1], theme='new',
 cap_ml='തൊഴിൽ നിയമങ്ങളിൽ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ എങ്ങനെയെന്ന് അറിയുക.',
 cap_en='Self-certification under labour and environment laws for startups.',
 cap_mg='Thozhil niyamangalil swayam sakshyappaduthal engheneyennu ariyuka.')

duo('ud080', 'tech_founder', 'B', 'home', 'സർക്കാർ ടെൻഡർ.\nഎങ്ങനെ പങ്കെടുക്കാം?', [('A', 'wide', 'അരുണേ, സർക്കാർ ടെൻഡറുകളിൽ പുതിയ സംരംഭങ്ങൾക്ക് പങ്കെടുക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, അംഗീകാരം ഇതിന് സഹായിക്കുമോ?'), ('A', 'A', 'നിരവധി കേന്ദ്ര സംസ്ഥാന സ്കീമുകൾക്കും ടെൻഡറുകൾക്കും അർഹതയുണ്ട്.'), ('V', 'wide', 'അവസരങ്ങൾ കൃത്യമായി ഉപയോഗിക്കുക.')],
 'സർക്കാർ ടെൻഡറുകൾ.\nഅർഹത നേടുക.', topics.CTAS['sui'][1], theme='faq',
 cap_ml='സർക്കാർ ടെൻഡറുകളിലും സ്കീമുകളിലും പങ്കെടുക്കാൻ എന്ത് വേണം?',
 cap_en='How to become eligible for government tenders and schemes.',
 cap_mg='Sarkar tenderukalilum schemookalilum pankeduppan enthu venam?')
