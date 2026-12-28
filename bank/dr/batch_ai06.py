# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd059', 'raising_first', 'B', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു ഡാറ്റ റൂം ലിങ്ക്', [('A', 'wide', 'രാഹുലേ, ആദ്യം ഫണ്ടിംഗിന് പോകുമ്പോൾ ഡാറ്റ റൂം വേണം.'), ('V', 'V', 'നേഹ, ഇത് എന്താണെന്ന് പലർക്കും ഇപ്പോഴും കൺഫ്യൂഷൻ.'), ('A', 'A', 'ഇൻവെസ്റ്റർമാർക്ക് പരിശോധിക്കാൻ സുരക്ഷിതമായ ഫോൾഡർ.'), ('V', 'wide', 'രേഖകൾ എല്ലാം കൃത്യമായാൽ പരിശോധന എളുപ്പമാകും.')],
 'ഡാറ്റ റൂം തയാറാക്കൂ\nവളർച്ച വേഗത്തിലാക്കൂ', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ആദ്യ ഫണ്ടിംഗിന് പോകുമ്പോൾ ഡാറ്റ റൂം എങ്ങനെ സഹായിക്കുന്നു? സുരക്ഷിതമായ ഒരു ഓൺലൈൻ ഫോൾഡർ ആണ് ഇത്.',
 cap_en='Why a data room matters for your first funding round and how investors review your company documents securely.',
 cap_mg='Aadyam funding pokumbol data room engane sahikkunnu? Investerkku nalkaan entella thevajyam aanu.')

duo('drd060', 'investor_asked', 'A', 'library', 'ബാങ്കിൽ ലോണിന് ചോദിക്കുന്നത് ഡാറ്റ\nറൂം', [('A', 'wide', 'അനൂപേ, ബാങ്ക് ലോണിനും എൻബിഎഫ്സി അപേക്ഷകൾക്കും ഇത് വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഫിനാൻഷ്യൽ സ്റ്റേറ്റ്മെന്റും പ്രൊജക്ഷനും ഇതിൽ ഉണ്ടാകണം.'), ('A', 'A', 'ബാങ്കുകൾ എല്ലാ രേഖകളും പരിശോധിച്ചാണ് ലോൺ തരുന്നത്.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ ലോൺ നടപടികൾ എളുപ്പമാകും.')],
 'ബാങ്ക് ലോൺ എളുപ്പമാക്കാൻ\nകണക്കുകൾ കൃത്യമാക്കുക', topics.CTAS['dr'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും എൻബിഎഫ്സി അപേക്ഷകൾക്കും ഡാറ്റ റൂം എങ്ങനെ ഉപയോഗിക്കാം എന്ന് നോക്കാം.',
 cap_en='How banks and NBFCs use data rooms during loan due diligence and what financial records you must include.',
 cap_mg='Bank loanum NBFC appuukalkkum data room engane upayogikkam ennu nokkaam.')

duo('drd062', 'unregistered_dr', 'B', 'metro', 'ഗ്രാന്റിനായി ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, വലിയ ഗ്രാന്റുകൾക്കും ഇൻകുബേറ്ററുകൾക്കും ഇത് വേണം.'), ('V', 'V', 'അഞ്ജലീ, നൽകുന്ന രേഖകളുടെ ആഴം ഓരോ സ്ഥാപനത്തിനും മാറും.'), ('A', 'A', 'കമ്പനിയുടെ പ്രൊജക്റ്റും ടീം വിവരങ്ങളും ചേർക്കണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നൽകിയാൽ നടപടികൾ വേഗത്തിലാകും.')],
 'ഗ്രാന്റ് അപേക്ഷകൾക്ക്\nരേഖകൾ കൃത്യമാക്കുക', topics.CTAS['dr'][0], theme='crm',
 cap_ml='വലിയ ഗ്രാന്റുകൾക്കും ഇൻകുബേറ്ററുകൾക്കും അപേക്ഷിക്കുമ്പോൾ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണ്?',
 cap_en='What grants and incubators look for during due diligence and how to prepare your application.',
 cap_mg='Valiya grantsinum incubatorsinum abheshikkumbol thevajyamaaya rekhakal enthokke aanu.')

duo('drd063', 'messy_docs', 'A', 'gym', 'ടെൻഡറിന് ഡാറ്റ റൂം ആവശ്യമുണ്ടോ', [('A', 'wide', 'ജസ്റ്റിനേ, വലിയ ടെൻഡറുകളിൽ പങ്കെടുക്കാൻ രേഖകൾ ആവശ്യമാണ്.'), ('V', 'V', 'റിയാ, കമ്പനിയുടെ ജിഎസ്ടി റിട്ടേൺസും ഐടിആറും നോക്കും.'), ('A', 'A', 'കൃത്യമായ വിവരങ്ങൾ ഇല്ലെങ്കിൽ അപേക്ഷ തള്ളും.'), ('V', 'wide', 'എല്ലാ ഫയലുകളും ഒരിടത്ത് സൂക്ഷിക്കുന്നത് നല്ലതാണ്.')],
 'ടെൻഡറുകൾ നേടാൻ\nരേഖകൾ തയാറാക്കുക', topics.CTAS['dr'][1], theme='faq',
 cap_ml='വലിയ ടെൻഡറുകളിൽ പങ്കെടുക്കുമ്പോൾ കമ്പനിയുടെ രേഖകൾ എങ്ങനെ സമർപ്പിക്കണം എന്ന് നോക്കാം.',
 cap_en='How large client and government tenders require organized document verification.',
 cap_mg='Valiya tendersil pankedukkumbol companiyude rekhakal engane samarpikkanam.')

duo('drd064', 'raising_first', 'A', 'home', 'ഇൻവെസ്റ്റർ കാണും മുമ്പ് ഈ തെറ്റുകൾ\nമാറ്റൂ', [('A', 'wide', 'അരുണേ, പെൻഡിംഗ് ഫയലിംഗുകൾ ഇൻവെസ്റ്റർ പെട്ടെന്ന് കണ്ടെത്തും.'), ('V', 'V', 'സ്നേഹേ, ക്യാപ് ടേബിളും ഷെയർ രേഖകളും തമ്മിൽ വ്യത്യാസം പാടില്ല.'), ('A', 'A', 'ബ്രാൻഡ് പേര് ട്രേഡ്മാർക്ക് ചെയ്യാത്തത് വലിയ പ്രശ്നം.'), ('V', 'wide', 'തുടക്കത്തിലെ ഈ തെറ്റുകൾ പരിശോധനയെ തടസ്സപ്പെടുത്തും.')],
 'ഈ തെറ്റുകൾ തിരുത്തിയാൽ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['dr'][0], theme='new',
 cap_ml='ഡാറ്റ റൂം തുറക്കും മുമ്പ് ഒഴിവാക്കേണ്ട പ്രധാനപ്പെട്ട ചില തെറ്റുകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ?',
 cap_en='Common red flags like pending ROC filings and cap table mismatches that investors catch.',
 cap_mg='Data room thurakkum munpu ozhivakkenda pradhanapetta chila thettukal.')

