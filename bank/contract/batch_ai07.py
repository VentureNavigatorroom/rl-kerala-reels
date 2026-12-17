# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd062', 'staff_contract', 'B', 'home', 'പുതിയ സ്റ്റാഫ് വന്നു,\nകരാർ ഒപ്പിടിവിച്ചോ?', [('A', 'wide', 'അരുണേ, ജോലിക്ക് കയറിയ ഉടനെ അപ്പോയിന്റ്മെന്റ് ലെറ്റർ കൊടുക്കാറുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, അത് വേണമെന്ന് നിർബന്ധമുണ്ടോ, വെറുമൊരു വാക്കായാൽ പോരെ?'), ('A', 'A', 'ജോലിയുടെ സ്വഭാവവും ഉത്തരവാദിത്തങ്ങളും രേഖാമൂലം ഉണ്ടാകണം.'), ('V', 'wide', 'സ്ഥാപനത്തിനും ജീവനക്കാരനും ഒരുപോലെ സുരക്ഷിതത്വമാണ് കരാർ.')],
 'ജീവനക്കാരുടെ നിയമനം,\nകരാറിലൂടെ വ്യക്തമാകണം.', topics.CTAS['contract'][1], theme='faq',
 cap_ml='ഓരോ ജീവനക്കാരനും ജോലിയുടെ തുടക്കത്തിൽ തന്നെ കൃത്യമായ അപ്പോയിന്റ്മെന്റ് ലെറ്ററും കരാറും നൽകണം. ഈ വിവരം നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Every employee must have a written appointment letter and agreement from day one. Send this to a friend starting a team.',
 cap_mg='Oru employeeku thudakkathil thanne written appointment letter undaknam. Ith oru startup friendinu send cheyyoo.')

duo('kcd064', 'vendor_deal', 'B', 'hospital', 'കരാർ കാലാവധി കഴിഞ്ഞു,\nഇപ്പോഴും ബിസിനസ് നടക്കുന്നുണ്ടോ?', [('A', 'wide', 'ജോസഫേ, ഒരു വർഷത്തെ കരാർ തീർന്നിട്ടും അതുപോലെ മുന്നോട്ട് പോകുന്നവരുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, കാലാവധി കഴിഞ്ഞ കരാർ വെച്ച് മുന്നോട്ട് പോകുന്നത് സുരക്ഷിതമാണോ?'), ('A', 'A', 'കാലാവധി തീർന്നാൽ പുതിയ വ്യവസ്ഥകൾ വെച്ച് കരാർ പുതുക്കണം.'), ('V', 'wide', 'പഴയ കരാർ മാത്രം വെച്ചാൽ നിയമപരമായ അനുമതികൾ ലഭിക്കില്ല.')],
 'കാലഹരണപ്പെട്ട കരാർ,\nബിസിനസിന് ആപത്താണ്.', topics.CTAS['contract'][1], theme='new',
 cap_ml='കാലാവധി കഴിഞ്ഞ കരാറുകൾ പുതുക്കാതെ മുന്നോട്ട് പോകുന്നത് വലിയ നിയമപരമായ കുരുക്കുകൾക്ക് കാരണമാകും. ഈ വിവരം ഒരു ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Continuing business on an expired contract is risky. Send this to someone running a shop or business.',
 cap_mg='Expired contract vechu business munnotu kondupokarathu. Ith business cheyyunna oru frindinu send cheyyoo.')

