# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd088', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് ഫോമിൽ മൂന്ന് വർഷത്തെ കണക്ക്', [('A', 'wide', 'ശ്യാമേ, വലിയ തുക എഴുതിയാൽ കിട്ടുമോ?'), ('V', 'V', 'ആര്യേ, വരുമാന ഡ്രൈവറുകൾ വ്യക്തമാക്കണം.'), ('A', 'A', 'ട്രാക്ഷനുമായി ബന്ധമില്ലെങ്കിൽ തള്ളും.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ മാത്രം നൽകുക.')],
 'യഥാർത്ഥ കണക്കുകൾ\nഗ്രാന്റിന് സഹായിക്കും', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റുകൾക്കായി അപേക്ഷിക്കുമ്പോൾ നൽകുന്ന കണക്കുകൾ നിങ്ങളുടെ നിലവിലെ ബിസിനസ്സ് വളർച്ചയുമായി പൊരുത്തപ്പെടുന്നതായിരിക്കണം. കൂടുതൽ അറിയാൻ PROJECTION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Grant applications need realistic financial projections that match your actual business traction. Comment PROJECTION to learn more.',
 cap_mg='Grant applicationsil realistic aaya projections kodukkanam. Comment PROJECTION to know more.')

duo('fpd091', 'investor_pitch', 'B', 'classroom', 'വലിയ വളർച്ച കാണിച്ച് പിച്ച് ചെയ്തു', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്റർ കണക്കുകൾ പരിശോധിച്ചു.'), ('V', 'V', 'നിമ്മീ, ഇത്രയും വലിയ വളർച്ചയോ?'), ('A', 'A', 'അടിസ്ഥാനമില്ലാത്ത നമ്പറുകൾ തള്ളി.'), ('V', 'wide', 'വിശ്വാസ്യതയാണ് ഏറ്റവും പ്രധാനം.')],
 'വ്യാജ കണക്കുകൾ\nവിശ്വാസം തകർക്കും', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ അനാവശ്യമായി വലിയ നമ്പറുകൾ കാണിക്കുന്നത് വിശ്വാസ്യത കുറയ്ക്കും. പ്രൊജക്ഷനുകൾ എപ്പോഴും യാഥാർത്ഥ്യബോധമുള്ളതായിരിക്കണം. കൂടുതൽ അറിയാൻ FORECAST എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Showing inflated numbers in a pitch can make investors lose trust. Keep your projections realistic. Comment FORECAST to learn more.',
 cap_mg='Pitchil inflated numbers kanichal investors kku vishwasam kurayum. Comment FORECAST to know more.')
