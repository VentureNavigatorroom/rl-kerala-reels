# nda: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd070', 'freelancer_nda', 'B', 'library', 'പേപ്പറിൽ എൻഡിഎ എഴുതി.\nസ്റ്റാമ്പ് പേപ്പർ വേണ്ടേ?', [('A', 'wide', 'അനൂപേ, എൻഡിഎ ഒപ്പിട്ടു, പക്ഷെ സ്റ്റാമ്പ് ഡ്യൂട്ടി അടച്ചില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് എന്താണ് കുഴപ്പം?'), ('A', 'A', 'അതത് സംസ്ഥാന നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്താലേ കോടതിയിൽ തെളിവാകൂ.'), ('V', 'wide', 'നിയമപരമായ എൻഡിഎ സ്റ്റാമ്പ് ചെയ്തു സൂക്ഷിക്കണം.')],
 'സ്റ്റാമ്പ് ഇല്ലാത്ത\nഎൻഡിഎ തെളിവല്ല.', topics.CTAS['nda'][0], theme='crm',
 cap_ml='സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കാത്ത എൻഡിഎ കോടതിയിൽ സാധുവാകില്ല. സംസ്ഥാന നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്ത് കരാർ സുരക്ഷിതമാക്കുക. ഇതിനെക്കുറിച്ച് അറിയാമോ?',
 cap_en='An NDA must be properly stamped according to state stamp laws to be enforceable in court. Are your contracts properly stamped?',
 cap_mg='Stamp duty adaikkaatha NDA kodathiyil saadhuvaagilla. Contractukal sahiyaayi stamp cheithittundo?')

duo('ndd071', 'agency_client', 'B', 'rooftop', 'നെറ്റിലുള്ള വിവരത്തിന്\nഎൻഡിഎ എഴുതിയാൽ?', [('A', 'wide', 'ശ്യാമേ, വെബ്\u200cസൈറ്റിലെ ഡാറ്റ എതിരാളി ചോർത്തി എന്ന് ക്ലയന്റ്.'), ('V', 'V', 'ആര്യേ, എൻഡിഎയിൽ ആ വിവരങ്ങൾ ഉണ്ടായിരുന്നോ?'), ('A', 'A', 'പബ്ലിക് ആയ വിവരങ്ങൾക്ക് എൻഡിഎ സംരക്ഷണം കിട്ടില്ല.'), ('V', 'wide', 'രഹസ്യ സ്വഭാവമുള്ള കാര്യങ്ങൾ വ്യക്തമായി കുറിക്കണം.')],
 'പബ്ലിക് വിവരത്തിന്\nഎൻഡിഎ സംരക്ഷണമില്ല.', topics.CTAS['nda'][0], theme='new',
 cap_ml='ഇന്റർനെറ്റിലോ പൊതുവിടങ്ങളിലോ ലഭ്യമായ വിവരങ്ങൾക്ക് എൻഡിഎ വഴി സംരക്ഷണം ലഭിക്കില്ല. രഹസ്യ വിവരങ്ങൾ ഏതൊക്കെയെന്ന് കൃത്യമായി എഴുതുക. നിങ്ങളുടെ എൻഡിഎയിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='NDAs cannot protect information that is already public. Clearly define what constitutes confidential information. Do you review exclusions in your contracts?',
 cap_mg='Public aaya vivarathinu NDA samrakshanam kittilla. Confidential information krithyamaayi ezhuthenam. Ningalude NDA check cheithittundo?')

duo('ndd072', 'employee_nda', 'B', 'office', 'എൻഡിഎ ഒപ്പിട്ടാൽ\nഎല്ലാം രഹസ്യമാകുമോ?', [('A', 'wide', 'രാഹുലേ, എൻഡിഎ ഉണ്ടെങ്കിലും കേസ് തോറ്റു എന്ന് സുഹൃത്ത്.'), ('V', 'V', 'നേഹ, എക്സ്ക്ലൂഷൻസ് വ്യക്തമായി എഴുതിയിരുന്നോ?'), ('A', 'A', 'സ്വന്തമായി ഉണ്ടാക്കിയതും പബ്ലിക് ആയതും ഒഴിവുകളായി മാറും.'), ('V', 'wide', 'എന്തൊക്കെ രഹസ്യമാണെന്ന് വ്യക്തമായി കാണിക്കണം.')],
 'ഒഴിവുകൾ വ്യക്തമായി\nഎൻഡിഎയിൽ പറയണം.', topics.CTAS['nda'][1], theme='faq',
 cap_ml='എൻഡിഎയിൽ ഒഴിവുകൾ അഥവാ എക്സ്ക്ലൂഷൻസ് വ്യക്തമായി എഴുതണം. പബ്ലിക് ആയ കാര്യങ്ങൾക്ക് കരാർ ബാധകമല്ല. നിങ്ങളുടെ എൻഡിഎ ഡ്രൈവ് പരിശോധിച്ചിട്ടുണ്ടോ?',
 cap_en='Drafting exclusions clearly is vital in an NDA. Publicly available info is excluded from confidentiality. Have you checked your draft terms?',
 cap_mg='NDA-yil exclusions krithyamaayi ezhuthenam. Public information niyamapramaanam confidential aavilla. Ningalude contract krithyamaano?')

duo('ndd073', 'employee_nda', 'A', 'home', 'എൻഡിഎ ലംഘിച്ചാൽ\nകോടതി തടയുമോ?', [('A', 'wide', 'അരുണേ, സ്റ്റാഫ് എൻഡിഎ തെറ്റിച്ച് രഹസ്യം ചോർത്തി.'), ('V', 'V', 'സ്നേഹേ, ഇനി കോടതി വഴി തടയാൻ പറ്റുമോ?'), ('A', 'A', 'എൻഡിഎയിൽ ഇൻജങ്ഷൻ വ്യവസ്ഥയുണ്ടെങ്കിൽ കോടതി തടയും.'), ('V', 'wide', 'ശരിയായ വ്യവസ്ഥകൾ കരാറിൽ ഉണ്ടാകണം.')],
 'ഇൻജങ്ഷൻ വഴി\nചോർച്ച തടയാം.', topics.CTAS['nda'][0], theme='new',
 cap_ml='എൻഡിഎ ലംഘനം ഉണ്ടായാൽ ഇൻജങ്ഷൻ വഴി കോടതിയിൽ നിന്ന് തടയൽ ഉത്തരവ് നേടാം. ഇതിനായി കൃത്യമായ വ്യവസ്ഥകൾ എൻഡിഎയിൽ ഉൾപ്പെടുത്തണം. നിങ്ങളുടെ സംശയം എന്താണ്?',
 cap_en='Injunction clauses in an NDA allow court relief if confidentiality is breached. Ensure proper legal draft for your agreements. What is your doubt?',
 cap_mg='NDA lankhanam undayaal injunction vazhi kodathiyil ninnu thadayam. Contractil ee clause ulppeduthiyittundo?')
