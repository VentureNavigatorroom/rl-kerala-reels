# sweat: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd039', 'left_halfway', 'B', 'metro', 'പകുതിക്ക് പോയ പാർട്ണർ\nഷെയർ തിരികെ കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, മൂന്ന് മാസം പണിതിട്ട് ഒരു കോ-ഫൗണ്ടർ പോയി, പത്ത് ശതമാനം ഷെയർ അയാളുടെ കയ്യിലുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, അഗ്രിമെന്റിൽ വെസ്റ്റിംഗ് എന്നൊരു കാര്യം വെച്ചിരുന്നോ?'), ('A', 'A', 'അതില്ല, അതുകൊണ്ട് അയാൾക്ക് ആ ഷെയർ ഇപ്പോഴും സ്വന്തമാണ്, ഇത് ഇൻവെസ്റ്റർക്ക് പ്രശ്നമാകും.'), ('V', 'wide', 'ഒരു വർഷമെങ്കിലും തികച്ചാൽ മാത്രം ഷെയർ കിട്ടുന്ന ക്ലിഫ് നിർബന്ധമായും വേണം.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെ\nഷെയർ നൽകരുത്', topics.CTAS['sweat'][0], theme='crm',
 cap_ml='കൂടെയുള്ളവർ പകുതിക്ക് വിട്ടുപോകുമ്പോൾ ഷെയർ അവരുടെ കയ്യിൽ തന്നെ ഇരിക്കുന്നത് ബിസിനസ്സിനെ ബാധിക്കും. വെസ്റ്റിംഗ് എന്ന നിബന്ധന ഉണ്ടെങ്കിൽ മാത്രമേ ഇത്തരം സാഹചര്യം ഒഴിവാക്കാൻ പറ്റു. നിങ്ങളുടെ പാർട്ണർഷിപ്പ് അഗ്രിമെന്റിൽ ഇതുണ്ടോ? ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="When a co-founder leaves early but keeps their shares, it creates 'dead equity'. This scares away investors. Always include a vesting schedule with a cliff to ensure shares are earned over time. Is your cap table protected?",
 cap_mg='Koodeyullavar pakuthikku vittupokumpol share avarude kayyil thanne irikkunnath businessine badhikkum. Vesting enna nibandhana undenkil mathrame ithu ozhivakkan pattu. Ningalude partnership agreementil ithundo? Ithinekkurichu kooduthal ariyano?')

duo('swd041', 'advisor_equity', 'A', 'rooftop', 'അഡ്വൈസർക്ക് ഷെയർ\nഎന്നേക്കും കൊടുക്കണോ?', [('A', 'wide', 'ശ്യാമേ, ഒരു ഉപദേശം തന്നതിന് അഡ്വൈസർക്ക് അഞ്ച് ശതമാനം ഷെയർ കൊടുക്കാൻ തീരുമാനിച്ചു.'), ('V', 'V', 'ആര്യേ, അയാൾ കമ്പനിയെ സഹായിക്കുന്നത് നിർത്തുന്നത് വരെ മാത്രമേ ഷെയർ കിട്ടാവൂ എന്ന് വെച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ഇല്ല, പക്ഷെ അയാൾ സഹായിച്ചാലും ഇല്ലെങ്കിലും ആ ഷെയർ അയാളുടെ കയ്യിൽ ഇരിക്കില്ലേ?'), ('V', 'wide', 'അതുകൊണ്ടാണ് അഡ്വൈസർ ഇക്വിറ്റിക്ക് ഒരു ക്യാപ്പും വെസ്റ്റിംഗ് പീരിയഡും വേണമെന്ന് പറയുന്നത്.')],
 'അഡ്വൈസർ ഷെയറിന്\nപരിധി വേണം', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='അഡ്വൈസർമാർക്ക് ഷെയർ നൽകുമ്പോൾ അവർ കമ്പനിയെ സഹായിക്കുന്ന കാലയളവിൽ മാത്രം ലഭിക്കുന്ന രീതിയിൽ വേണം ക്രമീകരിക്കാൻ. എല്ലാ കാലത്തേക്കും വലിയൊരു ശതമാനം നൽകുന്നത് നല്ലതല്ല. കൃത്യമായ ലിമിറ്റ് വെച്ചിട്ടുണ്ടോ? നിങ്ങളുടെ ബിസിനസ്സിൽ അഡ്വൈസർമാർ ഉണ്ടോ?',
 cap_en='Advisor equity should always have a cap and only vest as long as they are actively helping the company. Giving away permanent shares for temporary advice is a mistake. Have you set a limit on advisor equity?',
 cap_mg='Advisormarkku share nalkumpol avar companye sahayikkunna kalayalavil mathram labhikkunna reethiyil venam kramikkan. Ella kalathekkum valiyoru shathamanam nalkunnath nallathalla. Krithyamaya limit vechittundo? Ningalude businessil advisormar undo?')
