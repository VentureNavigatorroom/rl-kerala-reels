# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud195', 'tech_founder', 'A', 'home', 'എല്ലാ കമ്പനിക്കും DPIIT കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, നമ്മുടെ ബിസിനസ്സ് പഴയൊരു ആശയമാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇതിന് DPIIT സർട്ടിഫിക്കറ്റ് കിട്ടുമോ?'), ('A', 'A', 'ഇന്നൊവേഷൻ അല്ലെങ്കിൽ സ്കെയിൽ ചെയ്യാൻ പറ്റണം.'), ('V', 'wide', 'വെറും സാധാരണ ബിസിനസ്സിന് കിട്ടില്ല.')],
 'വ്യത്യസ്തമായ ആശയം\nവളരെ പ്രധാനം', topics.CTAS['sui'][1], theme='new',
 cap_ml='ഏതൊരു ബിസിനസ്സിനും ഡി.പി.ഐ.ഐ.ടി അംഗീകാരം കിട്ടുമോ? പുതിയ ആശയമോ വളർച്ചാ സാധ്യതയോ ഇല്ലാത്ത സാധാരണ സംരംഭങ്ങൾക്ക് ഇത് കിട്ടില്ല. നിങ്ങളുടെ ബിസിനസ്സ് ഈ വിഭാഗത്തിൽപ്പെടുമോ?',
 cap_en="Can every business get DPIIT recognition? Ordinary businesses without innovation won't get it. Does your business qualify?",
 cap_mg='Ella business-num DPIIT kittumo? Innovation illengil kittilla. Ningalude business-nu ithu kittumo?')

duo('ud196', 'grant_seeker', 'B', 'office', 'DPIIT അംഗീകാരത്തിന് എന്ത് വേണം?', [('A', 'wide', 'രാഹുലേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്തു.'), ('V', 'V', 'നേഹ, ഇനി DPIIT-ക്ക് എന്ത് ചെയ്യണം?'), ('A', 'A', 'കമ്പനിയുടെ രേഖകളും ഇന്നൊവേഷൻ വിവരങ്ങളും വേണം.'), ('V', 'wide', 'പോർട്ടലിൽ കൃത്യമായി അപേക്ഷിക്കുക.')],
 'സുഹൃത്തേ ഇതിന്റെ\nവിവരങ്ങൾ അയക്കൂ', topics.CTAS['sui'][0], theme='crm',
 cap_ml='പുതിയതായി ഒരു കമ്പനി തുടങ്ങിയ സുഹൃത്ത് ഈ വിവരങ്ങൾ അറിയേണ്ടതുണ്ട്. ഡി.പി.ഐ.ഐ.ടി രജിസ്ട്രേഷനെക്കുറിച്ച് അറിയാൻ ഈ റീൽ ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A friend starting a new company needs to know this. Send this reel to that friend to help them understand DPIIT registration.',
 cap_mg='Puthiya company thudangiya oru suhruthu ithu ariyanam. ee reel a suhruthinu ayachukodukko.')
