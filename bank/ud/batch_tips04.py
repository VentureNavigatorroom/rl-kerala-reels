# Tips and tricks 04 (3 Dec, refill): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_UD.
# Never a fee; never promise a loan, subsidy or recovery.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_UDYAM, CTA_MSME = topics.CTA_UDYAM, topics.CTA_MSME

# tip: three yes/no questions that decide whether the 45-day payment protection is yours
duo('yt012', 'supplier_unpaid', "B", 'gym', '45 ദിവസ നിയമം\nനിങ്ങളെ കാക്കുമോ?\n3 ചോദ്യം, 3 യെസ്', [
 ("V","wide","ശരണ്യേ, ഈ ജിമ്മിലെ ബെഞ്ചും റാക്കും ഉണ്ടാക്കിയത് എന്റെ വെൽഡിംഗ് യൂണിറ്റാ. പണം 70 ദിവസമായി. 45 ദിവസ നിയമം എനിക്കുണ്ടോ?"),
 ("A","A","സുജിത്തേ, മൂന്ന് യെസ് വേണം. ഒന്ന്: ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടോ? അതാണ് സർക്കാരിന്റെ MSME രജിസ്ട്രേഷൻ."),
 ("V","V","ഉണ്ട്. രണ്ട്?"),
 ("A","A","ഉണ്ടാക്കുന്നതോ സർവീസ് ചെയ്യുന്നതോ ആയ യൂണിറ്റാണോ? വാങ്ങി വിൽക്കുന്ന കച്ചവടക്കാർക്ക് ഈ സംരക്ഷണം ഇല്ല."),
 ("A","A","മൂന്ന്: മൈക്രോയോ സ്മോളോ ആണോ? മീഡിയം ആയാൽ MSME തന്നെ, പക്ഷേ ഈ 45 ദിവസ സംരക്ഷണം ഇല്ല."),
 ("V","wide","മൂന്നും യെസ്. ഇനി 'അടുത്ത മാസം നോക്കാം' എന്ന് കേട്ടാൽ, ഞാൻ കലണ്ടർ കാണിക്കും.")],
 'മൂന്ന് യെസ് ഉണ്ടെങ്കിൽ,\n45 ദിവസം നിങ്ങളുടേത്', CTA_MSME, names=("ശരണ്യ", "സുജിത്"), theme="tip",
 cap_ml='45 ദിവസ പേയ്മെന്റ് നിയമം നിങ്ങൾക്കുണ്ടോ? മൂന്ന് ചോദ്യം: ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടോ? ഉണ്ടാക്കുന്നതോ സർവീസ് ചെയ്യുന്നതോ ആയ യൂണിറ്റാണോ (കച്ചവടക്കാർക്ക് ഇല്ല)? മൈക്രോയോ സ്മോളോ ആണോ (മീഡിയത്തിന് ഇല്ല)? നിങ്ങൾക്ക് മൂന്നും യെസ് ആണോ?',
 cap_en='Does the 45-day payment rule protect you? Three questions: do you have Udyam registration (the government\'s MSME registration)? Are you a manufacturing or service unit (traders are not covered)? Are you micro or small (medium units are not covered)? Three yeses?',
 cap_mg='45 divasa payment niyamam ningalkku undo? Moonnu chodyam: Udyam registration undo? Undaakkunnatho service cheyyunnatho aaya unit aano (kachavadakkaarkku illa)? Micro-yo small-o aano (medium-inu illa)? Ningalkku moonnum yes aano?')

# tip: three lines to check before signing a big buyer's first purchase order
duo('yt013', 'service_unit', "B", 'home', 'വലിയ കമ്പനിയുടെ\nആദ്യ ഓർഡർ.\nഒപ്പിടും മുമ്പ് 3 വരി', [
 ("A","wide","ഷഫീഖേ, ഹോട്ടൽ ശൃംഖലയുടെ ലോൺഡ്രി ഓർഡർ കിട്ടി! നാളെ അവരുടെ പർച്ചേസ് ഓർഡറിൽ ഒപ്പിടണം."),
 ("V","V","രേഷ്മേ, കൊള്ളാം. ഒപ്പിടും മുമ്പ് മൂന്ന് വരി. ഒന്ന്: പണം എത്ര ദിവസത്തിനകം എന്ന് എഴുതിയിട്ടുണ്ടോ? പരമാവധി 45."),
 ("A","A","ഒന്നും എഴുതിയിട്ടില്ലെങ്കിലോ?"),
 ("V","V","എങ്കിൽ 15 ദിവസം. രണ്ട്: നിന്റെ ഉദ്യം സർട്ടിഫിക്കറ്റ് കോപ്പി ആദ്യ ബില്ലിനൊപ്പം അയക്ക്. നീ മൈക്രോ യൂണിറ്റാണെന്ന് അവരും അറിയട്ടെ."),
 ("V","V","മൂന്ന്: ഉദ്യമിലെ അഡ്രസ്സും GSTIN-ഉം ഇപ്പോഴത്തേതാണോ എന്ന് നോക്ക്. പഴയതാണെങ്കിൽ ആദ്യം അപ്ഡേറ്റ് ചെയ്യ്."),
 ("A","wide","ഓർഡർ വലുതാകും മുമ്പ്, പേപ്പർ ശരിയാകണം.")],
 'ഓർഡറിന് മുമ്പ്,\nപേപ്പർ', CTA_UDYAM, names=("രേഷ്മ", "ഷഫീഖ്"), theme="tip",
 cap_ml='വലിയ ബയറുടെ ആദ്യ ഓർഡറിൽ ഒപ്പിടും മുമ്പ്: പണം എത്ര ദിവസത്തിനകം എന്ന് എഴുതിയിട്ടുണ്ടോ (പരമാവധി 45, ഒന്നും എഴുതിയില്ലെങ്കിൽ 15)? ഉദ്യം സർട്ടിഫിക്കറ്റ് കോപ്പി ആദ്യ ബില്ലിനൊപ്പം അയച്ചോ? ഉദ്യമിലെ അഡ്രസ്സും GSTIN-ഉം പുതിയതാണോ? നിങ്ങളുടെ അടുത്ത ഓർഡറിൽ ഇത് നോക്കുമോ?',
 cap_en='Before signing a big buyer\'s first purchase order: is the payment period written in (at most 45 days; with nothing agreed it is 15)? Did you send your Udyam certificate copy with the first bill? Are the address and GSTIN on Udyam up to date? Will you check these on your next order?',
 cap_mg='Valiya buyer-ude aadya order-il oppidum mumbu: paisa ethra divasathinakam ennu ezhuthiyittundo (paramaavadhi 45, onnum ezhuthiyillenkil 15)? Udyam certificate copy aadya bill-inoppam ayacho? Udyam-ile address-um GSTIN-um puthiyathaano? Ningalude aduttha order-il ithu nokkumo?')
