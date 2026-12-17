# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd242', 'side_project', 'A', 'office', 'ആപ്പ് ഉണ്ടാക്കും മുൻപ് ഓർഡർ നോക്കൂ', [('A', 'wide', 'രാഹുലേ, ആദ്യം ആപ്പ് പണിതു, ആരും വന്നില്ല.'), ('V', 'V', 'നേഹ, അത്ഭുതം തന്നെ, എവിടെയാണ് പിഴച്ചത്?'), ('A', 'A', 'ആപ്പ് വേണ്ട, ആദ്യം വാട്സാപ്പിൽ ഓർഡർ എടുക്കൂ.'), ('V', 'wide', 'യഥാർത്ഥ കസ്റ്റമർമാർ മതിയോ എന്ന് നോക്കൂ.')],
 'ആപ്പ് പിന്നീട് മതി\nഓർഡറുകൾ ആദ്യം വരട്ടെ', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഐഡിയ വിജയിക്കാൻ ആപ്പ് വേണമെന്നില്ല. കസ്റ്റമർമാർക്ക് താല്പര്യം ഉണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കൂ. ഈ ആശയത്തെക്കുറിച്ച് നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en="You don't need an app to test your idea. Check if real customers want it first. What do you think about this approach?",
 cap_mg='Aapp undakkanu munpu order nokkoo. Real customers-ne find cheyyu. Ivide IDEA ennu comment cheyyu.')

duo('ivd244', 'build_first', 'B', 'library', 'ലൈക്ക് അല്ല, യഥാർത്ഥ ഓർഡർ നോക്കൂ', [('A', 'wide', 'അനൂപേ, പോസ്റ്റിന് അഞ്ഞൂറ് ലൈക്ക് കിട്ടി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നിട്ട് എത്ര പേർ പണം തന്നു?'), ('A', 'A', 'ലൈക്കുകൾ അല്ല, പണം നൽകി വാങ്ങുന്ന ഓർഡറുകൾ ആണ് പ്രധാനം.'), ('V', 'wide', 'യഥാർത്ഥ ഡിമാൻഡ് അങ്ങനെയാണ് അറിയുന്നത്.')],
 'ലൈക്കിൽ വീഴരുത്\nഓർഡറുകൾ എണ്ണുക', topics.CTAS['idea'][1], theme='new',
 cap_ml='സോഷ്യൽ മീഡിയയിലെ ലൈക്കുകൾ മാത്രം കണ്ട് കച്ചവടം തുടങ്ങരുത്. ഡിമാൻഡ് എന്താണെന്ന് ഇവിടെ ചോദിച്ചറിയൂ.',
 cap_en="Don't rely only on social media likes to judge demand. Drop your thoughts below.",
 cap_mg='Likes kandu moshathe irikkuka. Real orders nokki manassilakkuka. Ivide IDEA ennu comment cheyyu.')
