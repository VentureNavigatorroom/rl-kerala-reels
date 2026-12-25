# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd038', 'pivot_point', 'B', 'rooftop', 'ടെസ്റ്റ് പരാജയപ്പെട്ടു.\nഇനി ബിസിനസ് നിർത്തേണ്ടി വരുമോ?', [('A', 'wide', 'ശ്യാമേ, പരാജയപ്പെട്ടാൽ ബിസിനസ് മുഴുവൻ നിർത്തേണ്ടതില്ല.'), ('V', 'V', 'ആര്യേ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'കസ്റ്റമറെയോ പ്രശ്നത്തെയോ ചാനലിനെയോ മാറ്റി പിവറ്റ് ചെയ്യാം.'), ('V', 'wide', 'പഠിച്ച കാര്യങ്ങൾ വെച്ച് അടുത്ത വഴി നോക്കുക.')],
 'പിവറ്റ് എന്നാൽ\nമുഴുവൻ മാറ്റമല്ല.', topics.CTAS['lean'][1], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ എല്ലാം അവസാനിപ്പിക്കേണ്ടതില്ല. പിവറ്റ് ചെയ്തു പുതിയ വഴി കണ്ടെത്താം.',
 cap_en="If a test fails, you don't have to quit. Pivot and change the customer or channel.",
 cap_mg='Test parajayappettal ellam avasanippikkandathilla. Pivot cheythu puthiya vazhi kandetham.')

duo('lnd039', 'interview_mistake', 'A', 'office', 'കസ്റ്റമറോട് ചോദിച്ചു:\nനിങ്ങൾ ഇത് വാങ്ങുമോ?', [('A', 'wide', 'രാഹുലേ, അവർ വാങ്ങുമെന്ന് സന്തോഷത്തോടെ മറുപടി നൽകി.'), ('V', 'V', 'നേഹ, പക്ഷേ അവർ പിന്നീട് പണം തന്നില്ല.'), ('A', 'A', 'അഭിമുഖത്തിൽ ചോദിക്കേണ്ടത് പണ്ട് എന്താണ് ചെയ്തതെന്നാണ്.'), ('V', 'wide', 'കഴിഞ്ഞകാലത്തെ പെരുമാറ്റവും പണവുമാണ് നോക്കേണ്ടത്.')],
 'വാങ്ങുമോ എന്ന്\nചോദിക്കരുത്.', topics.CTAS['lean'][0], theme='faq',
 cap_ml='കസ്റ്റമർ ഇന്റർവ്യൂവിൽ എന്താണ് ചോദിക്കേണ്ടത്? അവരുടെ കഴിഞ്ഞകാലത്തെ ശീലങ്ങളും പണവും ചോദിച്ചറിയൂ.',
 cap_en='What to ask in customer interviews? Ask about past behavior and actual money spent.',
 cap_mg='Customer interviewil enthanu chodikkandathu? Avarude kazhinjakkalathu sheelangalum panavum chodichariyoo.')

duo('lnt040', 'app_first_trap', 'B', 'metro', '3 കാര്യം:\nആപ്പ് ഉണ്ടാക്കും മുൻപ് ഇത് ചെയ്യണം.', [('A', 'wide', 'കിരണേ, ഏറ്റവും റിസ്ക് ഉള്ള അനുമാനം ആദ്യം കണ്ടെത്തുക.'), ('V', 'V', 'അഞ്ജലീ, അത് ഏറ്റവും കുറഞ്ഞ ചെലവിൽ ടെസ്റ്റ് ചെയ്യുക.'), ('A', 'A', 'പാസ് മാർക്ക് ടെസ്റ്റിന് മുൻപ് തന്നെ നിശ്ചയിക്കുക.'), ('V', 'wide', 'ലഭിച്ച ഫലം അനുസരിച്ച് മാറ്റങ്ങൾ വരുത്തുക.')],
 'ചെറിയ ടെസ്റ്റ്,\nവലിയ പാഠം.', topics.CTAS['lean'][0], theme='tip',
 cap_ml='ആപ്പ് ഉണ്ടാക്കുന്നതിന് മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. ചെറിയ ടെസ്റ്റുകൾ വഴി വലിയ റിസ്കുകൾ ഒഴിവാക്കാം.',
 cap_en='Remember these three things before building an app. Small tests avoid big risks.',
 cap_mg='App undakkunnathinu munpu ee moonu karyangal orkkuka. Cheriya testukal vazhi valiya riskukal ozhivakkam.')

toon('lnx15', 'interview_mistake', 'B', {'A': 'മീര', 'B': 'അമ്മൂമ്മ'}, 'വരുമോ എന്ന് ചോദിക്കരുത്\nകഴിഞ്ഞത് ചോദിക്കൂ\nപണം തന്നോ?', [('A', 'ഞാൻ ചോദിച്ചപ്പോൾ എല്ലാവരും വാങ്ങുമെന്ന് പറഞ്ഞു, അമ്മൂമ്മേ.'), ('B', 'മീരേ, അവർ ഭാവിയിൽ വാങ്ങുമെന്ന് പറഞ്ഞാൽ അത് വിശ്വസിക്കരുത്.'), ('A', 'പിന്നെ എന്താണ് ചോദിക്കേണ്ടത്?'), ('B', 'കഴിഞ്ഞ ആഴ്ച ഇതിനായി നിങ്ങൾ എത്ര പണം ചെലവാക്കി എന്ന് ചോദിക്കൂ.')],
 {'title': 'അഭിമുഖത്തിലെ ചോദ്യങ്ങൾ', 'rows': [('തെറ്റ്', 'വാങ്ങുമോ എന്ന് ചോദിക്കൽ'), ('ശരി', 'കഴിഞ്ഞകാല ശീലങ്ങൾ ചോദിക്കൽ'), ('തെളിവ്', 'പണം നൽകിയ ചരിത്രം')], 'total': ('പ്രധാന പാഠം', 'വാക്കുകളല്ല പ്രവൃത്തിയാണ് പ്രധാനം')},
 ['ഭാവിയിൽ വാങ്ങുമെന്ന് പറയുന്ന വാഗ്ദാനങ്ങൾ വിശ്വസിക്കരുത്.', 'കഴിഞ്ഞകാലത്ത് ഇതിനായി പണം നൽകിയിട്ടുണ്ടോ എന്ന് ചോദിക്കുക.'],
 'അഭിമുഖത്തിൽ ചോദിക്കേണ്ടത്\nകഴിഞ്ഞകാല പണമിടപാടുകളാണ്', topics.CTAS['lean'][1], mentor='B', series='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ', ep=15, next='അടുത്ത പരിശോധനയിലേക്ക് കടക്കാം', scene='home', theme='faq',
 cap_ml='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ, എപ്പിസോഡ് 15: കസ്റ്റമർ അഭിമുഖത്തിൽ ഭാവിയിൽ വാങ്ങുമോ എന്ന് ചോദിക്കരുത്. കഴിഞ്ഞകാലത്ത് പണം നൽകി വാങ്ങിയിട്ടുണ്ടോ എന്ന് ചോദിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Meera's Small Tests, episode 15: Ask about past behavior and money in interviews, not hypotheticals. Comment and follow.",
 cap_mg="Meera's Small Tests, episode 15: Abhimukhathil pazhiyathu chodikku. PIVOT ennu kamant cheyu.")

