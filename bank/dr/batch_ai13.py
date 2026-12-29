# dr: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd097', 'raising_first', 'B', 'classroom', 'ഫണ്ട് ചോദിക്കാൻ മുമ്പ് റേഖകൾ\nപറ്റുന്നില്ല', [('A', 'wide', 'ആദർശേ, ഇൻവെസ്റ്ററോട് ഫണ്ട് ചോദിക്കാൻ പോകുന്നത്. പക്ഷേ ഡാറ്റ റൂം ഒരുക്കിയിട്ടില്ല'), ('V', 'V', 'നിമ്മീ, അത് എന്താണ്?'), ('A', 'A', 'അത് ഒരു സെക്കൂർ ഓൺലൈൻ ഫോൾഡർ. റേഖകൾ അതിൽ അടുക്കി വെക്കണം. അകലെ നിന്നുള്ളവർക്ക് എളുപ്പം കാണാൻ'), ('V', 'wide', 'അടുക്കി വെക്കണം. അത് വേണം')],
 'അടുക്കി വെക്കണം.\nഅത് വേണം', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഫണ്ട് ചോദിക്കുന്നത് പലരും ഒറ്റയ്ക്ക് ചെയ്യുന്നു. പക്ഷേ ഇൻവെസ്റ്റർ കാണുകയാണെങ്കിൽ റേഖകൾ ക്രമമായി വേണം. അത് സമയം ലാഭിക്കും. നിങ്ങളുടെ റേഖകൾ എവിടെയെല്ലാം ചിതറിക്കിടക്കുന്നു?',
 cap_en='Many people ask for funds alone. But if an investor is looking, documents must be organized. It saves time. Where are your documents scattered?',
 cap_mg='Fund chodikunthu palaram ottayk cheyyunnu. Pakshe investor kaanukayennekil rekhaakal kramamaayi venam. Athu samayam labhikkum. Ninge rekhaakal evideyam chitarikkidakkunnu?')

duo('drd099', 'messy_docs', 'A', 'rooftop', 'പ്രൊജക്ഷൻ ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ\nഊർജ്ജിതം കുറയ്ക്കും', [('A', 'wide', "ശ്യാമേ, ഇൻവെസ്റ്റർ പറഞ്ഞു: 'നിങ്ങളുടെ പ്രൊജക്ഷൻ കാണിക്കൂ.' എനിക്ക് ഒന്നും ഇല്ല"), ('V', 'V', 'ആര്യേ, എന്തുകൊണ്ടാണത് പ്രധാനം?'), ('A', 'A', 'ബിസിനസ് എങ്ങനെ വളരുമെന്ന് കാണിക്കുന്ന വഴി അത്. അത് ഇല്ലെങ്കിൽ അവർ സംശയിക്കും. റിസ്ക് കൂടുതലാണെന്ന് ചിന്തിക്കും'), ('V', 'wide', 'പ്രൊജക്ഷൻ ഉണ്ടാക്കൂ. അവർക്ക് വ്യക്തത വേണം')],
 'പ്രൊജക്ഷൻ ഉണ്ടാക്കൂ.\nവ്യക്തത വേണം', topics.CTAS['dr'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ ബിസിനസ് വളർച്ചയെക്കുറിച്ച് ചോദിക്കും. പ്രൊജക്ഷൻ ഇല്ലെങ്കിൽ അവർ സംശയിക്കും. അത് ഒരു ഗുരുതരമായ റെഡ് ഫ്ലാഗാണ്. നിങ്ങളുടെ പ്രൊജക്ഷൻ റെഡിയോ?',
 cap_en='Investors will ask about business growth. If you have no projections, they will doubt. It is a serious red flag. Is your projection ready?',
 cap_mg='Investor business valarchayekkuiriyu chodikkum. Projection illenkil avare samshayikkum. Athu oru gurutharamaayi red flag aanu. Ninge projection readyo?')

duo('drd100', 'selling_business', 'A', 'beach', 'കമ്പനി വിൽക്കാൻ മുമ്പ് റേഖകൾ\nക്രമീകരിക്കുക', [('A', 'wide', 'നിഖിലേ, മുൻപ് കമ്പനി വിൽക്കാൻ ആലോചിച്ചു. വാങ്ങുന്നയാൾ റേഖകൾ ചോദിച്ചു'), ('V', 'V', 'ദിവ്യേ, അത് എന്തുകൊണ്ടാണ് അവർ ആവശ്യപ്പെടുന്നത്?'), ('A', 'A', 'ബിസിനസ് ശരിയാണോ എന്ന് പരിശോധിക്കാൻ. ഓരോ വിഭാഗത്തിലും റേഖകൾ വേണം. അത് ക്രമീകരിച്ചിരിക്കേണ്ടത് ആവശ്യമാണ്'), ('V', 'wide', 'ക്രമീകരിക്കുക. അത് വിശ്വാസം വർദ്ധിപ്പിക്കും')],
 'ക്രമീകരിക്കുക.\nവിശ്വാസം വർദ്ധിപ്പിക്കും', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ബിസിനസ് വിൽക്കുമ്പോൾ വാങ്ങുന്നയാൾ റേഖകൾ പരിശോധിക്കും. അത് ക്രമപ്രകാരമില്ലെങ്കിൽ ഭയമുണ്ടാകും. നിങ്ങളുടെ ബിസിനസ് റേഖകൾ പൂർണ്ണമാണോ?',
 cap_en='When selling a business, the buyer will check documents. If not organized, it creates fear. Are your business documents complete?',
 cap_mg='Business vilakkumbol vangiunnayal rekhaakal parikkhikkum. Athu kramaparakaramellenkil bhayamundaakum. Ninge business rekhaakal poornamaano?')

duo('drd101', 'investor_asked', 'A', 'home', 'കോ-ഫൗണ്ടർ ഏഗ്രിമെന്റ് ഇല്ലെങ്കിൽ\nഇൻവെസ്റ്റർ തിരിച്ചുപോകും', [('A', 'wide', 'അരുണേ, ഇൻവെസ്റ്റർ കാണുമ്പോൾ എനിക്ക് കോ-ഫൗണ്ടർ ഏഗ്രിമെന്റ് ഇല്ല'), ('V', 'V', 'സ്നേഹേ, അത് എന്തുകൊണ്ടാണ് പ്രധാനം?'), ('A', 'A', 'അവർ കോ-ഫൗണ്ടർമാർ തമ്മിൽ തർക്കം ഉണ്ടാകുമോ എന്ന് പരിശോധിക്കും. അത് ഇല്ലെങ്കിൽ റിസ്ക് കൂടുതലാണെന്ന് തോന്നും'), ('V', 'wide', 'ഏഗ്രിമെന്റ് സൈൻ ചെയ്യൂ. അത് സുരക്ഷ നൽകും')],
 'ഏഗ്രിമെന്റ് സൈൻ ചെയ്യൂ.\nഅത് സുരക്ഷ നൽകും', topics.CTAS['dr'][0], theme='new',
 cap_ml='ക്യാപിറ്റൽ എടുക്കുമ്പോൾ കോ-ഫൗണ്ടർ ആനുകൂല്യങ്ങൾ പരിശോധിക്കപ്പെടും. ഏഗ്രിമെന്റ് ഇല്ലെങ്കിൽ ഇൻവെസ്റ്റർ സംശയിക്കും. നിങ്ങളുടെ കോ-ഫൗണ്ടർ ഏഗ്രിമെന്റ് സൈൻ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='When raising capital, co-founder benefits are checked. If no agreement, investors will doubt. Is your co-founder agreement signed?',
 cap_mg='Capital erukkumbol co-founder aanukulyangal parikkhikkappettum. Agreement illenkil investor samshayikkum. Ninge co-founder agreement sign cheythittundo?')

