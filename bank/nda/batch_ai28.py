# nda: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd171', 'agency_client', 'B', 'rooftop', 'പബ്ലിക്കായ വിവരം\nNDA വെച്ച്\nതടയാൻ പറ്റുമോ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ പബ്ലിക്കായി പറഞ്ഞ കാര്യം പോലും ഈ NDA പ്രകാരം രഹസ്യമാണോ?'), ('V', 'V', 'ആര്യേ, ഇല്ല, പബ്ലിക്കായ കാര്യങ്ങൾ NDA വഴി സംരക്ഷിക്കാൻ കഴിയില്ല.'), ('A', 'A', 'നേരത്തെ പുറത്തുവന്ന വിവരങ്ങൾ ഇതിന്റെ പരിധിയിൽ വരില്ലെന്ന് എഴുതണം.'), ('V', 'wide', 'NDA-യിൽ ഇത്തരം ഒഴിവാക്കലുകൾ കൃത്യമായി ചേർക്കുന്നത് നല്ലതാണ്.')],
 'എല്ലാം NDA-യിൽ\nപെടില്ല', topics.CTAS['nda'][0], theme='crm',
 cap_ml='എല്ലാ വിവരങ്ങളും NDA വഴി രഹസ്യമാക്കി വെക്കാൻ കഴിയില്ല. ഇതിനകം പൊതുജനങ്ങൾക്ക് അറിയാവുന്ന കാര്യങ്ങൾ ഇതിൽ ഉൾപ്പെടില്ല. കൂടുതൽ വിവരങ്ങൾക്ക് NDA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='NDA cannot protect information that is already in the public domain. Make sure to include exclusions in your contract. Comment NDA for more details.',
 cap_mg='Ella vivarangalum NDA vazhi rahasyamakki vekkan kazhiyilla. Ithunakam pothujanakalkku ariyunna karyangal ithil ulppedilla. Kooduthal vivarangalkku NDA ennu comment cheyyu.')
