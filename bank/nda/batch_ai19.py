# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd122', 'vendor_supplier', 'A', 'library', 'സപ്ലയർക്ക് പരസ്യമായ വിവരം നൽകി', [('A', 'wide', 'അനൂപേ, ഇന്റർനെറ്റിലുള്ള വിവരങ്ങൾക്ക് NDA ബാധകമാണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അല്ല, പൊതുവായി ലഭ്യമായ വിവരങ്ങൾ ഇതിൽ വராറില്ല.'), ('A', 'A', 'സ്വന്തമായി വികസിപ്പിച്ച വിവരങ്ങൾ മാത്രമാണ് ഇതിൽ വരുന്നത്.'), ('V', 'wide', 'പൊതുവായ കാര്യങ്ങൾ സംരക്ഷിക്കാൻ പറ്റില്ല.')],
 'പൊതുവായ വിവരങ്ങൾ\nസംരക്ഷിക്കാൻ ആകില്ല', topics.CTAS['nda'][0], theme='new',
 cap_ml='എല്ലാ വിവരങ്ങളും എൻഡിഎ വഴി സംരക്ഷിക്കാൻ പറ്റില്ലെന്ന് അറിയാമോ? വിശദമായി അറിയാം.',
 cap_en='Did you know public information cannot be protected under an NDA? Comment NDA for more.',
 cap_mg='പബ്ലിക്കായ കാര്യങ്ങൾക്ക് എൻഡിഎ ബാധകമാണോ? കമന്റ് ചെയ്യൂ NDA.')

duo('ndd124', 'vendor_supplier', 'B', 'classroom', 'പരസ്പരമില്ലാത്ത ഒറ്റവരി എൻഡിഎ കരാർ', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ വശത്തെ മാത്രം വിവരങ്ങൾ പറയുന്ന കരാറാണിത്.'), ('V', 'V', 'നിമ്മീ, ഇത് രണ്ട് കൂട്ടർക്കും ബാധകമാണോ?'), ('A', 'A', 'അല്ല, ഇത് ഒരു വശത്തേക്ക് മാത്രമുള്ളതാണ്.'), ('V', 'wide', 'പരസ്പരമുള്ള വിവരങ്ങൾക്ക് മ്യൂച്വൽ കരാർ വേണം.')],
 'രണ്ടുപേർക്കും ബാധകമായ\nമ്യൂച്വൽ കരാർ', topics.CTAS['nda'][1], theme='new',
 cap_ml='ഒരു വശത്തേക്ക് മാത്രമുള്ള കരാറും രണ്ടു പേർക്കും ബാധകമായ കരാറും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?',
 cap_en='What is the difference between one-way and mutual NDAs? Comment SECRET.',
 cap_mg='വൺ വേ എൻഡിഎയും മ്യൂച്വൽ എൻഡിഎയും തമ്മിലുള്ള വ്യത്യാസം. കമന്റ് ചെയ്യൂ SECRET.')

