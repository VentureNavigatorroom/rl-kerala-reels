# Tips and tricks 03 (3 Dec, refill): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_VAL. Never a value or a fee.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_VALUATION, CTA_WORTH = topics.CTA_VALUATION, topics.CTA_WORTH

# tip: which valuation method usually fits which kind of business (comparison)
duo('qvt011', 'raising_round', "B", 'classroom', 'ബോട്ട് കമ്പനി, ആപ്പ്,\nബേക്കറി: മൂന്നിനും\nഒരേ കണക്ക് രീതിയോ?', [
 ("V","wide","അഞ്ജനേ, ക്ലാസ്സിൽ മൂന്ന് ബിസിനസ് ചർച്ച ചെയ്തു. ബോട്ട് കമ്പനി, ബേക്കറി, ഒരു ആപ്പ്. മൂന്നിന്റെയും മൂല്യം ഒരേ രീതിയിൽ കണക്കാക്കാമോ?"),
 ("A","A","ശ്രീനാഥേ, ഇല്ല. ബോട്ടും മെഷീനും കൂടുതലുള്ള ബിസിനസിന് നെറ്റ് അസറ്റ് വാല്യു ചേരും: എല്ലാ ആസ്തിയിൽ നിന്നും കടം കുറച്ചത്."),
 ("A","A","വരുമാനം ഉള്ള ബേക്കറിക്ക് DCF നോക്കാം: ഭാവിയിൽ വരുമെന്ന് കരുതുന്ന പണം ഇന്നത്തെ കണക്കിലേക്ക് മാറ്റുന്ന രീതി."),
 ("V","V","വരുമാനം ഇല്ലാത്ത ആപ്പിനോ?"),
 ("A","A","തുടക്കത്തിലെ സ്റ്റാർട്ടപ്പിന് സമാന കമ്പനികളും ഡീലുകളുമായുള്ള താരതമ്യവും, പ്രൊജക്ഷനും. അവരുടെ നമ്പർ കോപ്പി ചെയ്യരുത്."),
 ("V","wide","രീതി ബിസിനസ് നോക്കി. നമ്പർ ആഗ്രഹം നോക്കിയല്ല.")],
 'രീതി ബിസിനസ് നോക്കി,\nആഗ്രഹം നോക്കിയല്ല', CTA_WORTH, names=("അഞ്ജന", "ശ്രീനാഥ്"), theme="tip",
 cap_ml='ഏത് ബിസിനസിന് ഏത് വാല്യുവേഷൻ രീതി? ആസ്തി കൂടുതലുള്ളതിന് നെറ്റ് അസറ്റ് വാല്യു, വരുമാനമുള്ളതിന് DCF (ഭാവിയിലെ പണം ഇന്നത്തെ കണക്കിൽ), തുടക്കത്തിലെ സ്റ്റാർട്ടപ്പിന് താരതമ്യവും പ്രൊജക്ഷനും. നിങ്ങളുടെ ബിസിനസിന് ഏത് രീതി ചേരും?',
 cap_en='Which valuation method fits which business? Asset-heavy businesses lean on net asset value, businesses with revenue can use discounted cash flow (future cash in today\'s terms), and early startups lean on comparables and projections. Which one fits your business?',
 cap_mg='Ethu business-inu ethu valuation reethi? Aasthi kooduthalullathinu net asset value, varumaanamullathinu DCF (bhaaviyile paisa innathe kanakkil), thudakkathile startup-inu thaarathamyavum projection-um. Ningalude business-inu ethu reethi cherum?')

# tip: before anyone leaves, write down how a leaving partner's shares will be valued
duo('qvt012', 'partner_exit', "B", 'rooftop', 'പാർട്ണർ പോകുന്ന ദിവസം\nതർക്കം വേണ്ടേ?\nഇന്ന് 3 വരി എഴുതൂ', [
 ("A","wide","ഹരീ, നമ്മൾ മൂന്ന് പേരുടെ കമ്പനി ഇപ്പോ നല്ല രസത്തിലാ. പക്ഷേ ഒരാൾ നാളെ ഇറങ്ങിയാൽ അവന്റെ ഷെയറിന്റെ കണക്ക് ആര് പറയും?"),
 ("V","V","നിളേ, അത് സ്നേഹം ഉള്ളപ്പോൾ തന്നെ എഗ്രിമെന്റിൽ എഴുതണം. ഒന്ന്: മൂല്യം കണക്കാക്കുന്ന രീതി ഏതെന്ന്."),
 ("A","A","രണ്ട്?"),
 ("V","V","ഏത് തീയതിയിലെ മൂല്യം. ഒരു വാല്യുവേഷൻ ഒരു പ്രത്യേക ആവശ്യത്തിനും ഒരു പ്രത്യേക ദിവസത്തിനും ഉള്ളതാ."),
 ("V","V","മൂന്ന്: ആര് കണക്കാക്കും. എല്ലാവരും സമ്മതിക്കുന്ന ഒരു CA-യോ രജിസ്റ്റേർഡ് വാല്യുവറോ എന്ന് പേരിനൊപ്പം എഴുതാം."),
 ("A","wide","സ്നേഹം ഉള്ളപ്പോൾ എഴുതിയാൽ, പിരിയുമ്പോൾ വഴക്ക് വേണ്ട.")],
 'ഇന്ന് എഴുതിയാൽ,\nനാളെ വഴക്കില്ല', CTA_VALUATION, names=("നിള", "ഹരി"), theme="tip",
 cap_ml='പാർട്ണർ ഇറങ്ങുമ്പോൾ ഷെയറിന്റെ കണക്കിൽ തർക്കം വേണ്ടെങ്കിൽ ഇന്ന് എഗ്രിമെന്റിൽ മൂന്ന് കാര്യം എഴുതൂ: ഏത് രീതി, ഏത് തീയതിയിലെ മൂല്യം, ആര് കണക്കാക്കും. വാല്യുവേഷൻ ഒരു പ്രത്യേക ആവശ്യത്തിനും ദിവസത്തിനുമാണ്. നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഇത് ഉണ്ടോ?',
 cap_en='To avoid a fight when a partner exits, write three things into your agreement today: which valuation method, the value as of which date, and who will do it (an agreed CA or registered valuer). A valuation is always for one purpose and one date. Is this in your agreement?',
 cap_mg='Partner irangumbol share-inte kanakkil tharkkam vendenkil innu agreement-il moonnu kaaryam ezhuthu: ethu reethi, ethu theeyathiyile moolyam, aaru kanakkaakkum. Valuation oru prathyeka aavashyathinum divasathinum aanu. Ningalude agreement-il ithu undo?')
